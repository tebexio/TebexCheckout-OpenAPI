# PlainErrorResponse

A plain JSON error. Depending on the endpoint it has a `message` or an `error` string; the `message` can be empty, for example on `404`. Validation errors (`422`) also list the invalid fields in `errors`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | [optional] 
**error** | **str** |  | [optional] 
**errors** | **Dict[str, List[str]]** | The invalid fields, each with a list of messages. | [optional] 

## Example

```python
from TebexCheckout.models.plain_error_response import PlainErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlainErrorResponse from a JSON string
plain_error_response_instance = PlainErrorResponse.from_json(json)
# print the JSON string representation of the object
print(PlainErrorResponse.to_json())

# convert the object into a dict
plain_error_response_dict = plain_error_response_instance.to_dict()
# create an instance of PlainErrorResponse from a dict
plain_error_response_from_dict = PlainErrorResponse.from_dict(plain_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


