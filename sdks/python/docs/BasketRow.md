# BasketRow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**basket** | **int** | Numeric basket ID | [optional] 
**package** | **int** | The Tebex package ID associated with this item. &#x60;null&#x60; unless the item was added with &#x60;trial_days&#x60;. | [optional] 
**override** | **float** | An override price for this item. &#x60;0&#x60; when there is none. | [optional] 
**quantity** | **int** |  | [optional] 
**server** | **int** |  | [optional] 
**price** | **float** |  | [optional] 
**gift_username_id** | **str** | The &#x60;targetUsername&#x60; of a gifted item, or &#x60;null&#x60; when the item is for the basket&#39;s &#x60;username&#x60;. | [optional] 
**options** | **object** |  | [optional] 
**recurring** | **bool** |  | [optional] 
**is_recurring** | **bool** | The same as &#x60;recurring&#x60;. | [optional] 
**recurring_period** | **str** | The renewal period of a subscription row in words. | [optional] 
**recurring_next_payment_date** | **str** | Only set on baskets that update a subscription&#39;s payment method. Formatted as &#x60;DD/MM/YYYY&#x60;. | [optional] 
**meta** | [**BasketRowMeta**](BasketRowMeta.md) |  | [optional] 
**custom** | **object** | The custom data stored on this row. | [optional] 
**image_url** | **str** |  | [optional] 
**recurring_price** | **float** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] 

## Example

```python
from TebexCheckout.models.basket_row import BasketRow

# TODO update the JSON string below
json = "{}"
# create an instance of BasketRow from a JSON string
basket_row_instance = BasketRow.from_json(json)
# print the JSON string representation of the object
print(BasketRow.to_json())

# convert the object into a dict
basket_row_dict = basket_row_instance.to_dict()
# create an instance of BasketRow from a dict
basket_row_from_dict = BasketRow.from_dict(basket_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


