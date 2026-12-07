# CheckoutRequestBasket

An object containing the customer's information, relevant links, and any custom tracking data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**first_name** | **str** |  | [optional] 
**last_name** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**ip** | **str** | The IP address of the customer who will pay for this basket. This is the buyer&#39;s own IP address, not the IP of your server.  **Required when you call this endpoint from a backend server.** Optional otherwise: if it is left out or is not a valid IP address, Tebex fills it in from the address it sees when the customer opens checkout. Tebex uses it for fraud and risk screening and passes it to payment providers. It is also stored on the payment and on any recurring payments created from the basket. A valid IP you send is never replaced. If you send your server&#39;s IP, every customer appears to come from that one address, and legitimate payments may be challenged or blocked. | [optional] 
**return_url** | **str** |  | [optional] 
**complete_url** | **str** |  | [optional] 
**custom** | **object** |  | [optional] 

## Example

```python
from TebexCheckout.models.checkout_request_basket import CheckoutRequestBasket

# TODO update the JSON string below
json = "{}"
# create an instance of CheckoutRequestBasket from a JSON string
checkout_request_basket_instance = CheckoutRequestBasket.from_json(json)
# print the JSON string representation of the object
print(CheckoutRequestBasket.to_json())

# convert the object into a dict
checkout_request_basket_dict = checkout_request_basket_instance.to_dict()
# create an instance of CheckoutRequestBasket from a dict
checkout_request_basket_from_dict = CheckoutRequestBasket.from_dict(checkout_request_basket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


