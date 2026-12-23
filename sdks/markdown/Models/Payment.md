# Payment
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **transaction\_id** | **String** |  | [optional] [default to null] |
| **status** | [**Payment_status**](Payment_status.md) |  | [optional] [default to null] |
| **payment\_sequence** | **String** | One of &#x60;oneoff&#x60;, &#x60;first&#x60; (the first payment of a subscription), &#x60;recurring&#x60; (a renewal), &#x60;single&#x60; or &#x60;mixed&#x60;. | [optional] [default to null] |
| **created\_at** | **Date** |  | [optional] [default to null] |
| **creator\_code** | **String** | The creator code used for this payment. | [optional] [default to null] |
| **creator\_code\_id** | **Integer** | The ID of the creator code. Only set on renewal payments. | [optional] [default to null] |
| **price** | [**Payment_price**](Payment_price.md) |  | [optional] [default to null] |
| **price\_paid** | [**Payment_price_paid**](Payment_price_paid.md) |  | [optional] [default to null] |
| **payment\_method** | [**Payment_payment_method**](Payment_payment_method.md) |  | [optional] [default to null] |
| **revenue\_share** | [**List**](PaymentRevenueShare.md) |  | [optional] [default to null] |
| **rev\_share\_amount** | **Float** | The amount paid to the creator code&#39;s wallet. Only set on renewal payments. | [optional] [default to null] |
| **decline\_reason** | [**PaymentDeclineReason**](PaymentDeclineReason.md) |  | [optional] [default to null] |
| **fees** | [**Payment_fees**](Payment_fees.md) |  | [optional] [default to null] |
| **customer** | [**Payment_customer**](Payment_customer.md) |  | [optional] [default to null] |
| **products** | [**List**](Payment_products_inner.md) |  | [optional] [default to null] |
| **coupons** | [**List**](PaymentCoupon.md) |  | [optional] [default to null] |
| **gift\_cards** | [**List**](PaymentGiftCard.md) |  | [optional] [default to null] |
| **recurring\_payment\_reference** | **String** | The recurring payment created or renewed by this payment. &#x60;null&#x60; when there is none, or when a payment created more than one recurring payment. | [optional] [default to null] |
| **custom** | [**oas_any_type_not_mapped**](.md) | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional] [default to null] |
| **currency\_symbol** | **String** | The currency symbol, when regional pricing was used. | [optional] [default to null] |
| **payment\_method\_saved** | **Boolean** | Whether the customer saved their payment method. | [optional] [default to null] |
| **paid\_by\_verified\_customer** | **Boolean** |  | [optional] [default to null] |
| **settled\_at** | **Date** | When the payment was settled to your wallet. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

