# # Payment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **string** |  | [optional]
**status** | [**\TebexCheckout\Model\PaymentStatus**](PaymentStatus.md) |  | [optional]
**payment_sequence** | **string** | One of &#x60;oneoff&#x60;, &#x60;first&#x60; (the first payment of a subscription), &#x60;recurring&#x60; (a renewal), &#x60;single&#x60; or &#x60;mixed&#x60;. | [optional]
**created_at** | **\DateTime** |  | [optional]
**creator_code** | **string** | The creator code used for this payment. | [optional]
**creator_code_id** | **int** | The ID of the creator code. Only set on renewal payments. | [optional]
**price** | [**\TebexCheckout\Model\PaymentPrice**](PaymentPrice.md) |  | [optional]
**price_paid** | [**\TebexCheckout\Model\PaymentPricePaid**](PaymentPricePaid.md) |  | [optional]
**payment_method** | [**\TebexCheckout\Model\PaymentPaymentMethod**](PaymentPaymentMethod.md) |  | [optional]
**revenue_share** | [**\TebexCheckout\Model\PaymentRevenueShare[]**](PaymentRevenueShare.md) |  | [optional]
**rev_share_amount** | **float** | The amount paid to the creator code&#39;s wallet. Only set on renewal payments. | [optional]
**decline_reason** | [**\TebexCheckout\Model\PaymentDeclineReason**](PaymentDeclineReason.md) |  | [optional]
**fees** | [**\TebexCheckout\Model\PaymentFees**](PaymentFees.md) |  | [optional]
**customer** | [**\TebexCheckout\Model\PaymentCustomer**](PaymentCustomer.md) |  | [optional]
**products** | [**\TebexCheckout\Model\PaymentProductsInner[]**](PaymentProductsInner.md) |  | [optional]
**coupons** | [**\TebexCheckout\Model\PaymentCoupon[]**](PaymentCoupon.md) |  | [optional]
**gift_cards** | [**\TebexCheckout\Model\PaymentGiftCard[]**](PaymentGiftCard.md) |  | [optional]
**recurring_payment_reference** | **string** | The recurring payment created or renewed by this payment. &#x60;null&#x60; when there is none, or when a payment created more than one recurring payment. | [optional]
**custom** | **mixed** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional]
**currency_symbol** | **string** | The currency symbol, when regional pricing was used. | [optional]
**payment_method_saved** | **bool** | Whether the customer saved their payment method. | [optional]
**paid_by_verified_customer** | **bool** |  | [optional]
**settled_at** | **\DateTime** | When the payment was settled to your wallet. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
