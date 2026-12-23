# TebexCheckout.Model.Payment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**TransactionId** | **string** |  | [optional] 
**Status** | [**PaymentStatus**](PaymentStatus.md) |  | [optional] 
**PaymentSequence** | **string** | One of &#x60;oneoff&#x60;, &#x60;first&#x60; (the first payment of a subscription), &#x60;recurring&#x60; (a renewal), &#x60;single&#x60; or &#x60;mixed&#x60;. | [optional] 
**CreatedAt** | **DateTime** |  | [optional] 
**CreatorCode** | **string** | The creator code used for this payment. | [optional] 
**CreatorCodeId** | **int?** | The ID of the creator code. Only set on renewal payments. | [optional] 
**Price** | [**PaymentPrice**](PaymentPrice.md) |  | [optional] 
**PricePaid** | [**PaymentPricePaid**](PaymentPricePaid.md) |  | [optional] 
**PaymentMethod** | [**PaymentPaymentMethod**](PaymentPaymentMethod.md) |  | [optional] 
**RevenueShare** | [**List&lt;PaymentRevenueShare&gt;**](PaymentRevenueShare.md) |  | [optional] 
**RevShareAmount** | **float?** | The amount paid to the creator code&#39;s wallet. Only set on renewal payments. | [optional] 
**DeclineReason** | [**PaymentDeclineReason**](PaymentDeclineReason.md) |  | [optional] 
**Fees** | [**PaymentFees**](PaymentFees.md) |  | [optional] 
**Customer** | [**PaymentCustomer**](PaymentCustomer.md) |  | [optional] 
**Products** | [**List&lt;PaymentProductsInner&gt;**](PaymentProductsInner.md) |  | [optional] 
**Coupons** | [**List&lt;PaymentCoupon&gt;**](PaymentCoupon.md) |  | [optional] 
**GiftCards** | [**List&lt;PaymentGiftCard&gt;**](PaymentGiftCard.md) |  | [optional] 
**RecurringPaymentReference** | **string** | The recurring payment created or renewed by this payment. &#x60;null&#x60; when there is none, or when a payment created more than one recurring payment. | [optional] 
**Custom** | **Object** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional] 
**CurrencySymbol** | **string** | The currency symbol, when regional pricing was used. | [optional] 
**PaymentMethodSaved** | **bool** | Whether the customer saved their payment method. | [optional] 
**PaidByVerifiedCustomer** | **bool** |  | [optional] 
**SettledAt** | **DateTime?** | When the payment was settled to your wallet. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

