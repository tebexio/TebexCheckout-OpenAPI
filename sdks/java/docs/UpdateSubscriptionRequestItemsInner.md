

# UpdateSubscriptionRequestItemsInner


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**type** | [**TypeEnum**](#TypeEnum) | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. |  |
|**qty** | **BigDecimal** | Ignored. The quantity is always 1. |  [optional] |
|**revenueShare** | [**List&lt;RevenueShare&gt;**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** |  [optional] |
|**_package** | [**ModelPackage**](ModelPackage.md) |  |  |



## Enum: TypeEnum

| Name | Value |
|---- | -----|
| SUBSCRIPTION | &quot;subscription&quot; |



