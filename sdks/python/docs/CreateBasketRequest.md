# CreateBasketRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**return_url** | **str** | The URL a customer can return to without completing checkout. On standalone projects it is used when &#x60;cancel_url&#x60; is not set. Must be a valid URL. | [optional] 
**complete_url** | **str** | URL the customer can return to after completing payment | [optional] 
**custom** | **object** | Any custom data to be passed through the request. This will be returned in a post-completion webhook. | [optional] 
**first_name** | **str** | The first name of the customer | [optional] 
**last_name** | **str** | The last name of the customer | [optional] 
**email** | **str** | The email address of the customer | [optional] 
**name** | **str** | The customer&#39;s full name, returned as &#x60;address.name&#x60;. When neither &#x60;first_name&#x60; nor &#x60;last_name&#x60; is sent, they are filled from it. | [optional] 
**username** | **str** | The customer&#39;s user ID on your platform (for example their game account ID). Required before checkout on projects that identify customers; optional on standalone projects. It is the delivery target for each package added without a &#x60;targetUsername&#x60;, and is used for per-user purchase limits and coupon restrictions. | [optional] 
**cancel_url** | **str** | The URL the customer is sent to when they leave checkout without paying. Must be a valid URL. Returned on the basket as &#x60;cancel_url&#x60;. | [optional] 
**expires_at** | **datetime** | An ISO8601 formatted date in the future. After this date the basket cannot be used to checkout. **Standalone projects only**; it is ignored on other projects. | [optional] 
**complete_auto_redirect** | **bool** | Automatically redirect to the complete_url provided | [optional] 
**country** | **str** | An ISO 3166-1 alpha-2 character code representing the customer&#39;s country. It is not validated. Defaults to &#x60;XX&#x60; (unknown) when not sent. | [optional] 
**state_id** | **int** | The Tebex ID of the customer&#39;s state or region. | [optional] 
**postal_code** | **str** | The customer&#39;s postal code. | [optional] 
**creator_code** | **str** | The creator code is used to share a percentage of the payment with another party. It must exist and be enabled on your project, or the request returns &#x60;400&#x60;. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes | [optional] 
**ip** | **str** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. | [optional] 

## Example

```python
from TebexCheckout.models.create_basket_request import CreateBasketRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateBasketRequest from a JSON string
create_basket_request_instance = CreateBasketRequest.from_json(json)
# print the JSON string representation of the object
print(CreateBasketRequest.to_json())

# convert the object into a dict
create_basket_request_dict = create_basket_request_instance.to_dict()
# create an instance of CreateBasketRequest from a dict
create_basket_request_from_dict = CreateBasketRequest.from_dict(create_basket_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


