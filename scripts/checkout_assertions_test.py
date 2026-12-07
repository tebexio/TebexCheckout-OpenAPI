#!/usr/bin/python

"""
    Verifies the claims we make to customers about `POST /checkout`, `POST /baskets` and `PUT /baskets/{ident}`:

    1. `/checkout` documents first_name, last_name, email, ip, return_url, complete_url and custom on the basket.
       Other fields (complete_auto_redirect, country, creator_code, expires_at) are not documented there.
    2. The request field is `return_url`; it is echoed back as `cancel_url` on the basket. `cancel_url` is not a request field.
    3. Expiry, auto redirect, country and creator code can be set after `/checkout` via `PUT /baskets/{ident}`.
    4. `ip` is documented and required on `POST /baskets` and on the `/checkout` basket (not on `PUT /baskets/{ident}`).
       `fingerprint` is not accepted by any endpoint.
    5. No rate limit is documented for `/checkout`.
    6. A basket can hold one-time and subscription packages together: one `items` entry (or one add-package request) per package.

    Every test is tagged with the requirement it covers (see REQUIREMENTS). Run with `--matrix` to print the traceability matrix.

    Spec checks always run. Live checks run against the production API when `auth` is set in `e2e_config.yaml`.
    Each live check creates an unpaid basket on the configured account.
"""

import re
import sys
import yaml
import requests

from requests.auth import HTTPBasicAuth
from datetime import datetime, timedelta, timezone

SPEC_FILE = "../checkout-api.yaml"
CHANGELOG_FILE = "../CHANGELOG.md"
CONFIG_FILE = "e2e_config.yaml"

PASSES = 0
FAILURES = 0
SKIPS = 0

SPEC = {}
CONFIG = {}
API_PATH = ""

CHECKOUT_BASKET_FIELDS = {"first_name", "last_name", "email", "ip", "return_url", "complete_url", "custom"}
EXTRA_FIELDS = ["complete_auto_redirect", "country", "creator_code", "expires_at"]
UPDATE_FIELDS = ["expires_at", "complete_auto_redirect", "country", "creator_code"]
CREATE_FIELDS = ["ip", "country", "creator_code", "complete_auto_redirect"]

TEST_ITEMS = [{"package": {"name": "E2E Assertion Test", "price": 1.27, "type": "single"}, "qty": 1}]
TEST_SUBSCRIPTION_PACKAGE = {"name": "E2E Assertion Subscription", "price": 2.54, "type": "subscription", "expiry_period": "month", "expiry_length": 1}
TEST_COUNTRY = "NZ"
TEST_FINGERPRINT = "e2e-assertion-fingerprint"
TEST_IP = "203.0.113.10"

# Patterns for subscription limits the platform does not enforce
DISPROVEN_SUBSCRIPTION_CLAIMS = [
    r"\b(only|one|1|single|a single)\s+subscription\s+(item|package)?\s*(may|can|is|per|allowed|at a time)",
    r"limited to (1|one) subscription",
    r"(cannot|can't|can not|may not)\s+be\s+(included|combined|mixed|purchased)\s+with\s+(one-time|one-off|single)",
]

# Requirements registry. Every test must name one of these; every entry must have at least one test.
REQUIREMENTS = {
    "CHK_001": "/checkout basket documents exactly the accepted customer fields",
    "CHK_002": "return_url is the request field; cancel_url appears only on the Basket response",
    "CHK_003": "PUT /baskets/{ident} documents expiry, auto redirect, country and creator code, not ip",
    "CHK_004": "POST /baskets documents ip, country, creator_code, complete_auto_redirect; not expires_at",
    "CHK_005": "No request body accepts fingerprint",
    "CHK_006": "No rate limit is documented for /checkout",
    "CHK_007": "ip is documented as optional on both basket-creation paths, described as the customer's IP and required for backend-server callers",
    "CHK_008": "The spec makes no claim that subscriptions can't be mixed with one-time items or that only one is allowed",
    "CHK_009": "/checkout shows a mixed basket as separate items entries, each with exactly one package",
    "CHK_010": "addPackage explains the one-package-per-request flow for mixed baskets",
    "CHK_011": "Every operation has a unique operationId and only uses declared tags",
    "CHK_012": "The top CHANGELOG.md entry matches info.version",
}
TRACE = {}

def requirement(reqId: str):
    """
        Tags a test with the requirement it covers.
    """
    if reqId not in REQUIREMENTS:
        raise KeyError(f"unknown requirement {reqId}")
    def wrap(fn):
        TRACE.setdefault(reqId, []).append(fn.__name__)
        fn.requirement = reqId
        return fn
    return wrap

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
        "ip": TEST_IP,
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

