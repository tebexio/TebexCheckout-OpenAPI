# TebexCheckout.Model.PriceDetails

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**FullPrice** | **float** |  | [optional] 
**SubTotal** | **float** |  | [optional] 
**Discounts** | [**List&lt;PriceDetailsDiscount&gt;**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. | [optional] 
**Total** | **float** |  | [optional] 
**Surcharges** | **List&lt;Object&gt;** | Currently always empty. | [optional] 
**Tax** | [**PriceDetailsTax**](PriceDetailsTax.md) |  | [optional] 
**Balance** | **float** |  | [optional] 
**Sales** | [**List&lt;PriceDetailsSale&gt;**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. | [optional] 
**Giftcards** | [**List&lt;PriceDetailsGiftCard&gt;**](PriceDetailsGiftCard.md) |  | [optional] 
**Recurring** | [**PriceDetailsRecurring**](PriceDetailsRecurring.md) |  | [optional] 
**RoundUp** | **decimal?** |  | [optional] 
**CurrencyCode** | **string** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 
**CurrencySymbol** | **string** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

