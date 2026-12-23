# TebexCheckout.Model.RecurringPayment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int** |  | [optional] 
**CreatedAt** | **DateTime** |  | [optional] 
**UpdatedAt** | **DateTime** |  | [optional] 
**PausedAt** | **string** | When the recurring payment was paused (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] 
**PausedUntil** | **string** | When a paused recurring payment will be reactivated (&#x60;YYYY-MM-DD HH:MM:SS&#x60;), or &#x60;null&#x60; for an indefinite pause. | [optional] 
**NextPaymentDate** | **string** | The date of the next renewal (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). The response to reactivating a recurring payment with &#x60;PUT /recurring-payments/{reference}/status&#x60; returns it in ISO 8601 format instead. | [optional] 
**Reference** | **string** | The recurring payment reference without the &#x60;tbx-r-&#x60; prefix. Endpoints accept the reference with or without the prefix. | [optional] 
**AccountId** | **int** |  | [optional] 
**Interval** | **string** | The billing interval as an ISO 8601 duration. | [optional] 
**Period** | **string** | The same as &#x60;interval&#x60;. | [optional] 
**CancelledAt** | **string** | When the recurring payment was cancelled (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). Only set once it is actually cancelled. | [optional] 
**CancellationRequestedAt** | **string** | When cancellation was requested (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;), for example with &#x60;DELETE /recurring-payments/{reference}&#x60;. The recurring payment is cancelled at its next renewal. | [optional] 
**Status** | [**RecurringPaymentStatus**](RecurringPaymentStatus.md) |  | [optional] 
**Amount** | [**RecurringPaymentAmount**](RecurringPaymentAmount.md) |  | [optional] 
**CancelReason** | **string** | A human-readable explanation of how the recurring payment was cancelled. | [optional] 
**Links** | [**RecurringPaymentLinks**](RecurringPaymentLinks.md) |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

