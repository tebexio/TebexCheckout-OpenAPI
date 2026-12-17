# checkout_request_basket
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **first\_name** | **String** |  | [optional] [default to null] |
| **last\_name** | **String** |  | [optional] [default to null] |
| **email** | **String** |  | [optional] [default to null] |
| **ip** | **String** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. | [optional] [default to null] |
| **return\_url** | **String** |  | [optional] [default to null] |
| **complete\_url** | **String** |  | [optional] [default to null] |
| **custom** | [**Object**](.md) |  | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

