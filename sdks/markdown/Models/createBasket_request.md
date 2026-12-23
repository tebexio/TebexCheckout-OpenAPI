# createBasket_request
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **return\_url** | **String** | The URL a customer can return to without completing checkout. On standalone projects it is used when &#x60;cancel_url&#x60; is not set. Must be a valid URL. | [optional] [default to null] |
| **complete\_url** | **String** | URL the customer can return to after completing payment | [optional] [default to null] |
| **custom** | [**Object**](.md) | Any custom data to be passed through the request. This will be returned in a post-completion webhook. | [optional] [default to null] |
| **first\_name** | **String** | The first name of the customer | [optional] [default to null] |
| **last\_name** | **String** | The last name of the customer | [optional] [default to null] |
| **email** | **String** | The email address of the customer | [optional] [default to null] |
| **name** | **String** | The customer&#39;s full name, returned as &#x60;address.name&#x60;. When neither &#x60;first_name&#x60; nor &#x60;last_name&#x60; is sent, they are filled from it. | [optional] [default to null] |
| **username** | **String** | The customer&#39;s user ID on your platform (for example their game account ID). Required before checkout on projects that identify customers; optional on standalone projects. It is the delivery target for each package added without a &#x60;targetUsername&#x60;, and is used for per-user purchase limits and coupon restrictions. | [optional] [default to null] |
| **cancel\_url** | **String** | The URL the customer is sent to when they leave checkout without paying. Must be a valid URL. Returned on the basket as &#x60;cancel_url&#x60;. | [optional] [default to null] |
| **expires\_at** | **Date** | An ISO8601 formatted date in the future. After this date the basket cannot be used to checkout. **Standalone projects only**; it is ignored on other projects. | [optional] [default to null] |
| **complete\_auto\_redirect** | **Boolean** | Automatically redirect to the complete_url provided | [optional] [default to null] |
| **country** | **String** | An ISO 3166-1 alpha-2 character code representing the customer&#39;s country. It is not validated. Defaults to &#x60;XX&#x60; (unknown) when not sent. | [optional] [default to null] |
| **state\_id** | **Integer** | The Tebex ID of the customer&#39;s state or region. | [optional] [default to null] |
| **postal\_code** | **String** | The customer&#39;s postal code. | [optional] [default to null] |
| **creator\_code** | **String** | The creator code is used to share a percentage of the payment with another party. It must exist and be enabled on your project, or the request returns &#x60;400&#x60;. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes | [optional] [default to null] |
| **ip** | **String** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

