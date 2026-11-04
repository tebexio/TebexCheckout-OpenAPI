#!/usr/bin/python

"""
    Verifies the claims we make to customers about `POST /checkout`, `POST /baskets` and `PUT /baskets/{ident}`:

    1. `/checkout` only accepts first_name, last_name, email, return_url, complete_url and custom on the basket.
       Extra fields (complete_auto_redirect, country, creator_code, expires_at, ip) are ignored or rejected.
    2. The request field is `return_url`; it is echoed back as `cancel_url` on the basket. `cancel_url` is not a request field.
    3. Expiry, auto redirect, country and creator code can be set after `/checkout` via `PUT /baskets/{ident}`.
    4. `ip` is accepted by `POST /baskets` only. `fingerprint` is not accepted by any endpoint.
    5. No rate limit is documented for `/checkout`.

    Spec checks always run. Live checks run against the production API when `auth` is set in `e2e_config.yaml`.
    Each live check creates an unpaid basket on the configured account.
"""

import sys
import yaml
import requests

from requests.auth import HTTPBasicAuth
from datetime import datetime, timedelta, timezone

SPEC_FILE = "../checkout-api.yaml"
CONFIG_FILE = "e2e_config.yaml"

PASSES = 0
FAILURES = 0
SKIPS = 0

SPEC = {}
CONFIG = {}
API_PATH = ""

CHECKOUT_BASKET_FIELDS = {"first_name", "last_name", "email", "return_url", "complete_url", "custom"}
EXTRA_FIELDS = ["complete_auto_redirect", "country", "creator_code", "expires_at", "ip"]
UPDATE_FIELDS = ["expires_at", "complete_auto_redirect", "country", "creator_code"]
CREATE_FIELDS = ["ip", "country", "creator_code", "complete_auto_redirect"]

TEST_ITEMS = [{"package": {"name": "E2E Assertion Test", "price": 1.27, "type": "single"}, "qty": 1}]
TEST_COUNTRY = "NZ"
TEST_FINGERPRINT = "e2e-assertion-fingerprint"

# Spec helpers

def requestProperties(path: str, method: str) -> dict:
    """
        Returns the `properties` of the JSON request body for the given route.
    """
    return SPEC["paths"][path][method]["requestBody"]["content"]["application/json"]["schema"]["properties"]

def basketSchema() -> dict:
    return SPEC["components"]["schemas"]["Basket"]["properties"]

# Live helpers

def hasCredentials() -> bool:
    auth = CONFIG.get("auth", {}) or {}
    return bool(auth.get("username")) and bool(auth.get("password"))

def call(method: str, path: str, body: dict = None) -> requests.Response:
    auth = HTTPBasicAuth(CONFIG["auth"]["username"], CONFIG["auth"]["password"])
    return requests.request(method, API_PATH + path, json=body, auth=auth, headers={"Accept": "application/json"}, timeout=30)

def createCheckout(basketExtras: dict = None) -> requests.Response:
    basket = {
        "first_name": "E2E",
        "last_name": "Assertions",
        "email": "e2e-assertions@tebex.io",
        "return_url": "https://example.com/return",
        "complete_url": "https://example.com/complete",
        "custom": {"source": "checkout_assertions_test"},
    }
    if basketExtras is not None:
        basket.update(basketExtras)
    return call("POST", "/checkout", {"basket": basket, "items": TEST_ITEMS})

def parseExpire(value: str) -> datetime:
    """
        The basket's `expire` is formatted as `YYYY-MM-DD HH:MM:SS` with no timezone; assume UTC.
    """
    return datetime.strptime(value[:19].replace("T", " "), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)

def expireMatches(basket: dict, requested: datetime) -> bool:
    # Allow for the API reporting `expire` in a non-UTC timezone
    if not basket.get("expire"):
        return False
    return abs(parseExpire(basket["expire"]) - requested) <= timedelta(hours=14)

def futureExpiry() -> datetime:
    # Baskets expire 5 days after creation by default, so pick a value that can't be confused with it
    return (datetime.now(timezone.utc) + timedelta(days=2)).replace(microsecond=0)

