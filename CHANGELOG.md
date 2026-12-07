# Checkout API v1.2.0
-------
- You may now schedule a price increase on an existing recurring payment, so that it will take place at the next renewal interval rather than immediately.
    - Added `immediate` (boolean, default `true`) to the `PUT /recurring-payments/{reference}` request body. Pass `false` to schedule the change.
- Corrected subscription documentation. A basket can contain one-time (`single`) and `subscription` packages together; the previous "only one subscription item" and "cannot be included with one-time payment items" statements were incorrect.
    - `POST /checkout`: add a separate `items` entry for each package. Added a `singleAndSubscription` request example.
    - `POST /baskets/{ident}/packages`: each request adds one package. Call it once per package against the same basket to mix one-time and subscription packages.
    - Each subscription package creates its own recurring payment when the basket is paid. Subscriptions need `package.expiry_period` and `package.expiry_length`.
    - `POST /baskets/{ident}/packages` request `type` now documents `default: single` and that `package.type` takes precedence; removed the invalid `required: [single]` on that property.
    - Clarified `Basket.recurring_items` and `BasketRow.recurring_price` (per-unit renewal price).
    - `PriceDetails.recurring` is now typed as a nullable object (`amount`, `tax`, `period`) instead of `boolean`, and documented as legacy (`null` for current baskets).
- `ip` has been added to the `/checkout` basket schema and example, and its description on `POST /baskets` and `POST /checkout` now explains when it is needed. It is optional, but required when the basket is created from a backend server, and must be the customer's IP address, not your server's.
    - A missing or invalid value is filled in when the customer opens checkout, but a valid IP you send is never replaced, so sending your server's IP makes every customer appear to share one address and can cause legitimate payments to be challenged or blocked.
    - SDK note: regenerated SDKs will change the type of `PriceDetails.recurring`.
- Declared the `Checkout` tag used by `POST /checkout`.

# Checkout API v1.1.0
-------
- Checkout API now supports baskets with both single and subscription packages in a single transaction.
    - Added `Package.type` which replaces `Basket.type`. Type may be `single` or `subscription`.
    - Changed `Package.metaData -> Package.custom`
- Authorization is now included with bundled SDKs
- Added models for webhooks and webhook subjects
    - `TebexWebhook`
    - `PaymentSubject`
    - `RecurringPaymentSubject`
- Removed `RecurringPeriod` model
- Removed `Basket.recurringPeriod`
- Removed `Basket.recurringNextPaymentDate`

# Checkout API v1.0.0
---------
- Initial release.
