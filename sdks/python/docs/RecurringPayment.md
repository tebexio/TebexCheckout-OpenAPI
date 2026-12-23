# RecurringPayment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**paused_at** | **str** | When the recurring payment was paused (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] 
**paused_until** | **str** | When a paused recurring payment will be reactivated (&#x60;YYYY-MM-DD HH:MM:SS&#x60;), or &#x60;null&#x60; for an indefinite pause. | [optional] 
**next_payment_date** | **str** | The date of the next renewal (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). The response to reactivating a recurring payment with &#x60;PUT /recurring-payments/{reference}/status&#x60; returns it in ISO 8601 format instead. | [optional] 
**reference** | **str** | The recurring payment reference without the &#x60;tbx-r-&#x60; prefix. Endpoints accept the reference with or without the prefix. | [optional] 
**account_id** | **int** |  | [optional] 
**interval** | **str** | The billing interval as an ISO 8601 duration. | [optional] 
**period** | **str** | The same as &#x60;interval&#x60;. | [optional] 
**cancelled_at** | **str** | When the recurring payment was cancelled (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). Only set once it is actually cancelled. | [optional] 
**cancellation_requested_at** | **str** | When cancellation was requested (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;), for example with &#x60;DELETE /recurring-payments/{reference}&#x60;. The recurring payment is cancelled at its next renewal. | [optional] 
**status** | [**RecurringPaymentStatus**](RecurringPaymentStatus.md) |  | [optional] 
**amount** | [**RecurringPaymentAmount**](RecurringPaymentAmount.md) |  | [optional] 
**cancel_reason** | **str** | A human-readable explanation of how the recurring payment was cancelled. | [optional] 
**links** | [**RecurringPaymentLinks**](RecurringPaymentLinks.md) |  | [optional] 

## Example

```python
from TebexCheckout.models.recurring_payment import RecurringPayment

# TODO update the JSON string below
json = "{}"
# create an instance of RecurringPayment from a JSON string
recurring_payment_instance = RecurringPayment.from_json(json)
# print the JSON string representation of the object
print(RecurringPayment.to_json())

# convert the object into a dict
recurring_payment_dict = recurring_payment_instance.to_dict()
# create an instance of RecurringPayment from a dict
recurring_payment_from_dict = RecurringPayment.from_dict(recurring_payment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