def isoformat(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")

def reflected(field: str, value, basket: dict) -> bool:
    """
        Returns whether `field` set to `value` is visible on the returned basket. Returns None if the basket doesn't expose the field.
    """
    if field == "complete_auto_redirect":
        return basket.get("complete_auto_redirect") == value
    if field == "country":
        return (basket.get("address") or {}).get("country") == value
    if field == "creator_code":
        return basket.get("creator_code") == value
    if field == "expires_at":
        return expireMatches(basket, value)
    return None

def extraFieldValue(field: str):
    if field == "complete_auto_redirect":
        return True
    if field == "country":
        return TEST_COUNTRY
    if field == "creator_code":
        return CONFIG.get("assertions", {}).get("creator_code") or None
    if field == "expires_at":
        return futureExpiry()
    if field == "ip":
        return "203.0.113.10"

# Spec tests

def testSpecCheckoutBasketFields():
    actual = set(requestProperties("/checkout", "post")["basket"]["properties"].keys())
    if actual == CHECKOUT_BASKET_FIELDS:
        writeTestPass(f"/checkout basket accepts only {sorted(CHECKOUT_BASKET_FIELDS)}")
    else:
        writeTestFail(f"/checkout basket fields are {sorted(actual)}, expected {sorted(CHECKOUT_BASKET_FIELDS)}")

def testSpecReturnUrlNotCancelUrl():
    basketFields = requestProperties("/checkout", "post")["basket"]["properties"]
    if "return_url" in basketFields and "cancel_url" not in basketFields and "cancel_url" in basketSchema():
        writeTestPass("/checkout takes return_url; cancel_url appears only on the Basket response")
    else:
        writeTestFail("expected return_url in /checkout request, cancel_url only in Basket response")

def testSpecUpdateBasketFields():
    fields = requestProperties("/baskets/{ident}", "put")
    missing = [f for f in UPDATE_FIELDS if f not in fields]
    if missing:
        writeTestFail(f"PUT /baskets/{{ident}} is missing {missing}")
    elif "ip" in fields:
        writeTestFail("PUT /baskets/{ident} documents ip, but we tell customers it doesn't")
    else:
        writeTestPass(f"PUT /baskets/{{ident}} accepts {UPDATE_FIELDS} and not ip")

def testSpecCreateBasketFields():
    fields = requestProperties("/baskets", "post")
    missing = [f for f in CREATE_FIELDS if f not in fields]
    if missing:
        writeTestFail(f"POST /baskets is missing {missing}")
    elif "expires_at" in fields:
        writeTestFail("POST /baskets now documents expires_at; update the customer answer")
    else:
        writeTestPass(f"POST /baskets accepts {CREATE_FIELDS}; expires_at is not documented")

def testSpecNoFingerprintInput():
    routes = []
    for path, operations in SPEC["paths"].items():
        for method, details in operations.items():
            if "requestBody" not in details:
                continue
            if "fingerprint" in str(details["requestBody"]):
                routes.append(f"{method.upper()} {path}")
    if routes:
        writeTestFail(f"fingerprint is accepted by {routes}")
    else:
        writeTestPass("no request body accepts fingerprint")

def testSpecNoRateLimitDocumented():
    route = SPEC["paths"]["/checkout"]["post"]
    if "429" in route["responses"] or "rate limit" in str(route).lower():
        writeTestFail("/checkout now documents a rate limit; update the customer answer")
    else:
        writeTestPass("/checkout documents no rate limit or 429 response")

# Live tests

def testLiveCheckoutIgnoresExtraFields():
    for field in EXTRA_FIELDS:
        print(f"  {purple(field)}", end='')
        value = extraFieldValue(field)
        if value is None:
            writeTestSkip("set assertions.creator_code in e2e_config.yaml to test")
            continue

        response = createCheckout({field: isoformat(value) if isinstance(value, datetime) else value})
        if response.status_code == 400:
            writeTestPass(f"rejected with 400: {grey(response.text[:200])}")
            continue
        if response.status_code != 200:
            writeTestFail(f"unexpected {response.status_code}: {grey(response.text[:200])}")
            continue

        result = reflected(field, value, response.json())
        if result is None:
            writeTestSkip("accepted with 200, but the basket response doesn't expose this field")
        elif result:
            writeTestFail(f"accepted and applied; /checkout supports {field}, update the spec and customer answer")
        else:
            writeTestPass("accepted with 200 but ignored")

def testLiveReturnUrlBecomesCancelUrl():
    response = createCheckout({"return_url": "https://example.com/return-check"})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    basket = response.json()
    if basket.get("cancel_url") == "https://example.com/return-check":
        writeTestPass("return_url is returned as cancel_url")
    else:
        writeTestFail(f"cancel_url is {basket.get('cancel_url')!r}, returnUrl is {basket.get('returnUrl')!r}")

def testLiveCancelUrlIgnored():
    response = createCheckout({"cancel_url": "https://example.com/cancel-check"})
    if response.status_code == 400:
        writeTestPass("cancel_url in request is rejected with 400")
        return
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    basket = response.json()
    if basket.get("cancel_url") == "https://example.com/cancel-check":
        writeTestFail("cancel_url in request is applied; it is an accepted request field")
    else:
        writeTestPass("cancel_url in request is ignored; return_url wins")

def testLiveUpdateAfterCheckout():
    response = createCheckout()
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    ident = response.json()["ident"]

    expiry = futureExpiry()
    update = {"expires_at": isoformat(expiry), "complete_auto_redirect": True, "country": TEST_COUNTRY}
    creatorCode = extraFieldValue("creator_code")
    if creatorCode is not None:
        update["creator_code"] = creatorCode

    response = call("PUT", f"/baskets/{ident}", update)
    if response.status_code != 200:
        writeTestFail(f"PUT /baskets/{ident} returned {response.status_code}: {grey(response.text[:200])}")
        return

    response = call("GET", f"/baskets/{ident}")
    if response.status_code != 200:
        writeTestFail(f"GET /baskets/{ident} returned {response.status_code}")
        return
    basket = response.json()

    for field in update:
        value = expiry if field == "expires_at" else update[field]
        print(f"  {purple(field)}", end='')
        if reflected(field, value, basket):
            writeTestPass("applied via PUT /baskets/{ident}")
        else:
            writeTestFail(f"not applied, basket: {grey(basket)}")
    if creatorCode is None:
        print(f"  {purple('creator_code')}", end='')
        writeTestSkip("set assertions.creator_code in e2e_config.yaml to test")

def testLiveFingerprintIgnored():
    for label, response in [
        ("POST /checkout", createCheckout({"fingerprint": TEST_FINGERPRINT})),
        ("POST /baskets", call("POST", "/baskets", {"return_url": "https://example.com/return", "complete_url": "https://example.com/complete", "fingerprint": TEST_FINGERPRINT})),
    ]:
        print(f"  {purple(label)}", end='')
        if response.status_code == 400:
            writeTestPass("fingerprint rejected with 400")
        elif response.status_code != 200:
            writeTestFail(f"unexpected {response.status_code}: {grey(response.text[:200])}")
        elif response.json().get("fingerprint") == TEST_FINGERPRINT:
            writeTestFail("fingerprint was applied; the API accepts it")
        else:
            writeTestPass("fingerprint ignored")

def testLiveRateLimitHeaders():
    """
        Informational only. We do not burst requests against production to find the limit.
    """
    response = createCheckout()
    headers = {k: v for k, v in response.headers.items() if "ratelimit" in k.lower() or k.lower() == "retry-after"}
    if headers:
        writeTestSkip(f"rate limit headers present, confirm the documented answer: {headers}")
    else:
        writeTestSkip("no rate limit headers returned; confirm limits with the platform team")

# Runner

def runSection(title: str, tests: list):
    print(f"\n{blue_underline(title)}")
    for test in tests:
        print(f"{purple(test.__name__)}")
        try:
            test()
        except Exception as e:
            writeTestFail(red(f"{type(e).__name__}: {e}"))

def main():
    global SPEC, CONFIG, API_PATH
    with open(SPEC_FILE, 'r') as file:
        SPEC = yaml.safe_load(file)
    with open(CONFIG_FILE, 'r') as file:
        CONFIG = yaml.safe_load(file)
    API_PATH = SPEC["servers"][0]["url"]

    runSection("Spec", [
        testSpecCheckoutBasketFields,
        testSpecReturnUrlNotCancelUrl,
        testSpecUpdateBasketFields,
        testSpecCreateBasketFields,
        testSpecNoFingerprintInput,
        testSpecNoRateLimitDocumented,
    ])

    if hasCredentials():
        runSection(f"Live ({API_PATH})", [
            testLiveCheckoutIgnoresExtraFields,
            testLiveReturnUrlBecomesCancelUrl,
            testLiveCancelUrlIgnored,
            testLiveUpdateAfterCheckout,
            testLiveFingerprintIgnored,
            testLiveRateLimitHeaders,
        ])
    else:
        print(f"\n{yellow('Live tests skipped: set auth.username and auth.password in ' + CONFIG_FILE)}")

    print(f"\n {green('PASSES')}: {PASSES}   {red('FAILS')}: {FAILURES}   {yellow('SKIPS')}: {SKIPS}\n")
    sys.exit(1 if FAILURES > 0 else 0)

def writeTestPass(message: str):
    global PASSES
    PASSES += 1
    print(f" {green('[PASS]')} {message}")

def writeTestFail(message: str):
    global FAILURES
    FAILURES += 1
    print(f" {red('[FAIL]')} {message}")

def writeTestSkip(message: str):
    global SKIPS
    SKIPS += 1
    print(f" {yellow('[SKIP]')} {message}")

# Helper functions for printing colors
def grey(text: str) -> str:
    return "\033[38;5;244m" + str(text) + "\033[0m"

def red(text: str) -> str:
    return "\033[91m" + str(text) + "\033[0m"

def blue_underline(text: str) -> str:
    return "\033[94;4m" + str(text) + "\033[0m"

def yellow(text: str) -> str:
    return "\033[93m" + str(text) + "\033[0m"

def purple(text: str) -> str:
    return "\033[95m" + str(text) + "\033[0m"

def green(text: str) -> str:
    return "\033[92m" + str(text) + "\033[0m"

if __name__ == '__main__':
    main()
