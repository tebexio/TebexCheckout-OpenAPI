# Payment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **str** |  | [optional] 
**status** | [**PaymentStatus**](PaymentStatus.md) |  | [optional] 
**payment_sequence** | **str** | One of &#x60;oneoff&#x60;, &#x60;first&#x60; (the first payment of a subscription), &#x60;recurring&#x60; (a renewal), &#x60;single&#x60; or &#x60;mixed&#x60;. | [optional] 
**created_at** | **datetime** |  | [optional] 
**creator_code** | **str** | The creator code used for this payment. | [optional] 
**creator_code_id** | **int** | The ID of the creator code. Only set on renewal payments. | [optional] 
**price** | [**PaymentPrice**](PaymentPrice.md) |  | [optional] 
**price_paid** | [**PaymentPricePaid**](PaymentPricePaid.md) |  | [optional] 
**payment_method** | [**PaymentPaymentMethod**](PaymentPaymentMethod.md) |  | [optional] 
**revenue_share** | [**List[PaymentRevenueShare]**](PaymentRevenueShare.md) |  | [optional] 
**rev_share_amount** | **float** | The amount paid to the creator code&#39;s wallet. Only set on renewal payments. | [optional] 
**decline_reason** | [**PaymentDeclineReason**](PaymentDeclineReason.md) |  | [optional] 
**fees** | [**PaymentFees**](PaymentFees.md) |  | [optional] 
**customer** | [**PaymentCustomer**](PaymentCustomer.md) |  | [optional] 
**products** | [**List[PaymentProductsInner]**](PaymentProductsInner.md) |  | [optional] 
**coupons** | [**List[PaymentCoupon]**](PaymentCoupon.md) |  | [optional] 
**gift_cards** | [**List[PaymentGiftCard]**](PaymentGiftCard.md) |  | [optional] 
**recurring_payment_reference** | **str** | The recurring payment created or renewed by this payment. &#x60;null&#x60; when there is none, or when a payment created more than one recurring payment. | [optional] 
**custom** | **object** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional] 
**currency_symbol** | **str** | The currency symbol, when regional pricing was used. | [optional] 
**payment_method_saved** | **bool** | Whether the customer saved their payment method. | [optional] 
**paid_by_verified_customer** | **bool** |  | [optional] 
**settled_at** | **datetime** | When the payment was settled to your wallet. | [optional] 

## Example

```python
from TebexCheckout.models.payment import Payment

# TODO update the JSON string below
json = "{}"
# create an instance of Payment from a JSON string
payment_instance = Payment.from_json(json)
# print the JSON string representation of the object
print(Payment.to_json())

# convert the object into a dict
payment_dict = payment_instance.to_dict()
# create an instance of Payment from a dict
payment_from_dict = Payment.from_dict(payment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


