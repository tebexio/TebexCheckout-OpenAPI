# UpdateBasketRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **str** |  | [optional] 
**last_name** | **str** |  | [optional] 
**name** | **str** | The customer&#39;s full name, returned as &#x60;address.name&#x60;. When neither &#x60;first_name&#x60; nor &#x60;last_name&#x60; is sent, they are filled from it. | [optional] 
**email** | **str** | The email address of the customer. Changing it logs out a customer who is logged in to checkout. | [optional] 
**country** | **str** | An ISO 3166-1 alpha-2 country code. It is not validated. | [optional] 
**state_id** | **int** | The Tebex ID of the customer&#39;s state or region. | [optional] 
**postal_code** | **str** |  | [optional] 
**creator_code** | **str** | A creator code that exists and is enabled on your project. Any other code returns &#x60;400&#x60;. | [optional] 
**complete_auto_redirect** | **bool** | Automatically redirect to &#x60;complete_url&#x60; after payment. | [optional] 
**return_url** | **str** | The URL a customer can return to without completing checkout. On standalone projects it is used when &#x60;cancel_url&#x60; is not set. Must be a valid URL. | [optional] 
**complete_url** | **str** | The URL the customer can return to after completing payment. Must be a valid URL. | [optional] 
**cancel_url** | **str** | The URL the customer is sent to when they leave checkout without paying. Must be a valid URL. Returned on the basket as &#x60;cancel_url&#x60;. | [optional] 
**username** | **str** | The customer&#39;s user ID on your platform (for example their game account ID). Required before checkout on projects that identify customers; optional on standalone projects. It is used as the delivery target for each package that has no &#x60;targetUsername&#x60;, and for per-user purchase limits and coupon restrictions. | [optional] 
**ip** | **str** | The IP address of the customer who will pay for this basket, not the IP of your server. See &#x60;ip&#x60; on &#x60;POST /baskets&#x60;. | [optional] 
**custom** | **object** | Custom data to store on the basket. It replaces any custom data already stored, and is returned in the post-completion webhook. | [optional] 
**expires_at** | **datetime** | An ISO8601 formatted date in the future. After this date the basket cannot be used to checkout. **Standalone projects only**; it is ignored on other projects. | [optional] 

## Example

```python
from TebexCheckout.models.update_basket_request import UpdateBasketRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateBasketRequest from a JSON string
update_basket_request_instance = UpdateBasketRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateBasketRequest.to_json())

# convert the object into a dict
update_basket_request_dict = update_basket_request_instance.to_dict()
# create an instance of UpdateBasketRequest from a dict
update_basket_request_from_dict = UpdateBasketRequest.from_dict(update_basket_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


