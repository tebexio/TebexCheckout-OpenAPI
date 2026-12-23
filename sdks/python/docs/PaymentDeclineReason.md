# PaymentDeclineReason


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**message** | **str** | A human-readable explanation of the decline. | [optional] 

## Example

```python
from TebexCheckout.models.payment_decline_reason import PaymentDeclineReason

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentDeclineReason from a JSON string
payment_decline_reason_instance = PaymentDeclineReason.from_json(json)
# print the JSON string representation of the object
print(PaymentDeclineReason.to_json())

# convert the object into a dict
payment_decline_reason_dict = payment_decline_reason_instance.to_dict()
# create an instance of PaymentDeclineReason from a dict
payment_decline_reason_from_dict = PaymentDeclineReason.from_dict(payment_decline_reason_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


