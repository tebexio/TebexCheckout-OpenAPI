

# RecurringPaymentStatus

The current status of the recurring payment. The `id` and `description` values are: - 1 `Pending` - 2 `Active` - 3 `Overdue` - 4 `Expired` - 5 `Cancelled` - 6 `Paused` - 7 `Pending Downgrade` - 8 `Trial` - 9 `Pending Upgrade`: a scheduled upgrade. The recurring payment remains active and returns to `Active` once the upgrade is applied at the next renewal.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **Integer** |  |  [optional] |
|**propertyClass** | **String** |  |  [optional] |
|**description** | **String** | Human-readable status, e.g. &#x60;Active&#x60;, &#x60;Paused&#x60;, &#x60;Pending Upgrade&#x60;. |  [optional] |
|**active** | **Integer** | &#x60;1&#x60; when the recurring payment is active, otherwise &#x60;0&#x60;. |  [optional] |



