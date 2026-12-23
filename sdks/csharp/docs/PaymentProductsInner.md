# TebexCheckout.Model.PaymentProductsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int?** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. | [optional] 
**Type** | **string** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. | [optional] 
**Name** | **string** |  | [optional] 
**Quantity** | **int** |  | [optional] 
**BasePrice** | [**PaymentProductsInnerBasePrice**](PaymentProductsInnerBasePrice.md) |  | [optional] 
**PaidPrice** | [**PaymentProductsInnerPaidPrice**](PaymentProductsInnerPaidPrice.md) |  | [optional] 
**Variables** | [**List&lt;PaymentProductsInnerVariablesInner&gt;**](PaymentProductsInnerVariablesInner.md) |  | [optional] 
**ExpiresAt** | **DateTime?** |  | [optional] 
**Custom** | **Object** | Any custom data associated with the product | [optional] 
**Username** | [**PaymentUsername**](PaymentUsername.md) |  | [optional] 
**Servers** | [**List&lt;PaymentProductsInnerServersInner&gt;**](PaymentProductsInnerServersInner.md) |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

