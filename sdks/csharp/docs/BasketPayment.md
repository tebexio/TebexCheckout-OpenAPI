# TebexCheckout.Model.BasketPayment
A summary of the basket's latest payment, or `null` when there is none to report. It has one of two shapes: - When the basket is complete: the payment summary (`txnId`, `date`, `amount`, `status` and so on). - When the latest payment attempt was declined: only `txnId` and `reason`.  Use `GET /payments/{txnId}?type=txn_id` to fetch the full `Payment`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**TxnId** | **string** | The transaction ID of the payment. | [optional] 
**Date** | **string** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] 
**Email** | **string** |  | [optional] 
**Name** | **string** |  | [optional] 
**Currency** | **string** |  | [optional] 
**Country** | **string** |  | [optional] 
**Amount** | **float?** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. | [optional] 
**CheckoutCurrency** | **string** |  | [optional] 
**CompleteUrl** | **string** |  | [optional] 
**Status** | **string** | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). | [optional] 
**PaymentMethodName** | **string** | The identifier of the payment method used. | [optional] 
**PaidByVerifiedCustomer** | **bool** |  | [optional] 
**PaymentCompleteMessage** | **string** | Your project&#39;s payment complete message, if one is set. | [optional] 
**RecurringPayments** | [**List&lt;BasketPaymentRecurringPaymentsInner&gt;**](BasketPaymentRecurringPaymentsInner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. | [optional] 
**Reason** | **string** | Only present when the latest payment attempt was declined. The decline reason code. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

