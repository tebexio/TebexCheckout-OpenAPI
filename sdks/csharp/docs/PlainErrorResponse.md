# TebexCheckout.Model.PlainErrorResponse
A plain JSON error. Depending on the endpoint it has a `message` or an `error` string; the `message` can be empty, for example on `404`. Validation errors (`422`) also list the invalid fields in `errors`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Message** | **string** |  | [optional] 
**Error** | **string** |  | [optional] 
**Errors** | **Dictionary&lt;string, List&lt;string&gt;&gt;** | The invalid fields, each with a list of messages. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

