# TaxDetailsReportingTax


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**base_currency** | **str** |  | [optional] 
**reporting_currency** | **str** |  | [optional] 
**exchange_rate** | **float** |  | [optional] 
**exchange_rate_source** | **str** |  | [optional] 
**tax_amount** | **float** |  | [optional] 
**taxable_amount** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.tax_details_reporting_tax import TaxDetailsReportingTax

# TODO update the JSON string below
json = "{}"
# create an instance of TaxDetailsReportingTax from a JSON string
tax_details_reporting_tax_instance = TaxDetailsReportingTax.from_json(json)
# print the JSON string representation of the object
print(TaxDetailsReportingTax.to_json())

# convert the object into a dict
tax_details_reporting_tax_dict = tax_details_reporting_tax_instance.to_dict()
# create an instance of TaxDetailsReportingTax from a dict
tax_details_reporting_tax_from_dict = TaxDetailsReportingTax.from_dict(tax_details_reporting_tax_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


