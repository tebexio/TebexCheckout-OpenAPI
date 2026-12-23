# UpdateSubscriptionRequestItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. | 
**qty** | **float** | Ignored. The quantity is always 1. | [optional] 
**revenue_share** | [**List[RevenueShare]**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] 
**package** | [**Package**](Package.md) |  | 

## Example

```python
from TebexCheckout.models.update_subscription_request_items_inner import UpdateSubscriptionRequestItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateSubscriptionRequestItemsInner from a JSON string
update_subscription_request_items_inner_instance = UpdateSubscriptionRequestItemsInner.from_json(json)
# print the JSON string representation of the object
print(UpdateSubscriptionRequestItemsInner.to_json())

# convert the object into a dict
update_subscription_request_items_inner_dict = update_subscription_request_items_inner_instance.to_dict()
# create an instance of UpdateSubscriptionRequestItemsInner from a dict
update_subscription_request_items_inner_from_dict = UpdateSubscriptionRequestItemsInner.from_dict(update_subscription_request_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


