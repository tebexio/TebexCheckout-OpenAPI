# PaymentProductsInnerServersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_products_inner_servers_inner import PaymentProductsInnerServersInner

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentProductsInnerServersInner from a JSON string
payment_products_inner_servers_inner_instance = PaymentProductsInnerServersInner.from_json(json)
# print the JSON string representation of the object
print(PaymentProductsInnerServersInner.to_json())

# convert the object into a dict
payment_products_inner_servers_inner_dict = payment_products_inner_servers_inner_instance.to_dict()
# create an instance of PaymentProductsInnerServersInner from a dict
payment_products_inner_servers_inner_from_dict = PaymentProductsInnerServersInner.from_dict(payment_products_inner_servers_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


