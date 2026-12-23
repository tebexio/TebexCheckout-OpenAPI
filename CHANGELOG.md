# Checkout API v1.3.0
-------
The spec now matches what the Checkout API accepts and returns. Several fields the API already accepted or returned were missing from the spec or had the wrong type.

- `username` can be sent on `POST /baskets`, `PUT /baskets/{ident}` and the `/checkout` basket. It is the customer's user ID on your platform. Projects that identify customers (for example game server stores) must set it before checkout; standalone projects can leave it out.
    - `targetUsername` on `/checkout` items and on `POST /baskets/{ident}/packages` delivers that package to another user as a gift. It is returned as `rows[].gift_username_id`.
    - Added a `usernameAndGift` request example to `POST /checkout`.
- Documented other basket fields the API accepts:
    - `POST /baskets`: `name`, `cancel_url`, `state_id`, `postal_code`, and `expires_at` (standalone projects only).
    - `PUT /baskets/{ident}`: `email`, `username`, `ip`, `custom`, `return_url`, `complete_url` and `cancel_url`. The response is the updated `Basket`.
    - `/checkout` basket: `name`, `country`, `state_id`, `postal_code`, `creator_code`, `complete_auto_redirect`, `cancel_url`, and `expires_at` (standalone projects only).
    - `/checkout` items: item-level `type` and `revenue_share`.
    - `POST /baskets/{ident}/packages`: top-level `custom`.
    - `Package`: `id` and `trial_days` to start a free trial configured on a package in your project, `regional_currency_code` for `PUT /recurring-payments/{reference}`, and `week` as an `expiry_period`. `name` and `price` are required, and their limits are documented.
    - `Sale`: `name`, `discount_type` and `amount` are required. Adding a sale replaces the sale previously added through the API; sales configured on your project still apply.
- Added `GET /payments/{txnId}/invoice?type=txn_id`, which returns the invoice PDF for Checkout for Business payments.
- Corrected response schemas to match the API:
    - `Payment`: `customer.username` and `products[].username` are `PaymentUsername` objects, `decline_reason` is an object, `products[].id` is an integer, and `products[].variables` are objects. `revenue_share`, `coupons` and `gift_cards` have their own schemas. Added `creator_code`, `settled_at`, `base_currency` amounts, `products[].servers` and other fields.
    - `Basket.payment` is a `BasketPayment` summary, not a `Payment`. `priceDetails.tax` is a `TaxDetails` object, or `0` before tax is calculated. Added schemas for the basket's `coupons`, `giftcards` and `priceDetails` discounts, sales and gift cards, and added `company_details`.
    - `BasketRow.gift_username_id` is a string and `BasketRow.override` is a number.
    - `RecurringPayment.amount` is a number (an object only for older recurring payments). Dates such as `paused_at` are `YYYY-MM-DD HH:MM:SS` strings. Added `period`.
- Documented the error responses of every endpoint, including `401` and `403`, with their two body shapes: `ErrorResponse` (`application/problem+json`) and `PlainErrorResponse`. `ErrorResponse` now includes `error_code`, `field_details` and `meta`.
- Recurring payments:
    - `"immediate": false` only schedules price increases. Changing the billing frequency applies from the next renewal. The statuses that return `400` are listed.
    - `DELETE /recurring-payments/{reference}` cancels at the next renewal and sets `cancellation_requested_at`.
    - `paused_until` is optional. `PUT /recurring-payments/{reference}/status` returns `400`, not `422`, when the recurring payment is already in the requested state.
    - All recurring payment status ids are listed.
- Refunds: listed the reasons a refund is refused with `422`, and noted that the refunded payment usually has the status `Refund Pending`.
- SDKs regenerated from the 1.3.0 spec. Models now accept response fields that the spec does not list, so new API fields no longer break parsing.
    - SDK note: the model types listed under the response schema corrections change. Real API responses did not parse with the old types.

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
