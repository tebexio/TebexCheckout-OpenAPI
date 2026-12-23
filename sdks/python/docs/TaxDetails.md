# TaxDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the tax, for example &#x60;VAT&#x60;. | [optional] 
**tax_amount** | **float** |  | [optional] 
**taxable_amount** | **float** |  | [optional] 
**document_code** | **str** |  | [optional] 
**reporting_tax** | [**TaxDetailsReportingTax**](TaxDetailsReportingTax.md) |  | [optional] 
**tax_per_item** | [**List[TaxDetailsTaxPerItemInner]**](TaxDetailsTaxPerItemInner.md) |  | [optional] 
**tax_mode** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.tax_details import TaxDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TaxDetails from a JSON string
tax_details_instance = TaxDetails.from_json(json)
# print the JSON string representation of the object
print(TaxDetails.to_json())

# convert the object into a dict
tax_details_dict = tax_details_instance.to_dict()
# create an instance of TaxDetails from a dict
tax_details_from_dict = TaxDetails.from_dict(tax_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


