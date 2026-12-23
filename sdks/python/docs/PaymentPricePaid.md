# PaymentPricePaid


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 
**base_currency** | **str** |  | [optional] 
**base_currency_amount** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_price_paid import PaymentPricePaid

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentPricePaid from a JSON string
payment_price_paid_instance = PaymentPricePaid.from_json(json)
# print the JSON string representation of the object
print(PaymentPricePaid.to_json())

# convert the object into a dict
payment_price_paid_dict = payment_price_paid_instance.to_dict()
# create an instance of PaymentPricePaid from a dict
payment_price_paid_from_dict = PaymentPricePaid.from_dict(payment_price_paid_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


