# BasketLinks

Exactly one of `payment` or `checkout` is returned.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payment** | **str** | The &#x60;links.payment&#x60; property is only returned when the basket has a payment with a final status such as &#x60;Complete&#x60;, &#x60;Refund&#x60; or &#x60;Chargeback&#x60; (not &#x60;Pending&#x60;, payment processing or &#x60;Refund Pending&#x60;). It is the API URL of that payment. | [optional] 
**checkout** | **str** | The &#x60;links.checkout&#x60; property is returned when there is no such payment, and is the URL to send the customer to make payment. It is also returned while a refund is pending. | [optional] 

## Example

```python
from TebexCheckout.models.basket_links import BasketLinks

# TODO update the JSON string below
json = "{}"
# create an instance of BasketLinks from a JSON string
basket_links_instance = BasketLinks.from_json(json)
# print the JSON string representation of the object
print(BasketLinks.to_json())

# convert the object into a dict
basket_links_dict = basket_links_instance.to_dict()
# create an instance of BasketLinks from a dict
basket_links_from_dict = BasketLinks.from_dict(basket_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


