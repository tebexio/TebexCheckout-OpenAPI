# BasketGiftCard

A gift card applied to the basket.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**basket** | **int** | Numeric basket ID | [optional] 
**giftcard_id** | **int** |  | [optional] 
**giftcard** | **int** | The gift card number. | [optional] 
**deduction** | **float** | The amount deducted from the basket by this gift card. | [optional] 
**last_consideration** | **object** |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_gift_card import BasketGiftCard

# TODO update the JSON string below
json = "{}"
# create an instance of BasketGiftCard from a JSON string
basket_gift_card_instance = BasketGiftCard.from_json(json)
# print the JSON string representation of the object
print(BasketGiftCard.to_json())

# convert the object into a dict
basket_gift_card_dict = basket_gift_card_instance.to_dict()
# create an instance of BasketGiftCard from a dict
basket_gift_card_from_dict = BasketGiftCard.from_dict(basket_gift_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


