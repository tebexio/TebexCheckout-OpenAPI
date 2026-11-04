# Checkout API v1.2.0
-------
- You may now schedule a price increase on an existing recurring payment, so that it will take place at the next renewal interval rather than immediately.
    - Added `immediate` (boolean, default `true`) to the `PUT /recurring-payments/{reference}` request body. Pass `false` to schedule the change.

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
