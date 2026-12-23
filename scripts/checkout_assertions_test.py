#!/usr/bin/python

"""
    Verifies that the spec matches what the Checkout backend accepts and returns:

    1. `POST /checkout`, `POST /baskets` and `PUT /baskets/{ident}` document every basket field a merchant can send
       (including `username`), and no Tebex-internal field (`fingerprint` and similar).
    2. `cancel_url` is a request field and is returned as `cancel_url`; on standalone projects `return_url` is its fallback.
    3. `ip` is documented on the basket-creation paths as the customer's IP, required for backend-server callers.
    4. No rate limit is documented for `/checkout`.
    5. A basket can hold one-time and subscription packages together: one `items` entry (or one add-package request) per package.
    6. Response schemas match the shapes the backend returns, and every error response documents its body.

    Every test is tagged with the requirement it covers (see REQUIREMENTS). Run with `--matrix` to print the traceability matrix.

    Spec checks always run. Live checks run against the production API when `auth` is set in `e2e_config.yaml`,
    unless `--spec-only` is passed.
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

# Merchant-facing basket fields the backend accepts (Basket/Gateway.php updateBasketFromArray)
CHECKOUT_BASKET_FIELDS = {"first_name", "last_name", "name", "email", "username", "ip", "country", "state_id", "postal_code",
                          "creator_code", "complete_auto_redirect", "return_url", "complete_url", "cancel_url", "expires_at", "custom"}
CREATE_FIELDS = CHECKOUT_BASKET_FIELDS
UPDATE_FIELDS = CHECKOUT_BASKET_FIELDS
# Fields the backend accepts from authenticated callers that are Tebex-internal and must not be documented
INTERNAL_FIELDS = {"fingerprint", "fingerprint_raw_data", "vpn_detected", "source", "actions", "webstore_referral_id",
                   "buyer_credential_id", "game_currency", "verified", "lighthouse_account_id", "compliance_reference_url",
                   "settlement_hold", "email_immutable", "company_details", "currency_id", "account_id"}
APPLIED_FIELDS = ["complete_auto_redirect", "country", "creator_code", "cancel_url", "username", "expires_at"]
TEST_USERNAME = "e2e-assertions-user"

TEST_ITEMS = [{"package": {"name": "E2E Assertion Test", "price": 1.27, "type": "single"}, "qty": 1}]
TEST_SUBSCRIPTION_PACKAGE = {"name": "E2E Assertion Subscription", "price": 2.54, "type": "subscription", "expiry_period": "month", "expiry_length": 1}
TEST_COUNTRY = "NZ"
TEST_IP = "203.0.113.10"

# Patterns for subscription limits the platform does not enforce
DISPROVEN_SUBSCRIPTION_CLAIMS = [
    r"\b(only|one|1|single|a single)\s+subscription\s+(item|package)?\s*(may|can|is|per|allowed|at a time)",
    r"limited to (1|one) subscription",
    r"(cannot|can't|can not|may not)\s+be\s+(included|combined|mixed|purchased)\s+with\s+(one-time|one-off|single)",
]

# Requirements registry. Every test must name one of these; every entry must have at least one test.
REQUIREMENTS = {
    "CHK_001": "/checkout basket documents exactly the merchant basket fields the backend accepts",
    "CHK_002": "cancel_url is a documented request field returned as cancel_url; return_url is its standalone fallback",
    "CHK_003": "PUT /baskets/{ident} documents every merchant basket field and returns the Basket",
    "CHK_004": "POST /baskets documents every merchant basket field",
    "CHK_005": "No request body documents a Tebex-internal field (fingerprint, vpn_detected, source, ...)",
    "CHK_006": "No rate limit is documented for /checkout",
    "CHK_007": "ip is documented as optional on both basket-creation paths, described as the customer's IP and required for backend-server callers",
    "CHK_008": "The spec makes no claim that subscriptions can't be mixed with one-time items or that only one is allowed",
    "CHK_009": "/checkout shows a mixed basket as separate items entries, each with exactly one package",
    "CHK_010": "addPackage explains the one-package-per-request flow for mixed baskets",
    "CHK_011": "Every operation has a unique operationId and only uses declared tags",
    "CHK_012": "The top CHANGELOG.md entry matches info.version",
    "CHK_013": "username is documented on every basket create/update body, and targetUsername on /checkout items and addPackage",
    "CHK_014": "Response schemas match the backend's shapes (Payment usernames and decline_reason, PriceDetails.tax, RecurringPayment.amount, BasketRow.gift_username_id, Basket.payment)",
    "CHK_015": "Every error response of every operation documents its body",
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
    if field == "cancel_url":
        return basket.get("cancel_url") == value
    if field == "username":
        return basket.get("username") == value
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
    if field == "cancel_url":
        return "https://example.com/cancel-check"
    if field == "username":
        return TEST_USERNAME

# Spec tests

def assertExactFields(label: str, actual: set, expected: set):
    missing, extra = sorted(expected - actual), sorted(actual - expected)
    if missing or extra:
        writeTestFail(f"{label}: missing {missing}, not accepted by the backend {extra}")
    else:
        writeTestPass(f"{label} documents exactly the {len(expected)} merchant basket fields")

@requirement("CHK_001")
def testSpecCheckoutBasketFields():
    actual = set(requestProperties("/checkout", "post")["basket"]["properties"].keys())
    assertExactFields("/checkout basket", actual, CHECKOUT_BASKET_FIELDS)

@requirement("CHK_002")
def testSpecCancelUrlIsRequestField():
    bodies = {
        "/checkout basket": requestProperties("/checkout", "post")["basket"]["properties"],
        "POST /baskets": requestProperties("/baskets", "post"),
        "PUT /baskets/{ident}": requestProperties("/baskets/{ident}", "put"),
    }
    missing = [label for label, fields in bodies.items() if "cancel_url" not in fields]
    fallback = all("cancel_url" in fields.get("return_url", {}).get("description", "") for fields in bodies.values())
    if missing:
        writeTestFail(f"cancel_url is not documented on {missing}")
    elif "cancel_url" not in basketSchema():
        writeTestFail("cancel_url is missing from the Basket response")
    elif not fallback:
        writeTestFail("return_url descriptions must say it is the fallback when cancel_url is not set")
    else:
        writeTestPass("cancel_url is a request field and a Basket field; return_url is described as its fallback")

@requirement("CHK_003")
def testSpecUpdateBasketFields():
    route = SPEC["paths"]["/baskets/{ident}"]["put"]
    assertExactFields("PUT /baskets/{ident}", set(requestProperties("/baskets/{ident}", "put").keys()), UPDATE_FIELDS)
    print(f"  {purple('200 response')}", end='')
    schema = route["responses"]["200"].get("content", {}).get("application/json", {}).get("schema", {})
    if schema.get("$ref") == "#/components/schemas/Basket":
        writeTestPass("PUT /baskets/{ident} returns the Basket")
    else:
        writeTestFail("PUT /baskets/{ident} 200 response must return the Basket")

@requirement("CHK_004")
def testSpecCreateBasketFields():
    assertExactFields("POST /baskets", set(requestProperties("/baskets", "post").keys()), CREATE_FIELDS)

def requestPropertyNames(node) -> set:
    """
        Every property name under `properties` anywhere in a request body schema.
    """
    names = set()
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "properties" and isinstance(value, dict):
                names |= set(value.keys())
            names |= requestPropertyNames(value)
    elif isinstance(node, list):
        for value in node:
            names |= requestPropertyNames(value)
    return names

@requirement("CHK_005")
def testSpecNoInternalFieldsDocumented():
    routes = {}
    for path, operations in SPEC["paths"].items():
        for method, details in operations.items():
            if "requestBody" not in details:
                continue
            found = requestPropertyNames(details["requestBody"]) & INTERNAL_FIELDS
            if found:
                routes[f"{method.upper()} {path}"] = sorted(found)
    if routes:
        writeTestFail(f"internal fields are documented on {routes}")
    else:
        writeTestPass("no request body documents a Tebex-internal field")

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

def resolve(schema: dict) -> dict:
    while isinstance(schema, dict) and "$ref" in schema:
        name = schema["$ref"].split("/")[-1]
        schema = SPEC["components"]["schemas"][name]
    return schema

def schemaAt(schema: dict, path: str) -> dict:
    for part in path.split("."):
        schema = resolve(schema)
        if part == "[]":
            schema = schema["items"]
        else:
            schema = schema["properties"][part]
    return resolve(schema)

def acceptsType(schema: dict, wanted: str) -> bool:
    schema = resolve(schema)
    if "oneOf" in schema:
        return any(acceptsType(option, wanted) for option in schema["oneOf"])
    if wanted == "null":
        return bool(schema.get("nullable"))
    return schema.get("type", wanted) == wanted

@requirement("CHK_013")
def testSpecUsernameDocumented():
    bodies = {
        "/checkout basket": requestProperties("/checkout", "post")["basket"]["properties"],
        "POST /baskets": requestProperties("/baskets", "post"),
        "PUT /baskets/{ident}": requestProperties("/baskets/{ident}", "put"),
    }
    targets = {
        "CheckoutItem": SPEC["components"]["schemas"]["CheckoutItem"]["properties"],
        "addPackage": requestProperties("/baskets/{ident}/packages", "post"),
    }
    missing = [label for label, fields in bodies.items() if "username" not in fields]
    missing += [f"{label} targetUsername" for label, fields in targets.items() if "targetUsername" not in fields]
    if missing:
        writeTestFail(f"not documented: {missing}")
    else:
        writeTestPass("username is documented on all basket bodies; targetUsername on /checkout items and addPackage")

# (schema path, JSON type the backend sends) pairs taken from the backend transformers
RESPONSE_SHAPES = [
    ("Payment", "customer.username", "object"),
    ("Payment", "customer.username", "null"),
    ("Payment", "products.[].username", "object"),
    ("Payment", "products.[].id", "integer"),
    ("Payment", "products.[].variables.[]", "object"),
    ("Payment", "decline_reason", "object"),
    ("Payment", "decline_reason", "null"),
    ("Payment", "customer.country", "null"),
    ("PriceDetails", "tax", "number"),
    ("PriceDetails", "tax", "object"),
    ("RecurringPayment", "amount", "number"),
    ("RecurringPayment", "amount", "object"),
    ("BasketRow", "gift_username_id", "string"),
    ("BasketRow", "override", "number"),
    ("Basket", "payment", "null"),
    ("Basket", "discounts", "null"),
]

@requirement("CHK_014")
def testSpecResponseShapes():
    wrong = []
    for root, path, wanted in RESPONSE_SHAPES:
        schema = schemaAt(SPEC["components"]["schemas"][root], path)
        if not acceptsType(schema, wanted):
            wrong.append(f"{root}.{path} must accept {wanted}")
    payment = resolve(SPEC["components"]["schemas"]["Basket"]["properties"]["payment"])
    if "txnId" not in payment.get("properties", {}):
        wrong.append("Basket.payment must be the BasketPayment summary, not Payment")
    if wrong:
        writeTestFail(f"{wrong}")
    else:
        writeTestPass(f"{len(RESPONSE_SHAPES)} response shapes match the backend")

@requirement("CHK_015")
def testSpecErrorResponsesHaveBodies():
    missing = []
    responses = SPEC["components"].get("responses", {})
    for path, operations in SPEC["paths"].items():
        for method, details in operations.items():
            for code, response in details.get("responses", {}).items():
                if str(code).startswith("2"):
                    continue
                if "$ref" in response:
                    response = responses.get(response["$ref"].split("/")[-1], {})
                if not response.get("content"):
                    missing.append(f"{method.upper()} {path} {code}")
    if missing:
        writeTestFail(f"error responses without a body schema: {missing}")
    else:
        writeTestPass("every error response documents its body")

# Live tests

@requirement("CHK_001")
def testLiveCheckoutAppliesBasketFields():
    for field in APPLIED_FIELDS:
        print(f"  {purple(field)}", end='')
        value = extraFieldValue(field)
        if value is None:
            writeTestSkip("set assertions.creator_code in e2e_config.yaml to test")
            continue

        response = createCheckout({field: isoformat(value) if isinstance(value, datetime) else value})
        if response.status_code != 200:
            writeTestFail(f"/checkout with {field} returned {response.status_code}: {grey(response.text[:200])}")
            continue

        if reflected(field, value, response.json()):
            writeTestPass("accepted and applied")
        elif field == "expires_at":
            writeTestSkip("accepted but not applied; expires_at only applies on standalone projects")
        else:
            writeTestFail(f"accepted with 200 but not applied: {grey(response.json())}")

@requirement("CHK_002")
def testLiveReturnUrlBecomesCancelUrl():
    """
        Standalone projects only: without cancel_url, return_url is used as the basket's cancel_url.
    """
    response = createCheckout({"return_url": "https://example.com/return-check"})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    basket = response.json()
    if basket.get("cancel_url") == "https://example.com/return-check":
        writeTestPass("return_url is returned as cancel_url when cancel_url is not sent")
    else:
        writeTestSkip(f"cancel_url is {basket.get('cancel_url')!r}; expected the return_url on standalone projects only")

@requirement("CHK_002")
def testLiveCancelUrlWinsOverReturnUrl():
    response = createCheckout({"return_url": "https://example.com/return-check", "cancel_url": "https://example.com/cancel-check"})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    if response.json().get("cancel_url") == "https://example.com/cancel-check":
        writeTestPass("cancel_url in the request is returned as cancel_url")
    else:
        writeTestFail(f"cancel_url is {response.json().get('cancel_url')!r}")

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

@requirement("CHK_013")
def testLiveTargetUsernameMakesGift():
    basket = {"email": "e2e-assertions@tebex.io", "ip": TEST_IP, "username": TEST_USERNAME,
              "return_url": "https://example.com/return", "complete_url": "https://example.com/complete"}
    items = [TEST_ITEMS[0], dict(TEST_ITEMS[0], targetUsername="e2e-assertions-gift")]
    response = call("POST", "/checkout", {"basket": basket, "items": items})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    rows = response.json().get("rows") or []
    gifts = [row.get("gift_username_id") for row in rows]
    if response.json().get("username") == TEST_USERNAME and "e2e-assertions-gift" in gifts:
        writeTestPass("basket username is set and targetUsername is returned as gift_username_id")
    else:
        writeTestFail(f"username {response.json().get('username')!r}, gift_username_id values {gifts}")

def jsonType(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    return "object"

def schemaMismatches(schema: dict, value, path: str) -> list:
    """
        Checks documented fields only: undocumented response fields are allowed.
    """
    schema = resolve(schema)
    if "oneOf" in schema:
        if value is None and schema.get("nullable"):
            return []
        results = [schemaMismatches(option, value, path) for option in schema["oneOf"]]
        return [] if any(not result for result in results) else [f"{path}: {jsonType(value)} matches no oneOf option"]
    actual = jsonType(value)
    expected = schema.get("type")
    if actual == "null":
        return [] if schema.get("nullable") or expected is None else [f"{path}: null but not nullable"]
    if expected is None or expected == actual or (expected == "number" and actual == "integer"):
        pass
    else:
        return [f"{path}: {actual}, spec says {expected}"]
    problems = []
    if actual == "object":
        for key, child in schema.get("properties", {}).items():
            if key in value:
                problems += schemaMismatches(child, value[key], f"{path}.{key}")
    elif actual == "array" and "items" in schema:
        for index, child in enumerate(value):
            problems += schemaMismatches(schema["items"], child, f"{path}[{index}]")
    return problems

@requirement("CHK_014")
def testLiveBasketMatchesSchema():
    response = createCheckout({"username": TEST_USERNAME})
    if response.status_code != 200:
        writeTestFail(f"/checkout returned {response.status_code}: {grey(response.text[:200])}")
        return
    ident = response.json()["ident"]
    for label, body in [("POST /checkout", response.json()), ("GET /baskets/{ident}", call("GET", f"/baskets/{ident}").json())]:
        print(f"  {purple(label)}", end='')
        problems = schemaMismatches(SPEC["components"]["schemas"]["Basket"], body, "Basket")
        if problems:
            writeTestFail(f"{problems}")
        else:
            writeTestPass("every documented field matches the Basket schema")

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
        testSpecCancelUrlIsRequestField,
        testSpecUpdateBasketFields,
        testSpecCreateBasketFields,
        testSpecNoInternalFieldsDocumented,
        testSpecNoRateLimitDocumented,
        testSpecIpDocumentedOnBasketCreation,
        testSpecNoDisprovenSubscriptionClaims,
        testSpecCheckoutMixedBasketExample,
        testSpecAddPackageMixedFlow,
        testSpecOperationIdsAndTags,
        testSpecChangelogMatchesVersion,
        testSpecUsernameDocumented,
        testSpecResponseShapes,
        testSpecErrorResponsesHaveBodies,
    ])

    if "--spec-only" in sys.argv:
        print(f"\n{yellow('Live tests skipped: --spec-only')}")
    elif hasCredentials():
        runSection(f"Live ({API_PATH})", [
            testLiveCheckoutAppliesBasketFields,
            testLiveReturnUrlBecomesCancelUrl,
            testLiveCancelUrlWinsOverReturnUrl,
            testLiveUpdateAfterCheckout,
            testLiveRateLimitHeaders,
            testLiveCheckoutAcceptsIp,
            testLiveCheckoutWithoutIpNotRejected,
            testLiveCheckoutMixedBasket,
            testLiveAddPackageMixedBasket,
            testLiveTargetUsernameMakesGift,
            testLiveBasketMatchesSchema,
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