# Spec tests

@requirement("CHK_001")
def testSpecCheckoutBasketFields():
    actual = set(requestProperties("/checkout", "post")["basket"]["properties"].keys())
    if actual == CHECKOUT_BASKET_FIELDS:
        writeTestPass(f"/checkout basket accepts only {sorted(CHECKOUT_BASKET_FIELDS)}")
    else:
        writeTestFail(f"/checkout basket fields are {sorted(actual)}, expected {sorted(CHECKOUT_BASKET_FIELDS)}")

@requirement("CHK_002")
def testSpecReturnUrlNotCancelUrl():
    basketFields = requestProperties("/checkout", "post")["basket"]["properties"]
    if "return_url" in basketFields and "cancel_url" not in basketFields and "cancel_url" in basketSchema():
        writeTestPass("/checkout takes return_url; cancel_url appears only on the Basket response")
    else:
        writeTestFail("expected return_url in /checkout request, cancel_url only in Basket response")

@requirement("CHK_003")
def testSpecUpdateBasketFields():
    fields = requestProperties("/baskets/{ident}", "put")
    missing = [f for f in UPDATE_FIELDS if f not in fields]
    if missing:
        writeTestFail(f"PUT /baskets/{{ident}} is missing {missing}")
    elif "ip" in fields:
        writeTestFail("PUT /baskets/{ident} documents ip, but we tell customers it doesn't")
    else:
        writeTestPass(f"PUT /baskets/{{ident}} accepts {UPDATE_FIELDS} and not ip")

@requirement("CHK_004")
def testSpecCreateBasketFields():
    fields = requestProperties("/baskets", "post")
    missing = [f for f in CREATE_FIELDS if f not in fields]
    if missing:
        writeTestFail(f"POST /baskets is missing {missing}")
    elif "expires_at" in fields:
        writeTestFail("POST /baskets now documents expires_at; update the customer answer")
    else:
        writeTestPass(f"POST /baskets accepts {CREATE_FIELDS}; expires_at is not documented")

@requirement("CHK_005")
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

@requirement("CHK_006")
def testSpecNoRateLimitDocumented():
    route = SPEC["paths"]["/checkout"]["post"]
    if "429" in route["responses"] or "rate limit" in str(route).lower():
        writeTestFail("/checkout now documents a rate limit; update the customer answer")
    else:
        writeTestPass("/checkout documents no rate limit or 429 response")

