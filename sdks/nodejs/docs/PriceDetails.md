# TebexCheckoutApi.PriceDetails

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fullPrice** | **Number** |  | [optional] 
**subTotal** | **Number** |  | [optional] 
**discounts** | [**[PriceDetailsDiscount]**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. | [optional] 
**total** | **Number** |  | [optional] 
**surcharges** | **[Object]** | Currently always empty. | [optional] 
**tax** | [**PriceDetailsTax**](PriceDetailsTax.md) |  | [optional] 
**balance** | **Number** |  | [optional] 
**sales** | [**[PriceDetailsSale]**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. | [optional] 
**giftcards** | [**[PriceDetailsGiftCard]**](PriceDetailsGiftCard.md) |  | [optional] 
**recurring** | [**PriceDetailsRecurring**](PriceDetailsRecurring.md) |  | [optional] 
**roundUp** | **Number** |  | [optional] 
**currencyCode** | **String** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 
**currencySymbol** | **String** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] 


