# PriceDetailsGiftCard


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**card_number** | **str** |  | [optional] 
**deduction** | **float** |  | [optional] 
**consideration** | **float** |  | [optional] 
**var_global** | **bool** |  | [optional] 

## Example

```python
from TebexCheckout.models.price_details_gift_card import PriceDetailsGiftCard

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetailsGiftCard from a JSON string
price_details_gift_card_instance = PriceDetailsGiftCard.from_json(json)
# print the JSON string representation of the object
print(PriceDetailsGiftCard.to_json())

# convert the object into a dict
price_details_gift_card_dict = price_details_gift_card_instance.to_dict()
# create an instance of PriceDetailsGiftCard from a dict
price_details_gift_card_from_dict = PriceDetailsGiftCard.from_dict(price_details_gift_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


