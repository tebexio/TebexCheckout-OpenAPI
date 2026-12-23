# Package


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the item being purchased. This should be user-friendly as it is shown to the customer on checkout and receipts. | 
**price** | **float** | A float (decimal describing the price of the package in your account currency). Send it as a JSON number, not a string. | 
**type** | **str** | Either &#x60;single&#x60; for a one-time payment or &#x60;subscription&#x60; for a recurring payment. When omitted, the item-level &#x60;type&#x60; is used (default &#x60;single&#x60;). A basket can contain both types; add each package as a separate item. | [optional] 
**expiry_period** | **str** | The renewal period of this item. Required together with &#x60;expiry_length&#x60; when &#x60;type&#x60; is &#x60;subscription&#x60;; if they are left out, the item is charged once and no recurring payment is created. On &#x60;PUT /recurring-payments/{reference}&#x60; any other value returns &#x60;400&#x60;. | [optional] 
**expiry_length** | **int** | An integer representing the number of &#x60;expiry_periods&#x60; that make up the renewal period. Required when &#x60;type&#x60; is &#x60;subscription&#x60;; if it is left out, the item is charged once and no recurring payment is created. | [optional] 
**custom** | **object** | A map of data that is passed back to you via the webhook (for example, a tracking ID) | [optional] 
**id** | **int** | The ID of a package in your Tebex project. - On &#x60;POST /checkout&#x60; and &#x60;POST /baskets/{ident}/packages&#x60; it is only used together with &#x60;trial_days&#x60;, and ignored otherwise. A basket can hold each &#x60;id&#x60; once; adding it again returns &#x60;400&#x60; \&quot;Duplicate package\&quot;. - On &#x60;PUT /recurring-payments/{reference}&#x60; it becomes the subscription&#39;s package. Sending the subscription&#39;s current package &#x60;id&#x60; returns &#x60;400&#x60;, so leave it out unless you are moving the subscription to another Tebex package. | [optional] 
**trial_days** | **int** | Starts the subscription with the free trial configured on the Tebex package &#x60;id&#x60;. Only used on &#x60;POST /checkout&#x60; and &#x60;POST /baskets/{ident}/packages&#x60;.  Requires &#x60;id&#x60; (a package in your project) and a &#x60;username&#x60; on the basket; without them the request returns &#x60;400&#x60; with the detail \&quot;The trial request is invalid.\&quot; When that package has a trial configured, &#x60;trial_days&#x60; must also equal its trial length in days. | [optional] 
**regional_currency_code** | **str** | Only used by &#x60;PUT /recurring-payments/{reference}&#x60;. The currency &#x60;price&#x60; is given in. When it differs from the currency the subscription is billed in, the price is converted to that currency; an unknown currency then returns &#x60;400&#x60;. | [optional] 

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


