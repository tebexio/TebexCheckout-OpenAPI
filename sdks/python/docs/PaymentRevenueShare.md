# PaymentRevenueShare


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**amount** | **float** | The amount credited to the wallet. | [optional] 
**gateway_fee** | **float** | The gateway fee taken from this share, as an amount. | [optional] 
**currency** | **str** |  | [optional] 
**wallet_reference** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_revenue_share import PaymentRevenueShare

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentRevenueShare from a JSON string
payment_revenue_share_instance = PaymentRevenueShare.from_json(json)
# print the JSON string representation of the object
print(PaymentRevenueShare.to_json())

# convert the object into a dict
payment_revenue_share_dict = payment_revenue_share_instance.to_dict()
# create an instance of PaymentRevenueShare from a dict
payment_revenue_share_from_dict = PaymentRevenueShare.from_dict(payment_revenue_share_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


