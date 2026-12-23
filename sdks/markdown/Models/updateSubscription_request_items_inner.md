# updateSubscription_request_items_inner
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **type** | **String** | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. | [default to null] |
| **qty** | **BigDecimal** | Ignored. The quantity is always 1. | [optional] [default to null] |
| **revenue\_share** | [**List**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional] [default to null] |
| **package** | [**Package**](Package.md) |  | [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

