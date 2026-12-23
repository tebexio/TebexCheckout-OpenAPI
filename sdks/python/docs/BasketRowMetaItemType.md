# BasketRowMetaItemType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**tax_identifier** | **str** |  | [optional] 
**tax_code** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_row_meta_item_type import BasketRowMetaItemType

# TODO update the JSON string below
json = "{}"
# create an instance of BasketRowMetaItemType from a JSON string
basket_row_meta_item_type_instance = BasketRowMetaItemType.from_json(json)
# print the JSON string representation of the object
print(BasketRowMetaItemType.to_json())

# convert the object into a dict
basket_row_meta_item_type_dict = basket_row_meta_item_type_instance.to_dict()
# create an instance of BasketRowMetaItemType from a dict
basket_row_meta_item_type_from_dict = BasketRowMetaItemType.from_dict(basket_row_meta_item_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


