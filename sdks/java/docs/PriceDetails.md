

# PriceDetails


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**fullPrice** | **Float** |  |  [optional] |
|**subTotal** | **Float** |  |  [optional] |
|**discounts** | [**List&lt;PriceDetailsDiscount&gt;**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. |  [optional] |
|**total** | **Float** |  |  [optional] |
|**surcharges** | **List&lt;Object&gt;** | Currently always empty. |  [optional] |
|**tax** | [**PriceDetailsTax**](PriceDetailsTax.md) |  |  [optional] |
|**balance** | **Float** |  |  [optional] |
|**sales** | [**List&lt;PriceDetailsSale&gt;**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. |  [optional] |
|**giftcards** | [**List&lt;PriceDetailsGiftCard&gt;**](PriceDetailsGiftCard.md) |  |  [optional] |
|**recurring** | [**PriceDetailsRecurring**](PriceDetailsRecurring.md) |  |  [optional] |
|**roundUp** | **BigDecimal** |  |  [optional] |
|**currencyCode** | **String** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. |  [optional] |
|**currencySymbol** | **String** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. |  [optional] |



