# BasketPayment

A summary of the basket's latest payment, or `null` when there is none to report. It has one of two shapes: - When the basket is complete: the payment summary (`txnId`, `date`, `amount`, `status` and so on). - When the latest payment attempt was declined: only `txnId` and `reason`.  Use `GET /payments/{txnId}?type=txn_id` to fetch the full `Payment`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**txn_id** | **str** | The transaction ID of the payment. | [optional] 
**var_date** | **str** | When the payment was made (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;). | [optional] 
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**amount** | **float** | The amount charged at checkout, in &#x60;checkoutCurrency&#x60;. | [optional] 
**checkout_currency** | **str** |  | [optional] 
**complete_url** | **str** |  | [optional] 
**status** | **str** | &#x60;complete&#x60; when the payment&#39;s status is &#x60;Complete&#x60;, otherwise &#x60;pending&#x60; (including refunded and charged-back payments). | [optional] 
**payment_method_name** | **str** | The identifier of the payment method used. | [optional] 
**paid_by_verified_customer** | **bool** |  | [optional] 
**payment_complete_message** | **str** | Your project&#39;s payment complete message, if one is set. | [optional] 
**recurring_payments** | [**List[BasketPaymentRecurringPaymentsInner]**](BasketPaymentRecurringPaymentsInner.md) | Only present when the basket contains a subscription. One entry per recurring payment created by this payment. | [optional] 
**reason** | **str** | Only present when the latest payment attempt was declined. The decline reason code. | [optional] 

## Example

```python
from TebexCheckout.models.basket_payment import BasketPayment

# TODO update the JSON string below
json = "{}"
# create an instance of BasketPayment from a JSON string
basket_payment_instance = BasketPayment.from_json(json)
# print the JSON string representation of the object
print(BasketPayment.to_json())

# convert the object into a dict
basket_payment_dict = basket_payment_instance.to_dict()
# create an instance of BasketPayment from a dict
basket_payment_from_dict = BasketPayment.from_dict(basket_payment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


