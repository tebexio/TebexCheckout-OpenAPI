# TebexCheckoutApi.BasketPayment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**txnId** | **String** | The transaction ID of the payment. | [optional] 
**date** | **String** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] 
**email** | **String** |  | [optional] 
**name** | **String** |  | [optional] 
**currency** | **String** |  | [optional] 
**country** | **String** |  | [optional] 
**amount** | **Number** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. | [optional] 
**checkoutCurrency** | **String** |  | [optional] 
**completeUrl** | **String** |  | [optional] 
**status** | **String** | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). | [optional] 
**paymentMethodName** | **String** | The identifier of the payment method used. | [optional] 
**paidByVerifiedCustomer** | **Boolean** |  | [optional] 
**paymentCompleteMessage** | **String** | Your project&#39;s payment complete message, if one is set. | [optional] 
**recurringPayments** | [**[BasketPaymentRecurringPaymentsInner]**](BasketPaymentRecurringPaymentsInner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. | [optional] 
**reason** | **String** | Only present when the latest payment attempt was declined. The decline reason code. | [optional] 



## Enum: StatusEnum


* `complete` (value: `"complete"`)

* `pending` (value: `"pending"`)




