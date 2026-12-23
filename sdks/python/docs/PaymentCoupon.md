# PaymentCoupon


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**code** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**discount_type** | **str** |  | [optional] 
**discount_percentage** | **float** |  | [optional] 
**discount_amount** | **float** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_coupon import PaymentCoupon

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentCoupon from a JSON string
payment_coupon_instance = PaymentCoupon.from_json(json)
# print the JSON string representation of the object
print(PaymentCoupon.to_json())

# convert the object into a dict
payment_coupon_dict = payment_coupon_instance.to_dict()
# create an instance of PaymentCoupon from a dict
payment_coupon_from_dict = PaymentCoupon.from_dict(payment_coupon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


