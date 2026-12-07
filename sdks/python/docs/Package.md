# Package


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the item being purchased. This should be user-friendly as it is shown to the customer on checkout and receipts. | [optional] 
**price** | **float** | A float (decimal describing the price of the package in your account currency) | [optional] 
**type** | **str** | Either &#x60;single&#x60; for a one-time payment or &#x60;subscription&#x60; for a recurring payment. When omitted, the request-level &#x60;type&#x60; is used (default &#x60;single&#x60;). A basket can contain both types; add each package as a separate item. | [optional] 
**expiry_period** | **str** | The renewal period of this item. Required together with &#x60;expiry_length&#x60; when &#x60;type&#x60; is &#x60;subscription&#x60;; without a valid value the item is charged once and no recurring payment is created. | [optional] 
**expiry_length** | **int** | An integer representing the number of &#x60;expiry_periods&#x60; that make up the renewal period. Required when &#x60;type&#x60; is &#x60;subscription&#x60;; without it the item is charged once and no recurring payment is created. | [optional] 
**custom** | **object** | A map of data that is passed back to you via the webhook (for example, a tracking ID) | [optional] 

## Example

```python
from TebexCheckout.models.package import Package

# TODO update the JSON string below
json = "{}"
# create an instance of Package from a JSON string
package_instance = Package.from_json(json)
# print the JSON string representation of the object
print(Package.to_json())

# convert the object into a dict
package_dict = package_instance.to_dict()
# create an instance of Package from a dict
package_from_dict = Package.from_dict(package_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


