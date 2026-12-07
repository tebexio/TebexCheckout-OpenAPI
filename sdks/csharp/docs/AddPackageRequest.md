# TebexCheckout.Model.AddPackageRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Package** | [**Package**](Package.md) |  | [optional] 
**Qty** | **int** | The quantity of &#x60;package&#x60; in this basket. This is not the total quantity of overall items in the basket. | [optional] 
**Type** | **string** | The type of payment, either &#x60;single&#x60; for one-time payments or &#x60;subscription&#x60;. Only used when &#x60;package.type&#x60; is not set; &#x60;package.type&#x60; takes precedence. Defaults to &#x60;single&#x60;. | [optional] [default to TypeEnum.Single]
**RevenueShare** | [**List&lt;RevenueShare&gt;**](RevenueShare.md) | An array of payment destination objects describing how the purchase should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

