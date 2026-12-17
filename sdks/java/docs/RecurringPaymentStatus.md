

# RecurringPaymentStatus

The current status of the recurring payment. A recurring payment with a scheduled upgrade has status `id` 9 with description `Pending Upgrade`; it remains active and returns to `Active` once the upgrade is applied at the next renewal.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **Integer** |  |  [optional] |
|**propertyClass** | **String** |  |  [optional] |
|**description** | **String** | Human-readable status, e.g. &#x60;Active&#x60;, &#x60;Paused&#x60;, &#x60;Pending Upgrade&#x60;. |  [optional] |
|**active** | **Integer** |  |  [optional] |



