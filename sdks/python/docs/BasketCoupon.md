# BasketCoupon

A coupon applied to the basket.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**basket** | **int** | Numeric basket ID | [optional] 
**coupon** | **int** | The coupon ID. | [optional] 
**meta** | [**BasketCouponMeta**](BasketCouponMeta.md) |  | [optional] 
**related_coupon** | **Dict[str, object]** | The coupon&#39;s settings, such as its &#x60;code&#x60;. | [optional] 

## Example

```python
from TebexCheckout.models.basket_coupon import BasketCoupon

# TODO update the JSON string below
json = "{}"
# create an instance of BasketCoupon from a JSON string
basket_coupon_instance = BasketCoupon.from_json(json)
# print the JSON string representation of the object
print(BasketCoupon.to_json())

# convert the object into a dict
basket_coupon_dict = basket_coupon_instance.to_dict()
# create an instance of BasketCoupon from a dict
basket_coupon_from_dict = BasketCoupon.from_dict(basket_coupon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


