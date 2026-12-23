# BasketCouponMeta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**savings** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.basket_coupon_meta import BasketCouponMeta

# TODO update the JSON string below
json = "{}"
# create an instance of BasketCouponMeta from a JSON string
basket_coupon_meta_instance = BasketCouponMeta.from_json(json)
# print the JSON string representation of the object
print(BasketCouponMeta.to_json())

# convert the object into a dict
basket_coupon_meta_dict = basket_coupon_meta_instance.to_dict()
# create an instance of BasketCouponMeta from a dict
basket_coupon_meta_from_dict = BasketCouponMeta.from_dict(basket_coupon_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


