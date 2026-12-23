# BasketPayment
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **txnId** | **String** | The transaction ID of the payment. | [optional] [default to null] |
| **date** | **String** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] [default to null] |
| **email** | **String** |  | [optional] [default to null] |
| **name** | **String** |  | [optional] [default to null] |
| **currency** | **String** |  | [optional] [default to null] |
| **country** | **String** |  | [optional] [default to null] |
| **amount** | **Float** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. | [optional] [default to null] |
| **checkoutCurrency** | **String** |  | [optional] [default to null] |
| **completeUrl** | **String** |  | [optional] [default to null] |
| **status** | **String** | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). | [optional] [default to null] |
| **paymentMethodName** | **String** | The identifier of the payment method used. | [optional] [default to null] |
| **paidByVerifiedCustomer** | **Boolean** |  | [optional] [default to null] |
| **paymentCompleteMessage** | **String** | Your project&#39;s payment complete message, if one is set. | [optional] [default to null] |
| **recurringPayments** | [**List**](BasketPayment_recurringPayments_inner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. | [optional] [default to null] |
| **reason** | **String** | Only present when the latest payment attempt was declined. The decline reason code. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

