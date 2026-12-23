# TaxDetailsTaxPerItemInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**basket_item_id** | **int** |  | [optional] 
**tax** | **float** |  | [optional] 
**price** | **float** |  | [optional] 
**total** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.tax_details_tax_per_item_inner import TaxDetailsTaxPerItemInner

# TODO update the JSON string below
json = "{}"
# create an instance of TaxDetailsTaxPerItemInner from a JSON string
tax_details_tax_per_item_inner_instance = TaxDetailsTaxPerItemInner.from_json(json)
# print the JSON string representation of the object
print(TaxDetailsTaxPerItemInner.to_json())

# convert the object into a dict
tax_details_tax_per_item_inner_dict = tax_details_tax_per_item_inner_instance.to_dict()
# create an instance of TaxDetailsTaxPerItemInner from a dict
tax_details_tax_per_item_inner_from_dict = TaxDetailsTaxPerItemInner.from_dict(tax_details_tax_per_item_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


