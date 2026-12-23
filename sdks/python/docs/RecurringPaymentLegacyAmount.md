# RecurringPaymentLegacyAmount

The renewal price of a recurring payment created from a basket that used the removed basket-level `type`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**tax** | **float** |  | [optional] 
**period** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.recurring_payment_legacy_amount import RecurringPaymentLegacyAmount

# TODO update the JSON string below
json = "{}"
# create an instance of RecurringPaymentLegacyAmount from a JSON string
recurring_payment_legacy_amount_instance = RecurringPaymentLegacyAmount.from_json(json)
# print the JSON string representation of the object
print(RecurringPaymentLegacyAmount.to_json())

# convert the object into a dict
recurring_payment_legacy_amount_dict = recurring_payment_legacy_amount_instance.to_dict()
# create an instance of RecurringPaymentLegacyAmount from a dict
recurring_payment_legacy_amount_from_dict = RecurringPaymentLegacyAmount.from_dict(recurring_payment_legacy_amount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


