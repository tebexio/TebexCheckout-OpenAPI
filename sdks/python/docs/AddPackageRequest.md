# AddPackageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**package** | [**Package**](Package.md) |  | 
**qty** | **int** | The quantity of &#x60;package&#x60; in this basket. This is not the total quantity of overall items in the basket. Quantities above 1 are only allowed on standalone projects. | [optional] [default to 1]
**type** | **str** | The type of payment, either &#x60;single&#x60; for one-time payments or &#x60;subscription&#x60;. Only used when &#x60;package.type&#x60; is not set; &#x60;package.type&#x60; takes precedence. Defaults to &#x60;single&#x60;. | [optional] [default to 'single']
**target_username** | **str** | The user ID of the customer who receives this package. Defaults to the basket&#39;s &#x60;username&#x60;. A value different from the basket&#39;s &#x60;username&#x60; makes this package a gift, and it is returned on the row as &#x60;gift_username_id&#x60;. | [optional] 
**custom** | **object** | Custom data for this package. When sent, it replaces &#x60;package.custom&#x60;. | [optional] 
**revenue_share** | [**List[RevenueShare]**](RevenueShare.md) | An array of payment destination objects describing how the purchase should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] 

## Example

```python
from TebexCheckout.models.add_package_request import AddPackageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AddPackageRequest from a JSON string
add_package_request_instance = AddPackageRequest.from_json(json)
# print the JSON string representation of the object
print(AddPackageRequest.to_json())

# convert the object into a dict
add_package_request_dict = add_package_request_instance.to_dict()
# create an instance of AddPackageRequest from a dict
add_package_request_from_dict = AddPackageRequest.from_dict(add_package_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


