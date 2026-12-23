# TebexCheckoutApi.BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **Number** |  | [optional] 
**basket** | **Number** | Numeric basket ID | [optional] 
**_package** | **Number** | The Tebex package ID associated with this item. &#x60;null&#x60; unless the item was added with &#x60;trial_days&#x60;. | [optional] 
**override** | **Number** | An override price for this item. &#x60;0&#x60; when there is none. | [optional] 
**quantity** | **Number** |  | [optional] 
**server** | **Number** |  | [optional] 
**price** | **Number** |  | [optional] 
**giftUsernameId** | **String** | The &#x60;targetUsername&#x60; of a gifted item, or &#x60;null&#x60; when the item is for the basket&#39;s &#x60;username&#x60;. | [optional] 
**options** | **Object** |  | [optional] 
**recurring** | **Boolean** |  | [optional] 
**isRecurring** | **Boolean** | The same as &#x60;recurring&#x60;. | [optional] 
**recurringPeriod** | **String** | The renewal period of a subscription row in words. | [optional] 
**recurringNextPaymentDate** | **String** | Only set on baskets that update a subscription&#39;s payment method. Formatted as &#x60;DD/MM/YYYY&#x60;. | [optional] 
**meta** | [**BasketRowMeta**](BasketRowMeta.md) |  | [optional] 
**custom** | **Object** | The custom data stored on this row. | [optional] 
**imageUrl** | **String** |  | [optional] 
**recurringPrice** | **Number** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] 


