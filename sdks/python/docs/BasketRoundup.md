# BasketRoundup

A charity round-up added to the basket. Currently always `null`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**round_up_charity** | [**BasketRoundupRoundUpCharity**](BasketRoundupRoundUpCharity.md) |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_roundup import BasketRoundup

# TODO update the JSON string below
json = "{}"
# create an instance of BasketRoundup from a JSON string
basket_roundup_instance = BasketRoundup.from_json(json)
# print the JSON string representation of the object
print(BasketRoundup.to_json())

# convert the object into a dict
basket_roundup_dict = basket_roundup_instance.to_dict()
# create an instance of BasketRoundup from a dict
basket_roundup_from_dict = BasketRoundup.from_dict(basket_roundup_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


