# TebexCheckout.Model.RecurringPaymentStatus
The current status of the recurring payment. The `id` and `description` values are: - 1 `Pending` - 2 `Active` - 3 `Overdue` - 4 `Expired` - 5 `Cancelled` - 6 `Paused` - 7 `Pending Downgrade` - 8 `Trial` - 9 `Pending Upgrade`: a scheduled upgrade. The recurring payment remains active and returns to `Active` once the upgrade is applied at the next renewal.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int** |  | [optional] 
**Class** | **string** |  | [optional] 
**Description** | **string** | Human-readable status, e.g. &#x60;Active&#x60;, &#x60;Paused&#x60;, &#x60;Pending Upgrade&#x60;. | [optional] 
**Active** | **int** | &#x60;1&#x60; when the recurring payment is active, otherwise &#x60;0&#x60;. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

