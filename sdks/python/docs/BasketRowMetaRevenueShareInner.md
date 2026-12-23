# BasketRowMetaRevenueShareInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**wallet_id** | **int** |  | [optional] 
**amount** | **int** | The amount in minor units (for example cents). | [optional] 
**gateway_fee_percent** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_row_meta_revenue_share_inner import BasketRowMetaRevenueShareInner

# TODO update the JSON string below
json = "{}"
# create an instance of BasketRowMetaRevenueShareInner from a JSON string
basket_row_meta_revenue_share_inner_instance = BasketRowMetaRevenueShareInner.from_json(json)
# print the JSON string representation of the object
print(BasketRowMetaRevenueShareInner.to_json())

# convert the object into a dict
basket_row_meta_revenue_share_inner_dict = basket_row_meta_revenue_share_inner_instance.to_dict()
# create an instance of BasketRowMetaRevenueShareInner from a dict
basket_row_meta_revenue_share_inner_from_dict = BasketRowMetaRevenueShareInner.from_dict(basket_row_meta_revenue_share_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


