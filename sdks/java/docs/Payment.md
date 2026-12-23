

# Payment


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**transactionId** | **String** |  |  [optional] |
|**status** | [**PaymentStatus**](PaymentStatus.md) |  |  [optional] |
|**paymentSequence** | **String** | One of &#x60;oneoff&#x60;, &#x60;first&#x60; (the first payment of a subscription), &#x60;recurring&#x60; (a renewal), &#x60;single&#x60; or &#x60;mixed&#x60;. |  [optional] |
|**createdAt** | **OffsetDateTime** |  |  [optional] |
|**creatorCode** | **String** | The creator code used for this payment. |  [optional] |
|**creatorCodeId** | **Integer** | The ID of the creator code. Only set on renewal payments. |  [optional] |
|**price** | [**PaymentPrice**](PaymentPrice.md) |  |  [optional] |
|**pricePaid** | [**PaymentPricePaid**](PaymentPricePaid.md) |  |  [optional] |
|**paymentMethod** | [**PaymentPaymentMethod**](PaymentPaymentMethod.md) |  |  [optional] |
|**revenueShare** | [**List&lt;PaymentRevenueShare&gt;**](PaymentRevenueShare.md) |  |  [optional] |
|**revShareAmount** | **Float** | The amount paid to the creator code&#39;s wallet. Only set on renewal payments. |  [optional] |
|**declineReason** | [**PaymentDeclineReason**](PaymentDeclineReason.md) |  |  [optional] |
|**fees** | [**PaymentFees**](PaymentFees.md) |  |  [optional] |
|**customer** | [**PaymentCustomer**](PaymentCustomer.md) |  |  [optional] |
|**products** | [**List&lt;PaymentProductsInner&gt;**](PaymentProductsInner.md) |  |  [optional] |
|**coupons** | [**List&lt;PaymentCoupon&gt;**](PaymentCoupon.md) |  |  [optional] |
|**giftCards** | [**List&lt;PaymentGiftCard&gt;**](PaymentGiftCard.md) |  |  [optional] |
|**recurringPaymentReference** | **String** | The recurring payment created or renewed by this payment. &#x60;null&#x60; when there is none, or when a payment created more than one recurring payment. |  [optional] |
|**custom** | **Object** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. |  [optional] |
|**currencySymbol** | **String** | The currency symbol, when regional pricing was used. |  [optional] |
|**paymentMethodSaved** | **Boolean** | Whether the customer saved their payment method. |  [optional] |
|**paidByVerifiedCustomer** | **Boolean** |  |  [optional] |
|**settledAt** | **OffsetDateTime** | When the payment was settled to your wallet. |  [optional] |



