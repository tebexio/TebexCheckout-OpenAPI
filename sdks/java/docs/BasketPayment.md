

# BasketPayment

A summary of the basket's latest payment, or `null` when there is none to report. It has one of two shapes: - When the basket is complete: the payment summary (`txnId`, `date`, `amount`, `status` and so on). - When the latest payment attempt was declined: only `txnId` and `reason`.  Use `GET /payments/{txnId}?type=txn_id` to fetch the full `Payment`.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**txnId** | **String** | The transaction ID of the payment. |  [optional] |
|**date** | **String** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). |  [optional] |
|**email** | **String** |  |  [optional] |
|**name** | **String** |  |  [optional] |
|**currency** | **String** |  |  [optional] |
|**country** | **String** |  |  [optional] |
|**amount** | **Float** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. |  [optional] |
|**checkoutCurrency** | **String** |  |  [optional] |
|**completeUrl** | **String** |  |  [optional] |
|**status** | [**StatusEnum**](#StatusEnum) | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). |  [optional] |
|**paymentMethodName** | **String** | The identifier of the payment method used. |  [optional] |
|**paidByVerifiedCustomer** | **Boolean** |  |  [optional] |
|**paymentCompleteMessage** | **String** | Your project&#39;s payment complete message, if one is set. |  [optional] |
|**recurringPayments** | [**List&lt;BasketPaymentRecurringPaymentsInner&gt;**](BasketPaymentRecurringPaymentsInner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. |  [optional] |
|**reason** | **String** | Only present when the latest payment attempt was declined. The decline reason code. |  [optional] |



## Enum: StatusEnum

| Name | Value |
|---- | -----|
| COMPLETE | &quot;complete&quot; |
| PENDING | &quot;pending&quot; |



