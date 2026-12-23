# # PriceDetails

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**full_price** | **float** |  | [optional]
**sub_total** | **float** |  | [optional]
**discounts** | [**\TebexCheckout\Model\PriceDetailsDiscount[]**](PriceDetailsDiscount.md) | The coupons and creator code applied to the basket. | [optional]
**total** | **float** |  | [optional]
**surcharges** | **object[]** | Currently always empty. | [optional]
**tax** | [**\TebexCheckout\Model\PriceDetailsTax**](PriceDetailsTax.md) |  | [optional]
**balance** | **float** |  | [optional]
**sales** | [**\TebexCheckout\Model\PriceDetailsSale[]**](PriceDetailsSale.md) | The discounts applied by sales, one entry for each sale and row it applies to. | [optional]
**giftcards** | [**\TebexCheckout\Model\PriceDetailsGiftCard[]**](PriceDetailsGiftCard.md) |  | [optional]
**recurring** | [**\TebexCheckout\Model\PriceDetailsRecurring**](PriceDetailsRecurring.md) |  | [optional]
**round_up** | **float** |  | [optional]
**currency_code** | **string** | The basket currency. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional]
**currency_symbol** | **string** | The basket currency symbol. &#x60;null&#x60; on baskets created with &#x60;POST /checkout&#x60;. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
