# Basket

A basket. Responses can also contain fields used only by the Tebex checkout page; they are not part of the API and can change without notice.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ident** | **str** |  | [optional] 
**expire** | **str** | The date and time (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;) after which the basket can no longer be used to checkout. | [optional] 
**price** | **float** |  | [optional] 
**price_details** | [**PriceDetails**](PriceDetails.md) |  | [optional] 
**is_payment_method_update** | **bool** | Whether this basket was created to update a subscription&#39;s payment method. | [optional] 
**return_url** | **str** | Only set on baskets that update a subscription&#39;s payment method. The &#x60;return_url&#x60; you send is not returned here; see &#x60;cancel_url&#x60;. | [optional] 
**complete** | **bool** |  | [optional] 
**tax** | **float** | Legacy field, always &#x60;0&#x60;. Use &#x60;priceDetails.tax&#x60;. | [optional] 
**username** | **str** | The &#x60;username&#x60; set on the basket. | [optional] 
**email_immutable** | **bool** |  | [optional] 
**discounts** | **List[object]** | Legacy field, always &#x60;null&#x60;. Applied coupons and creator codes are listed in &#x60;priceDetails.discounts&#x60;. | [optional] 
**coupons** | [**List[BasketCoupon]**](BasketCoupon.md) |  | [optional] 
**giftcards** | [**List[BasketGiftCard]**](BasketGiftCard.md) |  | [optional] 
**address** | [**Address**](Address.md) |  | [optional] 
**rows** | [**List[BasketRow]**](BasketRow.md) |  | [optional] 
**fingerprint** | **str** | Browser fingerprint to identify the user | [optional] 
**creator_code** | **str** | The creator code applied to the basket, or an empty string. The creator code is used to share a percentage of the payment with another party. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes | [optional] 
**roundup** | [**BasketRoundup**](BasketRoundup.md) |  | [optional] 
**cancel_url** | **str** | Where the customer is sent when they leave checkout without paying. This is the &#x60;cancel_url&#x60; you sent. On standalone projects it falls back to &#x60;return_url&#x60; and then to &#x60;https://www.tebex.io/&#x60;; on other projects it falls back to your store&#39;s basket page. | [optional] 
**complete_url** | **str** |  | [optional] 
**complete_auto_redirect** | **bool** |  | [optional] 
**recurring_items** | [**List[BasketRow]**](BasketRow.md) | The subscription rows in this basket. A basket may contain more than one subscription, alongside one-time rows. | [optional] 
**payment** | [**BasketPayment**](BasketPayment.md) |  | [optional] 
**custom** | **object** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional] 
**links** | [**BasketLinks**](BasketLinks.md) |  | [optional] 
**company_details** | [**CompanyDetails**](CompanyDetails.md) |  | [optional] 

## Example

```python
from TebexCheckout.models.basket import Basket

# TODO update the JSON string below
json = "{}"
# create an instance of Basket from a JSON string
basket_instance = Basket.from_json(json)
# print the JSON string representation of the object
print(Basket.to_json())

# convert the object into a dict
basket_dict = basket_instance.to_dict()
# create an instance of Basket from a dict
basket_from_dict = Basket.from_dict(basket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


