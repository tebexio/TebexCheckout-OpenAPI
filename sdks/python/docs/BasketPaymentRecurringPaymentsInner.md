# BasketPaymentRecurringPaymentsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**amount** | **float** |  | [optional] 
**next_payment_date** | **str** | UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;. | [optional] 
**reference** | **str** |  | [optional] 
**item_name** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_payment_recurring_payments_inner import BasketPaymentRecurringPaymentsInner

# TODO update the JSON string below
json = "{}"
# create an instance of BasketPaymentRecurringPaymentsInner from a JSON string
basket_payment_recurring_payments_inner_instance = BasketPaymentRecurringPaymentsInner.from_json(json)
# print the JSON string representation of the object
print(BasketPaymentRecurringPaymentsInner.to_json())

# convert the object into a dict
basket_payment_recurring_payments_inner_dict = basket_payment_recurring_payments_inner_instance.to_dict()
# create an instance of BasketPaymentRecurringPaymentsInner from a dict
basket_payment_recurring_payments_inner_from_dict = BasketPaymentRecurringPaymentsInner.from_dict(basket_payment_recurring_payments_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


