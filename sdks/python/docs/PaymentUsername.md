# PaymentUsername

A customer's user ID and, where Tebex can look it up, their display name.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The user ID (the &#x60;username&#x60; or &#x60;targetUsername&#x60; that was sent). | [optional] 
**username** | **str** | The display name for the user ID, or the ID itself when no name is found. | [optional] 

## Example

```python
from TebexCheckout.models.payment_username import PaymentUsername

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentUsername from a JSON string
payment_username_instance = PaymentUsername.from_json(json)
# print the JSON string representation of the object
print(PaymentUsername.to_json())

# convert the object into a dict
payment_username_dict = payment_username_instance.to_dict()
# create an instance of PaymentUsername from a dict
payment_username_from_dict = PaymentUsername.from_dict(payment_username_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


