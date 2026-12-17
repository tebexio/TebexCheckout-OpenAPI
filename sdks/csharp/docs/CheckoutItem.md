# TebexCheckout.Model.CheckoutItem
An item added to a basket as part of the `/checkout` request. Each item holds exactly one `package`. To add several packages, for example a one-time package and a subscription package, add one item per package.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Package** | [**Package**](Package.md) |  | [optional] 
**Qty** | **int** | The quantity of &#x60;package&#x60; to add to the basket. This must be provided alongside &#x60;package&#x60;, not inside it - a &#x60;qty&#x60; nested within the package object is silently ignored and the item is added with a quantity of 1. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

