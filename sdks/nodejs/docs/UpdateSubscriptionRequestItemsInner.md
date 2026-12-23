# TebexCheckoutApi.UpdateSubscriptionRequestItemsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **String** | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. | 
**qty** | **Number** | Ignored. The quantity is always 1. | [optional] 
**revenueShare** | [**[RevenueShare]**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] 
**_package** | [**Package**](Package.md) |  | 



## Enum: TypeEnum


* `subscription` (value: `"subscription"`)




