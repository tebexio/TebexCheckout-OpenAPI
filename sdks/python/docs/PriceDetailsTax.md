# PriceDetailsTax

The tax calculated for the basket. It is the number `0` until tax has been calculated, for example before the customer's location is known.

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
from TebexCheckout.models.price_details_tax import PriceDetailsTax

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetailsTax from a JSON string
price_details_tax_instance = PriceDetailsTax.from_json(json)
# print the JSON string representation of the object
print(PriceDetailsTax.to_json())

# convert the object into a dict
price_details_tax_dict = price_details_tax_instance.to_dict()
# create an instance of PriceDetailsTax from a dict
price_details_tax_from_dict = PriceDetailsTax.from_dict(price_details_tax_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


