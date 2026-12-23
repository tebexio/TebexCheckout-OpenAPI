

# RecurringPayment


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **Integer** |  |  [optional] |
|**createdAt** | **OffsetDateTime** |  |  [optional] |
|**updatedAt** | **OffsetDateTime** |  |  [optional] |
|**pausedAt** | **String** | When the recurring payment was paused (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). |  [optional] |
|**pausedUntil** | **String** | When a paused recurring payment will be reactivated (&#x60;YYYY-MM-DD HH:MM:SS&#x60;), or &#x60;null&#x60; for an indefinite pause. |  [optional] |
|**nextPaymentDate** | **String** | The date of the next renewal (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). The response to reactivating a recurring payment with &#x60;PUT /recurring-payments/{reference}/status&#x60; returns it in ISO 8601 format instead. |  [optional] |
|**reference** | **String** | The recurring payment reference without the &#x60;tbx-r-&#x60; prefix. Endpoints accept the reference with or without the prefix. |  [optional] |
|**accountId** | **Integer** |  |  [optional] |
|**interval** | **String** | The billing interval as an ISO 8601 duration. |  [optional] |
|**period** | **String** | The same as &#x60;interval&#x60;. |  [optional] |
|**cancelledAt** | **String** | When the recurring payment was cancelled (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). Only set once it is actually cancelled. |  [optional] |
|**cancellationRequestedAt** | **String** | When cancellation was requested (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;), for example with &#x60;DELETE /recurring-payments/{reference}&#x60;. The recurring payment is cancelled at its next renewal. |  [optional] |
|**status** | [**RecurringPaymentStatus**](RecurringPaymentStatus.md) |  |  [optional] |
|**amount** | [**RecurringPaymentAmount**](RecurringPaymentAmount.md) |  |  [optional] |
|**cancelReason** | **String** | A human-readable explanation of how the recurring payment was cancelled. |  [optional] |
|**links** | [**RecurringPaymentLinks**](RecurringPaymentLinks.md) |  |  [optional] |



