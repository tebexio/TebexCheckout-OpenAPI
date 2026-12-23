# PaymentSubjectStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**description** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_subject_status import PaymentSubjectStatus

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentSubjectStatus from a JSON string
payment_subject_status_instance = PaymentSubjectStatus.from_json(json)
# print the JSON string representation of the object
print(PaymentSubjectStatus.to_json())

# convert the object into a dict
payment_subject_status_dict = payment_subject_status_instance.to_dict()
# create an instance of PaymentSubjectStatus from a dict
payment_subject_status_from_dict = PaymentSubjectStatus.from_dict(payment_subject_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


