# UpdateSubscriptionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**immediate** | **bool** | When &#x60;true&#x60; (default), the change is applied immediately and any pro-rata charge is made now. When &#x60;false&#x60;, a price increase is scheduled for the next renewal interval and the recurring payment&#39;s status becomes &#x60;Pending Upgrade&#x60; until then. Must be a JSON boolean. Ignored for billing frequency changes. | [optional] [default to True]
**items** | [**List[UpdateSubscriptionRequestItemsInner]**](UpdateSubscriptionRequestItemsInner.md) | An array containing the new item for the recurring payment. **Exactly 1 item must be provided.** | 

## Example

```python
from TebexCheckout.models.update_subscription_request import UpdateSubscriptionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateSubscriptionRequest from a JSON string
update_subscription_request_instance = UpdateSubscriptionRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateSubscriptionRequest.to_json())

# convert the object into a dict
update_subscription_request_dict = update_subscription_request_instance.to_dict()
# create an instance of UpdateSubscriptionRequest from a dict
update_subscription_request_from_dict = UpdateSubscriptionRequest.from_dict(update_subscription_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


