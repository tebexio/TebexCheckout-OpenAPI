# PriceDetailsRecurring

Legacy field. It is only populated for baskets that use the removed basket-level `type`, and is otherwise `null`. A basket can contain more than one subscription. Use `rows[].recurring_price` for each subscription row's renewal price.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**tax** | **float** |  | [optional] 
**period** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.price_details_recurring import PriceDetailsRecurring

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetailsRecurring from a JSON string
price_details_recurring_instance = PriceDetailsRecurring.from_json(json)
# print the JSON string representation of the object
print(PriceDetailsRecurring.to_json())

# convert the object into a dict
price_details_recurring_dict = price_details_recurring_instance.to_dict()
# create an instance of PriceDetailsRecurring from a dict
price_details_recurring_from_dict = PriceDetailsRecurring.from_dict(price_details_recurring_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


