

# CreateBasketRequest


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**returnUrl** | **String** | The URL a customer can return to without completing checkout |  [optional] |
|**completeUrl** | **String** | URL the customer can return to after completing payment |  [optional] |
|**custom** | **Object** | Any custom data to be passed through the request. This will be returned in a post-completion webhook. |  [optional] |
|**firstName** | **String** | The first name of the customer |  [optional] |
|**lastName** | **String** | The last name of the customer |  [optional] |
|**email** | **String** | The email address of the customer |  [optional] |
|**completeAutoRedirect** | **Boolean** | Automatically redirect to the complete_url provided |  [optional] |
|**country** | **String** | An ISO 3166-1 alpha-2 character code representing the customer&#39;s country. |  [optional] |
|**creatorCode** | **String** | The creator code is used to share a percentage of the payment with another party. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes |  [optional] |
|**ip** | **String** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. |  [optional] |



