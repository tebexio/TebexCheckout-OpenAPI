# PriceDetailsDiscount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**code** | **str** |  | [optional] 
**discount_amount** | **float** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.price_details_discount import PriceDetailsDiscount

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetailsDiscount from a JSON string
price_details_discount_instance = PriceDetailsDiscount.from_json(json)
# print the JSON string representation of the object
print(PriceDetailsDiscount.to_json())

# convert the object into a dict
price_details_discount_dict = price_details_discount_instance.to_dict()
# create an instance of PriceDetailsDiscount from a dict
price_details_discount_from_dict = PriceDetailsDiscount.from_dict(price_details_discount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


