# CheckoutItem

An item added to a basket as part of the `/checkout` request. Each item holds exactly one `package`. To add several packages, for example a one-time package and a subscription package, add one item per package.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**package** | [**Package**](Package.md) |  | 
**qty** | **int** | The quantity of &#x60;package&#x60; to add to the basket. This must be provided alongside &#x60;package&#x60;, not inside it - a &#x60;qty&#x60; nested within the package object is silently ignored and the item is added with a quantity of 1. Quantities above 1 are only allowed on standalone projects. | [optional] [default to 1]
**type** | **str** | The type of payment for this item, either &#x60;single&#x60; for one-time payments or &#x60;subscription&#x60;. Only used when &#x60;package.type&#x60; is not set; &#x60;package.type&#x60; takes precedence. Defaults to &#x60;single&#x60;. | [optional] [default to 'single']
**target_username** | **str** | The user ID of the customer who receives this item. Defaults to the basket&#39;s &#x60;username&#x60;. A value different from the basket&#39;s &#x60;username&#x60; makes this item a gift, and it is returned on the row as &#x60;gift_username_id&#x60;. | [optional] 
**revenue_share** | [**List[RevenueShare]**](RevenueShare.md) | An array of payment destination objects describing how the purchase of this item should be split between multiple wallets. **Only available with pre-agreement from Tebex.** A basket with &#x60;revenue_share&#x60; cannot have a &#x60;sale&#x60;. | [optional] 

## Example

```python
from TebexCheckout.models.checkout_item import CheckoutItem

# TODO update the JSON string below
json = "{}"
# create an instance of CheckoutItem from a JSON string
checkout_item_instance = CheckoutItem.from_json(json)
# print the JSON string representation of the object
print(CheckoutItem.to_json())

# convert the object into a dict
checkout_item_dict = checkout_item_instance.to_dict()
# create an instance of CheckoutItem from a dict
checkout_item_from_dict = CheckoutItem.from_dict(checkout_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


