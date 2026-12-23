

# PlainErrorResponse

A plain JSON error. Depending on the endpoint it has a `message` or an `error` string; the `message` can be empty, for example on `404`. Validation errors (`422`) also list the invalid fields in `errors`.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**message** | **String** |  |  [optional] |
|**error** | **String** |  |  [optional] |
|**errors** | **Map&lt;String, List&lt;String&gt;&gt;** | The invalid fields, each with a list of messages. |  [optional] |



