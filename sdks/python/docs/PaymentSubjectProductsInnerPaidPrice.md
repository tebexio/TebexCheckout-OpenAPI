# PaymentSubjectProductsInnerPaidPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 

## Example

```python
from TebexCheckout.models.payment_subject_products_inner_paid_price import PaymentSubjectProductsInnerPaidPrice

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentSubjectProductsInnerPaidPrice from a JSON string
payment_subject_products_inner_paid_price_instance = PaymentSubjectProductsInnerPaidPrice.from_json(json)
# print the JSON string representation of the object
print(PaymentSubjectProductsInnerPaidPrice.to_json())

# convert the object into a dict
payment_subject_products_inner_paid_price_dict = payment_subject_products_inner_paid_price_instance.to_dict()
# create an instance of PaymentSubjectProductsInnerPaidPrice from a dict
payment_subject_products_inner_paid_price_from_dict = PaymentSubjectProductsInnerPaidPrice.from_dict(payment_subject_products_inner_paid_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


