# PaymentProductsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. | [optional] 
**type** | **str** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. | [optional] 
**name** | **str** |  | [optional] 
**quantity** | **int** |  | [optional] 
**base_price** | [**PaymentProductsInnerBasePrice**](PaymentProductsInnerBasePrice.md) |  | [optional] 
**paid_price** | [**PaymentProductsInnerPaidPrice**](PaymentProductsInnerPaidPrice.md) |  | [optional] 
**variables** | [**List[PaymentProductsInnerVariablesInner]**](PaymentProductsInnerVariablesInner.md) |  | [optional] 
**expires_at** | **datetime** |  | [optional] 
**custom** | **object** | Any custom data associated with the product | [optional] 
**username** | [**PaymentUsername**](PaymentUsername.md) |  | [optional] 
**servers** | [**List[PaymentProductsInnerServersInner]**](PaymentProductsInnerServersInner.md) |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_products_inner import PaymentProductsInner

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentProductsInner from a JSON string
payment_products_inner_instance = PaymentProductsInner.from_json(json)
# print the JSON string representation of the object
print(PaymentProductsInner.to_json())

# convert the object into a dict
payment_products_inner_dict = payment_products_inner_instance.to_dict()
# create an instance of PaymentProductsInner from a dict
payment_products_inner_from_dict = PaymentProductsInner.from_dict(payment_products_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


