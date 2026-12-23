# # UpdateSubscriptionRequestItemsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **string** | Must be &#x60;subscription&#x60;. Any other value returns &#x60;400&#x60;. |
**qty** | **float** | Ignored. The quantity is always 1. | [optional]
**revenue_share** | [**\TebexCheckout\Model\RevenueShare[]**](RevenueShare.md) | An array of payment destination objects describing how renewals should be split between multiple wallets. **Only available with pre-agreement from Tebex.** | [optional]
**package** | [**\TebexCheckout\Model\Package**](Package.md) |  |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
