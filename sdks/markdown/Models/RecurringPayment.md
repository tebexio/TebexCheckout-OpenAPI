# RecurringPayment
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **id** | **Integer** |  | [optional] [default to null] |
| **created\_at** | **Date** |  | [optional] [default to null] |
| **updated\_at** | **Date** |  | [optional] [default to null] |
| **paused\_at** | **String** | When the recurring payment was paused (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] [default to null] |
| **paused\_until** | **String** | When a paused recurring payment will be reactivated (&#x60;YYYY-MM-DD HH:MM:SS&#x60;), or &#x60;null&#x60; for an indefinite pause. | [optional] [default to null] |
| **next\_payment\_date** | **String** | The date of the next renewal (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). The response to reactivating a recurring payment with &#x60;PUT /recurring-payments/{reference}/status&#x60; returns it in ISO 8601 format instead. | [optional] [default to null] |
| **reference** | **String** | The recurring payment reference without the &#x60;tbx-r-&#x60; prefix. Endpoints accept the reference with or without the prefix. | [optional] [default to null] |
| **account\_id** | **Integer** |  | [optional] [default to null] |
| **interval** | **String** | The billing interval as an ISO 8601 duration. | [optional] [default to null] |
| **period** | **String** | The same as &#x60;interval&#x60;. | [optional] [default to null] |
| **cancelled\_at** | **String** | When the recurring payment was cancelled (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). Only set once it is actually cancelled. | [optional] [default to null] |
| **cancellation\_requested\_at** | **String** | When cancellation was requested (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;), for example with &#x60;DELETE /recurring-payments/{reference}&#x60;. The recurring payment is cancelled at its next renewal. | [optional] [default to null] |
| **status** | [**RecurringPayment_status**](RecurringPayment_status.md) |  | [optional] [default to null] |
| **amount** | [**RecurringPayment_amount**](RecurringPayment_amount.md) |  | [optional] [default to null] |
| **cancel\_reason** | **String** | A human-readable explanation of how the recurring payment was cancelled. | [optional] [default to null] |
| **links** | [**RecurringPayment_links**](RecurringPayment_links.md) |  | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

