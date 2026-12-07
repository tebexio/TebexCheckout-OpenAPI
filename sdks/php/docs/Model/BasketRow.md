# # BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional]
**basket** | **int** | Numeric basket ID | [optional]
**package** | **int** | Package ID associated with this item | [optional]
**override** | **int** | Package ID associated with this item | [optional]
**quantity** | **int** |  | [optional]
**server** | **int** |  | [optional]
**price** | **float** |  | [optional]
**gift_username_id** | **int** |  | [optional]
**options** | **object** |  | [optional]
**recurring** | **bool** |  | [optional]
**recurring_period** | **string** |  | [optional]
**recurring_next_payment_date** | **\DateTime** |  | [optional]
**meta** | [**\TebexCheckout\Model\BasketRowMeta**](BasketRowMeta.md) |  | [optional]
**custom** | **object** |  | [optional]
**image_url** | **string** |  | [optional]
**recurring_price** | **float** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
