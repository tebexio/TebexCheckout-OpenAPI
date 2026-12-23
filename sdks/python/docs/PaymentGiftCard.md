# PaymentGiftCard


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**card_number** | **str** |  | [optional] 
**amount** | [**PaymentGiftCardAmount**](PaymentGiftCardAmount.md) |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_gift_card import PaymentGiftCard

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentGiftCard from a JSON string
payment_gift_card_instance = PaymentGiftCard.from_json(json)
# print the JSON string representation of the object
print(PaymentGiftCard.to_json())

# convert the object into a dict
payment_gift_card_dict = payment_gift_card_instance.to_dict()
# create an instance of PaymentGiftCard from a dict
payment_gift_card_from_dict = PaymentGiftCard.from_dict(payment_gift_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


