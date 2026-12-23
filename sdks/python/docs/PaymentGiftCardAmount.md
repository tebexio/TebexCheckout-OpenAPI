# PaymentGiftCardAmount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 
**base_currency** | **str** |  | [optional] 
**base_currency_amount** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_gift_card_amount import PaymentGiftCardAmount

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentGiftCardAmount from a JSON string
payment_gift_card_amount_instance = PaymentGiftCardAmount.from_json(json)
# print the JSON string representation of the object
print(PaymentGiftCardAmount.to_json())

# convert the object into a dict
payment_gift_card_amount_dict = payment_gift_card_amount_instance.to_dict()
# create an instance of PaymentGiftCardAmount from a dict
payment_gift_card_amount_from_dict = PaymentGiftCardAmount.from_dict(payment_gift_card_amount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


