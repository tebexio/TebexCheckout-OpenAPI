# TebexCheckout.Model.PriceDetailsRecurring
Legacy field. It is only populated for baskets that use the removed basket-level `type`, and is otherwise `null`. A basket can contain more than one subscription. Use `rows[].recurring_price` for each subscription row's renewal price.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Amount** | **float** |  | [optional] 
**Tax** | **float** |  | [optional] 
**Period** | **string** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

