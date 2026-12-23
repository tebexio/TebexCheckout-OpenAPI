

# CheckoutRequestBasket

An object containing the customer's information, relevant links, and any custom tracking data.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**firstName** | **String** | The first name of the customer |  [optional] |
|**lastName** | **String** | The last name of the customer |  [optional] |
|**name** | **String** | The customer&#39;s full name, returned as &#x60;address.name&#x60;. When neither &#x60;first_name&#x60; nor &#x60;last_name&#x60; is sent, they are filled from it. |  [optional] |
|**email** | **String** | The email address of the customer |  [optional] |
|**username** | **String** | The customer&#39;s user ID on your platform (for example their game account ID). Required before checkout on projects that identify customers, even when every item has a &#x60;targetUsername&#x60;; optional on standalone projects. It is the delivery target for each item that has no &#x60;targetUsername&#x60;, and is used for per-user purchase limits and coupon restrictions. |  [optional] |
|**ip** | **String** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. |  [optional] |
|**country** | **String** | An ISO 3166-1 alpha-2 country code. It is not validated. Defaults to &#x60;XX&#x60; (unknown) when not sent. |  [optional] |
|**stateId** | **Integer** | The Tebex ID of the customer&#39;s state or region. |  [optional] |
|**postalCode** | **String** |  |  [optional] |
|**creatorCode** | **String** | A creator code that exists and is enabled on your project. Any other code returns &#x60;400&#x60;. |  [optional] |
|**completeAutoRedirect** | **Boolean** | Automatically redirect to &#x60;complete_url&#x60; after payment. |  [optional] |
|**returnUrl** | **String** | The URL a customer can return to without completing checkout. On standalone projects it is used when &#x60;cancel_url&#x60; is not set. Must be a valid URL. |  [optional] |
|**completeUrl** | **String** | The URL the customer can return to after completing payment. Must be a valid URL. |  [optional] |
|**cancelUrl** | **String** | The URL the customer is sent to when they leave checkout without paying. Must be a valid URL. |  [optional] |
|**expiresAt** | **OffsetDateTime** | An ISO8601 formatted date in the future. After this date the basket cannot be used to checkout. **Standalone projects only**; it is ignored on other projects. |  [optional] |
|**custom** | **Object** | Any custom data to be passed through the request. This will be returned in a post-completion webhook. |  [optional] |



