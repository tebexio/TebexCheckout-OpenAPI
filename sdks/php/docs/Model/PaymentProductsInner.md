# # PaymentProductsInner

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. | [optional]
**type** | **string** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. | [optional]
**name** | **string** |  | [optional]
**quantity** | **int** |  | [optional]
**base_price** | [**\TebexCheckout\Model\PaymentProductsInnerBasePrice**](PaymentProductsInnerBasePrice.md) |  | [optional]
**paid_price** | [**\TebexCheckout\Model\PaymentProductsInnerPaidPrice**](PaymentProductsInnerPaidPrice.md) |  | [optional]
**variables** | [**\TebexCheckout\Model\PaymentProductsInnerVariablesInner[]**](PaymentProductsInnerVariablesInner.md) |  | [optional]
**expires_at** | **\DateTime** |  | [optional]
**custom** | **mixed** | Any custom data associated with the product | [optional]
**username** | [**\TebexCheckout\Model\PaymentUsername**](PaymentUsername.md) |  | [optional]
**servers** | [**\TebexCheckout\Model\PaymentProductsInnerServersInner[]**](PaymentProductsInnerServersInner.md) |  | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
