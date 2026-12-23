# PriceDetails
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **fullPrice** | **Float** |  | [optional] [default to null] |
| **subTotal** | **Float** |  | [optional] [default to null] |
| **discounts** | [**List**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. | [optional] [default to null] |
| **total** | **Float** |  | [optional] [default to null] |
| **surcharges** | **List** | Currently always empty. | [optional] [default to null] |
| **tax** | [**PriceDetails_tax**](PriceDetails_tax.md) |  | [optional] [default to null] |
| **balance** | **Float** |  | [optional] [default to null] |
| **sales** | [**List**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. | [optional] [default to null] |
| **giftcards** | [**List**](PriceDetailsGiftCard.md) |  | [optional] [default to null] |
| **recurring** | [**PriceDetails_recurring**](PriceDetails_recurring.md) |  | [optional] [default to null] |
| **roundUp** | **BigDecimal** |  | [optional] [default to null] |
| **currencyCode** | **String** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] [default to null] |
| **currencySymbol** | **String** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

