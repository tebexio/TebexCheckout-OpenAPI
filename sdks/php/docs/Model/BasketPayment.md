# # BasketPayment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**txn_id** | **string** | The transaction ID of the payment. | [optional]
**date** | **string** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional]
**email** | **string** |  | [optional]
**name** | **string** |  | [optional]
**currency** | **string** |  | [optional]
**country** | **string** |  | [optional]
**amount** | **float** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. | [optional]
**checkout_currency** | **string** |  | [optional]
**complete_url** | **string** |  | [optional]
**status** | **string** | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). | [optional]
**payment_method_name** | **string** | The identifier of the payment method used. | [optional]
**paid_by_verified_customer** | **bool** |  | [optional]
**payment_complete_message** | **string** | Your project&#39;s payment complete message, if one is set. | [optional]
**recurring_payments** | [**\TebexCheckout\Model\BasketPaymentRecurringPaymentsInner[]**](BasketPaymentRecurringPaymentsInner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. | [optional]
**reason** | **string** | Only present when the latest payment attempt was declined. The decline reason code. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
