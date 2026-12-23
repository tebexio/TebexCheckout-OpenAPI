# addPackage_request
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **package** | [**Package**](Package.md) |  | [default to null] |
| **qty** | **Integer** | The quantity of &#x60;package&#x60; in this basket. This is not the total quantity of overall items in the basket. Quantities above 1 are only allowed on standalone projects. | [optional] [default to 1] |
| **type** | **String** | The type of payment, either &#x60;single&#x60; for one-time payments or &#x60;subscription&#x60;. Only used when &#x60;package.type&#x60; is not set; &#x60;package.type&#x60; takes precedence. Defaults to &#x60;single&#x60;. | [optional] [default to single] |
| **targetUsername** | **String** | The user ID of the customer who receives this package. Defaults to the basket&#39;s &#x60;username&#x60;. A value different from the basket&#39;s &#x60;username&#x60; makes this package a gift, and it is returned on the row as &#x60;gift_username_id&#x60;. | [optional] [default to null] |
| **custom** | [**Object**](.md) | Custom data for this package. When sent, it replaces &#x60;package.custom&#x60;. | [optional] [default to null] |
| **revenue\_share** | [**List**](RevenueShare.md) | An array of payment destination objects describing how the purchase should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

