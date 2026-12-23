# updateBasket_request
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **first\_name** | **String** |  | [optional] [default to null] |
| **last\_name** | **String** |  | [optional] [default to null] |
| **name** | **String** | The customer&#39;s full name, returned as &#x60;address.name&#x60;. When neither &#x60;first_name&#x60; nor &#x60;last_name&#x60; is sent, they are filled from it. | [optional] [default to null] |
| **email** | **String** | The email address of the customer. Changing it logs out a customer who is logged in to checkout. | [optional] [default to null] |
| **country** | **String** | An ISO 3166-1 alpha-2 country code. It is not validated. | [optional] [default to null] |
| **state\_id** | **Integer** | The Tebex ID of the customer&#39;s state or region. | [optional] [default to null] |
| **postal\_code** | **String** |  | [optional] [default to null] |
| **creator\_code** | **String** | A creator code that exists and is enabled on your project. Any other code returns &#x60;400&#x60;. | [optional] [default to null] |
| **complete\_auto\_redirect** | **Boolean** | Automatically redirect to &#x60;complete_url&#x60; after payment. | [optional] [default to null] |
| **return\_url** | **String** | The URL a customer can return to without completing checkout. On standalone projects it is used when &#x60;cancel_url&#x60; is not set. Must be a valid URL. | [optional] [default to null] |
| **complete\_url** | **String** | The URL the customer can return to after completing payment. Must be a valid URL. | [optional] [default to null] |
| **cancel\_url** | **String** | The URL the customer is sent to when they leave checkout without paying. Must be a valid URL. Returned on the basket as &#x60;cancel_url&#x60;. | [optional] [default to null] |
| **username** | **String** | The customer&#39;s user ID on your platform (for example their game account ID). Required before checkout on projects that identify customers; optional on standalone projects. It is used as the delivery target for each package that has no &#x60;targetUsername&#x60;, and for per-user purchase limits and coupon restrictions. | [optional] [default to null] |
| **ip** | **String** | The IP address of the customer who will pay for this basket, not the IP of your server. See &#x60;ip&#x60; on &#x60;POST /baskets&#x60;. | [optional] [default to null] |
| **custom** | [**Object**](.md) | Custom data to store on the basket. It replaces any custom data already stored, and is returned in the post-completion webhook. | [optional] [default to null] |
| **expires\_at** | **Date** | An ISO8601 formatted date in the future. After this date the basket cannot be used to checkout. **Standalone projects only**; it is ignored on other projects. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

