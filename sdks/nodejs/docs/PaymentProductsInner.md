# TebexCheckoutApi.PaymentProductsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **Number** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. | [optional] 
**type** | **String** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. | [optional] 
**name** | **String** |  | [optional] 
**quantity** | **Number** |  | [optional] 
**basePrice** | [**PaymentProductsInnerBasePrice**](PaymentProductsInnerBasePrice.md) |  | [optional] 
**paidPrice** | [**PaymentProductsInnerPaidPrice**](PaymentProductsInnerPaidPrice.md) |  | [optional] 
**variables** | [**[PaymentProductsInnerVariablesInner]**](PaymentProductsInnerVariablesInner.md) |  | [optional] 
**expiresAt** | **Date** |  | [optional] 
**custom** | **Object** | Any custom data associated with the product | [optional] 
**username** | [**PaymentUsername**](PaymentUsername.md) |  | [optional] 
**servers** | [**[PaymentProductsInnerServersInner]**](PaymentProductsInnerServersInner.md) |  | [optional] 


