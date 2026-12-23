

# PaymentProductsInner


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **Integer** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. |  [optional] |
|**type** | **String** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. |  [optional] |
|**name** | **String** |  |  [optional] |
|**quantity** | **Integer** |  |  [optional] |
|**basePrice** | [**PaymentProductsInnerBasePrice**](PaymentProductsInnerBasePrice.md) |  |  [optional] |
|**paidPrice** | [**PaymentProductsInnerPaidPrice**](PaymentProductsInnerPaidPrice.md) |  |  [optional] |
|**variables** | [**List&lt;PaymentProductsInnerVariablesInner&gt;**](PaymentProductsInnerVariablesInner.md) |  |  [optional] |
|**expiresAt** | **OffsetDateTime** |  |  [optional] |
|**custom** | **Object** | Any custom data associated with the product |  [optional] |
|**username** | [**PaymentUsername**](PaymentUsername.md) |  |  [optional] |
|**servers** | [**List&lt;PaymentProductsInnerServersInner&gt;**](PaymentProductsInnerServersInner.md) |  |  [optional] |



