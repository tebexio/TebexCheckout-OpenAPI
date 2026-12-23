# # RecurringPayment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional]
**created_at** | **\DateTime** |  | [optional]
**updated_at** | **\DateTime** |  | [optional]
**paused_at** | **string** | When the recurring payment was paused (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional]
**paused_until** | **string** | When a paused recurring payment will be reactivated (&#x60;YYYY-MM-DD HH:MM:SS&#x60;), or &#x60;null&#x60; for an indefinite pause. | [optional]
**next_payment_date** | **string** | The date of the next renewal (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). The response to reactivating a recurring payment with &#x60;PUT /recurring-payments/{reference}/status&#x60; returns it in ISO 8601 format instead. | [optional]
**reference** | **string** | The recurring payment reference without the &#x60;tbx-r-&#x60; prefix. Endpoints accept the reference with or without the prefix. | [optional]
**account_id** | **int** |  | [optional]
**interval** | **string** | The billing interval as an ISO 8601 duration. | [optional]
**period** | **string** | The same as &#x60;interval&#x60;. | [optional]
**cancelled_at** | **string** | When the recurring payment was cancelled (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). Only set once it is actually cancelled. | [optional]
**cancellation_requested_at** | **string** | When cancellation was requested (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;), for example with &#x60;DELETE /recurring-payments/{reference}&#x60;. The recurring payment is cancelled at its next renewal. | [optional]
**status** | [**\TebexCheckout\Model\RecurringPaymentStatus**](RecurringPaymentStatus.md) |  | [optional]
**amount** | [**\TebexCheckout\Model\RecurringPaymentAmount**](RecurringPaymentAmount.md) |  | [optional]
**cancel_reason** | **string** | A human-readable explanation of how the recurring payment was cancelled. | [optional]
**links** | [**\TebexCheckout\Model\RecurringPaymentLinks**](RecurringPaymentLinks.md) |  | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
