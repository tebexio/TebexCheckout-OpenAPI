# # BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional]
**basket** | **int** | Numeric basket ID | [optional]
**package** | **int** | The Tebex package ID associated with this item. &#x60;null&#x60; unless the item was added with &#x60;trial_days&#x60;. | [optional]
**override** | **float** | An override price for this item. &#x60;0&#x60; when there is none. | [optional]
**quantity** | **int** |  | [optional]
**server** | **int** |  | [optional]
**price** | **float** |  | [optional]
**gift_username_id** | **string** | The &#x60;targetUsername&#x60; of a gifted item, or &#x60;null&#x60; when the item is for the basket&#39;s &#x60;username&#x60;. | [optional]
**options** | **object** |  | [optional]
**recurring** | **bool** |  | [optional]
**is_recurring** | **bool** | The same as &#x60;recurring&#x60;. | [optional]
**recurring_period** | **string** | The renewal period of a subscription row in words. | [optional]
**recurring_next_payment_date** | **string** | Only set on baskets that update a subscription&#39;s payment method. Formatted as &#x60;DD/MM/YYYY&#x60;. | [optional]
**meta** | [**\TebexCheckout\Model\BasketRowMeta**](BasketRowMeta.md) |  | [optional]
**custom** | **mixed** | The custom data stored on this row. | [optional]
**image_url** | **string** |  | [optional]
**recurring_price** | **float** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