def walkStrings(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from walkStrings(value)
    elif isinstance(node, list):
        for value in node:
            yield from walkStrings(value)
    elif isinstance(node, str):
        yield node

@requirement("CHK_007")
def testSpecIpDocumentedOnBasketCreation():
    checkoutBasket = SPEC["paths"]["/checkout"]["post"]["requestBody"]["content"]["application/json"]["schema"]["properties"]["basket"]
    createBasket = SPEC["paths"]["/baskets"]["post"]["requestBody"]["content"]["application/json"]["schema"]
    for label, schema in [("/checkout basket", checkoutBasket), ("POST /baskets", createBasket)]:
        print(f"  {purple(label)}", end='')
        ip = schema.get("properties", {}).get("ip")
        description = (ip or {}).get("description", "").lower()
        if ip is None:
            writeTestFail("ip is not documented")
        elif "ip" in schema.get("required", []):
            writeTestFail("ip must not be in the required list; it is only required for backend-server callers")
        elif "customer" not in description or "server" not in description:
            writeTestFail("ip description must say it is the customer's IP, not the server's")
        elif "backend server" not in description:
            writeTestFail("ip description must say it is required when called from a backend server")
        else:
            writeTestPass("ip is documented, optional, and described as the customer's IP required for backend callers")
    print(f"  {purple('/checkout basket example')}", end='')
    if (checkoutBasket.get("example") or {}).get("ip"):
        writeTestPass("basket example includes ip")
    else:
        writeTestFail("basket example is missing ip")

@requirement("CHK_008")
def testSpecNoDisprovenSubscriptionClaims():
    found = [m.group(0) for text in walkStrings(SPEC) for claim in DISPROVEN_SUBSCRIPTION_CLAIMS for m in [re.search(claim, text, re.I)] if m]
    if found:
        writeTestFail(f"spec still claims {sorted(set(found))}")
    else:
        writeTestPass("no claims that subscriptions are limited to one or can't be mixed with one-time items")

@requirement("CHK_009")
def testSpecCheckoutMixedBasketExample():
    examples = SPEC["paths"]["/checkout"]["post"]["requestBody"]["content"]["application/json"].get("examples", {})
    example = (examples.get("singleAndSubscription") or {}).get("value")
    if not example:
        writeTestFail("/checkout has no singleAndSubscription example")
        return
    items = example.get("items", [])
    packageTypes = [item.get("package", {}).get("type") for item in items]
    badItems = [item for item in items if set(item.keys()) - {"package", "qty", "type", "revenue_share"}]
    misplacedQty = [item for item in items if "qty" not in item or "qty" in item.get("package", {})]
    subscriptions = [item["package"] for item in items if item.get("package", {}).get("type") == "subscription"]
    if len(items) < 2 or "single" not in packageTypes or "subscription" not in packageTypes:
        writeTestFail(f"example items must include separate single and subscription entries, got {packageTypes}")
    elif badItems:
        writeTestFail(f"example items carry unexpected keys (more than one package per entry?): {badItems}")
    elif misplacedQty:
        writeTestFail(f"qty must sit alongside package, not inside it: {misplacedQty}")
    elif not all(p.get("expiry_period") and p.get("expiry_length") for p in subscriptions):
        writeTestFail("subscription packages in the example need expiry_period and expiry_length")
    elif not example.get("basket", {}).get("ip"):
        writeTestFail("example basket is missing ip")
    else:
        writeTestPass("example shows one single and one subscription package as separate items entries")
    requestBody = SPEC["paths"]["/checkout"]["post"]["requestBody"]["description"].lower()
    itemDescription = SPEC["components"]["schemas"]["CheckoutItem"]["description"].lower()
    print(f"  {purple('prose')}", end='')
    if "separate `items` entry for each package" in requestBody and "exactly one `package`" in itemDescription:
        writeTestPass("requestBody and CheckoutItem say one package per items entry")
    else:
        writeTestFail("requestBody/CheckoutItem don't explain one package per items entry")

@requirement("CHK_010")
def testSpecAddPackageMixedFlow():
    description = SPEC["paths"]["/baskets/{ident}/packages"]["post"]["description"].lower()
    contradicts = re.search(r"(several|multiple|two) packages (can|may) be (sent|added) in (the same|one|a single) request", description)
    if ("once per package" in description and "exactly **one** package" in description
            and "cannot be sent in the same request" in description and not contradicts):
        writeTestPass("addPackage explains one request per package for mixed baskets")
    else:
        writeTestFail("addPackage does not explain the one-request-per-package flow")

@requirement("CHK_011")
def testSpecOperationIdsAndTags():
    declared = {tag["name"] for tag in SPEC.get("tags", [])}
    seen, duplicates, missing, undeclared = set(), [], [], []
    for path, operations in SPEC["paths"].items():
        for method, details in operations.items():
            if method not in ("get", "put", "post", "delete", "patch"):
                continue
            opId = details.get("operationId")
            if not opId:
                missing.append(f"{method.upper()} {path}")
            elif opId in seen:
                duplicates.append(opId)
            seen.add(opId)
            undeclared += [t for t in details.get("tags", []) if t not in declared]
    if missing or duplicates or undeclared:
        writeTestFail(f"missing operationId {missing}, duplicate {duplicates}, undeclared tags {sorted(set(undeclared))}")
    else:
        writeTestPass(f"{len(seen)} operations have unique operationIds and declared tags")

@requirement("CHK_012")
def testSpecChangelogMatchesVersion():
    with open(CHANGELOG_FILE, 'r') as file:
        firstHeading = next((line for line in file if line.startswith("# ")), "")
    version = str(SPEC["info"]["version"])
    if f"v{version}" in firstHeading:
        writeTestPass(f"CHANGELOG.md starts with v{version}")
    else:
        writeTestFail(f"top CHANGELOG.md entry is {firstHeading.strip()!r}, spec is {version}")

# Live tests

@requirement("CHK_001")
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

@requirement("CHK_002")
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

@requirement("CHK_002")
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

@requirement("CHK_003")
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

@requirement("CHK_005")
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

@requirement("CHK_006")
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

@requirement("CHK_007")
def testLiveCheckoutAcceptsIp():
    """
        `ip` is not exposed on the Basket response, so this only confirms the field doesn't break the request.
    """
    response = createCheckout({"ip": TEST_IP})
    if response.status_code == 200:
        writeTestPass("/checkout accepts basket.ip")
    else:
        writeTestFail(f"/checkout with basket.ip returned {response.status_code}: {grey(response.text[:200])}")

@requirement("CHK_007")
def testLiveCheckoutWithoutIpNotRejected():
    """
        `ip` is optional (only required for backend-server callers). If this starts failing, the API has started enforcing it; update the spec.
    """
    basket = {"first_name": "E2E", "last_name": "Assertions", "email": "e2e-assertions@tebex.io",
              "return_url": "https://example.com/return", "complete_url": "https://example.com/complete"}
    response = call("POST", "/checkout", {"basket": basket, "items": TEST_ITEMS})
    if response.status_code == 200:
        writeTestPass("/checkout without basket.ip still returns 200 (optional)")
    else:
        writeTestFail(f"/checkout without ip returned {response.status_code}; ip is now enforced: {grey(response.text[:200])}")

def assertMixedBasket(label: str, basket: dict):
    print(f"  {purple(label)}", end='')
    rows = basket.get("rows") or []
    recurring = [row for row in rows if row.get("recurring_price") is not None]
    if len(rows) == 2 and len(recurring) == 1 and len(basket.get("recurring_items") or []) == 1:
        writeTestPass("basket holds one one-time row and one subscription row")
    else:
        writeTestFail(f"expected 2 rows (1 subscription), got rows={grey(rows)} recurring_items={grey(basket.get('recurring_items'))}")

@requirement("CHK_009")
def testLiveCheckoutMixedBasket():
    basket = {"first_name": "E2E", "last_name": "Assertions", "email": "e2e-assertions@tebex.io", "ip": TEST_IP,
              "return_url": "https://example.com/return", "complete_url": "https://example.com/complete"}
    items = TEST_ITEMS + [{"package": TEST_SUBSCRIPTION_PACKAGE, "qty": 1}]
    response = call("POST", "/checkout", {"basket": basket, "items": items})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    assertMixedBasket("POST /checkout", response.json())

@requirement("CHK_010")
def testLiveAddPackageMixedBasket():
    response = call("POST", "/baskets", {"return_url": "https://example.com/return", "complete_url": "https://example.com/complete", "ip": TEST_IP})
    if response.status_code != 200:
        writeTestFail(f"POST /baskets returned {response.status_code}: {grey(response.text[:200])}")
        return
    ident = response.json()["ident"]
    for item in [TEST_ITEMS[0], {"package": TEST_SUBSCRIPTION_PACKAGE, "qty": 1}]:
        response = call("POST", f"/baskets/{ident}/packages", item)
        if response.status_code != 200:
            writeTestFail(f"POST /baskets/{ident}/packages returned {response.status_code}: {grey(response.text[:200])}")
            return
    response = call("GET", f"/baskets/{ident}")
    if response.status_code != 200:
        writeTestFail(f"GET /baskets/{ident} returned {response.status_code}")
        return
    assertMixedBasket("POST /baskets + 2x POST /baskets/{ident}/packages", response.json())

# Runner

def runSection(title: str, tests: list):
    print(f"\n{blue_underline(title)}")
    for test in tests:
        print(f"{purple(test.__name__)}")
        try:
            test()
        except Exception as e:
            writeTestFail(red(f"{type(e).__name__}: {e}"))

def traceabilityGaps() -> list:
    return [reqId for reqId in REQUIREMENTS if reqId not in TRACE]

def printMatrix():
    for reqId, text in REQUIREMENTS.items():
        tests = TRACE.get(reqId, [])
        status = green("covered") if tests else red("GAP")
        print(f"{reqId} [{status}] {text}\n    {grey(', '.join(tests) or '-')}")

def main():
    global SPEC, CONFIG, API_PATH
    if "--matrix" in sys.argv:
        printMatrix()
        sys.exit(1 if traceabilityGaps() else 0)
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
        testSpecIpDocumentedOnBasketCreation,
        testSpecNoDisprovenSubscriptionClaims,
        testSpecCheckoutMixedBasketExample,
        testSpecAddPackageMixedFlow,
        testSpecOperationIdsAndTags,
        testSpecChangelogMatchesVersion,
    ])

    if hasCredentials():
        runSection(f"Live ({API_PATH})", [
            testLiveCheckoutIgnoresExtraFields,
            testLiveReturnUrlBecomesCancelUrl,
            testLiveCancelUrlIgnored,
            testLiveUpdateAfterCheckout,
            testLiveFingerprintIgnored,
            testLiveRateLimitHeaders,
            testLiveCheckoutAcceptsIp,
            testLiveCheckoutWithoutIpNotRejected,
            testLiveCheckoutMixedBasket,
            testLiveAddPackageMixedBasket,
        ])
    else:
        print(f"\n{yellow('Live tests skipped: set auth.username and auth.password in ' + CONFIG_FILE)}")

    gaps = traceabilityGaps()
    if gaps:
        writeTestFail(f"requirements with no test: {gaps}")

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
