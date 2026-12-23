# updateRecurringPayment_request
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **status** | **String** | Your desired state of the recurring payment. Provide &#x60;Paused&#x60; to pause a recurring payment, or &#x60;Active&#x60; to resume it. Case-sensitive. | [default to null] |
| **paused\_until** | **String** | Optional when pausing: an ISO8601 formatted date after today on which the payment should be reactivated. Leave it out to pause until you set the status back to &#x60;Active&#x60;. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

