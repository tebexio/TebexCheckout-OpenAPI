# PriceDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**full_price** | **float** |  | [optional] 
**sub_total** | **float** |  | [optional] 
**discounts** | [**List[PriceDetailsDiscount]**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. | [optional] 
**total** | **float** |  | [optional] 
**surcharges** | **List[object]** | Currently always empty. | [optional] 
**tax** | [**PriceDetailsTax**](PriceDetailsTax.md) |  | [optional] 
**balance** | **float** |  | [optional] 
**sales** | [**List[PriceDetailsSale]**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. | [optional] 
**giftcards** | [**List[PriceDetailsGiftCard]**](PriceDetailsGiftCard.md) |  | [optional] 
**recurring** | [**PriceDetailsRecurring**](PriceDetailsRecurring.md) |  | [optional] 
**round_up** | **float** |  | [optional] 
**currency_code** | **str** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 
**currency_symbol** | **str** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 

## Example

```python
from TebexCheckout.models.price_details import PriceDetails

# TODO update the JSON string below
json = "{}"
# create an instance of PriceDetails from a JSON string
price_details_instance = PriceDetails.from_json(json)
# print the JSON string representation of the object
print(PriceDetails.to_json())

# convert the object into a dict
price_details_dict = price_details_instance.to_dict()
# create an instance of PriceDetails from a dict
price_details_from_dict = PriceDetails.from_dict(price_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


