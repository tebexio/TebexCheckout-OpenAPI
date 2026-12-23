# Payment_products_inner
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **id** | **Integer** | The Tebex package ID, or &#x60;null&#x60; for packages created through the Checkout API without &#x60;trial_days&#x60;. | [optional] [default to null] |
| **type** | **String** | The package &#x60;type&#x60;, for example &#x60;single&#x60; or &#x60;subscription&#x60;. | [optional] [default to null] |
| **name** | **String** |  | [optional] [default to null] |
| **quantity** | **Integer** |  | [optional] [default to null] |
| **base\_price** | [**Payment_products_inner_base_price**](Payment_products_inner_base_price.md) |  | [optional] [default to null] |
| **paid\_price** | [**Payment_products_inner_paid_price**](Payment_products_inner_paid_price.md) |  | [optional] [default to null] |
| **variables** | [**List**](Payment_products_inner_variables_inner.md) |  | [optional] [default to null] |
| **expires\_at** | **Date** |  | [optional] [default to null] |
| **custom** | [**oas_any_type_not_mapped**](.md) | Any custom data associated with the product | [optional] [default to null] |
| **username** | [**PaymentUsername**](PaymentUsername.md) |  | [optional] [default to null] |
| **servers** | [**List**](Payment_products_inner_servers_inner.md) |  | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

