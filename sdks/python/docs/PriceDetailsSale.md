# PriceDetailsSale


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**package_id** | **int** |  | [optional] 
**discount_amount** | **float** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.price_details_sale import PriceDetailsSale

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetailsSale from a JSON string
price_details_sale_instance = PriceDetailsSale.from_json(json)
# print the JSON string representation of the object
print(PriceDetailsSale.to_json())

# convert the object into a dict
price_details_sale_dict = price_details_sale_instance.to_dict()
# create an instance of PriceDetailsSale from a dict
price_details_sale_from_dict = PriceDetailsSale.from_dict(price_details_sale_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


