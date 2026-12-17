# TebexCheckout.Model.BasketRow

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int** |  | [optional] 
**Basket** | **int** | Numeric basket ID | [optional] 
**Package** | **int?** | Package ID associated with this item | [optional] 
**Override** | **int** | Package ID associated with this item | [optional] 
**Quantity** | **int** |  | [optional] 
**Server** | **int?** |  | [optional] 
**Price** | **float** |  | [optional] 
**GiftUsernameId** | **int?** |  | [optional] 
**Options** | **Object** |  | [optional] 
**Recurring** | **bool** |  | [optional] 
**RecurringPeriod** | **string** |  | [optional] 
**RecurringNextPaymentDate** | **DateTime?** |  | [optional] 
**Meta** | [**BasketRowMeta**](BasketRowMeta.md) |  | [optional] 
**Custom** | **Object** |  | [optional] 
**ImageUrl** | **string** |  | [optional] 
**RecurringPrice** | **float?** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

