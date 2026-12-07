# TebexCheckoutApi.BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **Number** |  | [optional] 
**basket** | **Number** | Numeric basket ID | [optional] 
**_package** | **Number** | Package ID associated with this item | [optional] 
**override** | **Number** | Package ID associated with this item | [optional] 
**quantity** | **Number** |  | [optional] 
**server** | **Number** |  | [optional] 
**price** | **Number** |  | [optional] 
**giftUsernameId** | **Number** |  | [optional] 
**options** | **Object** |  | [optional] 
**recurring** | **Boolean** |  | [optional] 
**recurringPeriod** | **String** |  | [optional] 
**recurringNextPaymentDate** | **Date** |  | [optional] 
**meta** | [**BasketRowMeta**](BasketRowMeta.md) |  | [optional] 
**custom** | **Object** |  | [optional] 
**imageUrl** | **String** |  | [optional] 
**recurringPrice** | **Number** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] 


