

# AddPackageRequest


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**_package** | [**ModelPackage**](ModelPackage.md) |  |  |
|**qty** | **Integer** | The quantity of &#x60;package&#x60; in this basket. This is not the total quantity of overall items in the basket. Quantities above 1 are only allowed on standalone projects. |  [optional] |
|**type** | [**TypeEnum**](#TypeEnum) | The type of payment, either &#x60;single&#x60; for one-time payments or &#x60;subscription&#x60;. Only used when &#x60;package.type&#x60; is not set; &#x60;package.type&#x60; takes precedence. Defaults to &#x60;single&#x60;. |  [optional] |
|**targetUsername** | **String** | The user ID of the customer who receives this package. Defaults to the basket&#39;s &#x60;username&#x60;. A value different from the basket&#39;s &#x60;username&#x60; makes this package a gift, and it is returned on the row as &#x60;gift_username_id&#x60;. |  [optional] |
|**custom** | **Object** | Custom data for this package. When sent, it replaces &#x60;package.custom&#x60;. |  [optional] |
|**revenueShare** | [**List&lt;RevenueShare&gt;**](RevenueShare.md) | An array of payment destination objects describing how the purchase should be split between multiple wallets. **Only available with pre-agreement from Tebex.** |  [optional] |



## Enum: TypeEnum

| Name | Value |
|---- | -----|
| SINGLE | &quot;single&quot; |
| SUBSCRIPTION | &quot;subscription&quot; |



