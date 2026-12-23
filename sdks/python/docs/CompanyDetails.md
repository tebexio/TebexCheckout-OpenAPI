# CompanyDetails

The company details the customer entered at checkout (Checkout for Business). Only present when the customer entered them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**street** | **str** |  | [optional] 
**town** | **str** |  | [optional] 
**county** | **str** |  | [optional] 
**postcode** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**tax_number** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.company_details import CompanyDetails

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyDetails from a JSON string
company_details_instance = CompanyDetails.from_json(json)
# print the JSON string representation of the object
print(CompanyDetails.to_json())

# convert the object into a dict
company_details_dict = company_details_instance.to_dict()
# create an instance of CompanyDetails from a dict
company_details_from_dict = CompanyDetails.from_dict(company_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


