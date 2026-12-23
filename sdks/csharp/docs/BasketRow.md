# TebexCheckout.Model.BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int** |  | [optional] 
**Basket** | **int** | Numeric basket ID | [optional] 
**Package** | **int?** | The Tebex package ID associated with this item. &#x60;null&#x60; unless the item was added with &#x60;trial_days&#x60;. | [optional] 
**Override** | **float** | An override price for this item. &#x60;0&#x60; when there is none. | [optional] 
**Quantity** | **int** |  | [optional] 
**Server** | **int?** |  | [optional] 
**Price** | **float** |  | [optional] 
**GiftUsernameId** | **string** | The &#x60;targetUsername&#x60; of a gifted item, or &#x60;null&#x60; when the item is for the basket&#39;s &#x60;username&#x60;. | [optional] 
**Options** | **Object** |  | [optional] 
**Recurring** | **bool** |  | [optional] 
**IsRecurring** | **bool** | The same as &#x60;recurring&#x60;. | [optional] 
**RecurringPeriod** | **string** | The renewal period of a subscription row in words. | [optional] 
**RecurringNextPaymentDate** | **string** | Only set on baskets that update a subscription&#39;s payment method. Formatted as &#x60;DD/MM/YYYY&#x60;. | [optional] 
**Meta** | [**BasketRowMeta**](BasketRowMeta.md) |  | [optional] 
**Custom** | **Object** | The custom data stored on this row. | [optional] 
**ImageUrl** | **string** |  | [optional] 
**RecurringPrice** | **float?** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

