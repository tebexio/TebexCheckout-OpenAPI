# TebexCheckout.Model.UpdateSubscriptionRequestItemsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Type** | **string** | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. | 
**Qty** | **decimal** | Ignored. The quantity is always 1. | [optional] 
**RevenueShare** | [**List&lt;RevenueShare&gt;**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] 
**Package** | [**Package**](Package.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

