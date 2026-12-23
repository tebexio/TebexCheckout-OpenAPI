# Basket
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **ident** | **String** |  | [optional] [default to null] |
| **expire** | **String** | The date and time (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;) after which the basket can no longer be used to checkout. | [optional] [default to null] |
| **price** | **Float** |  | [optional] [default to null] |
| **priceDetails** | [**PriceDetails**](PriceDetails.md) |  | [optional] [default to null] |
| **isPaymentMethodUpdate** | **Boolean** | Whether this basket was created to update a subscription&#39;s payment method. | [optional] [default to null] |
| **returnUrl** | **String** | Only set on baskets that update a subscription&#39;s payment method. The &#x60;return_url&#x60; you send is not returned here; see &#x60;cancel_url&#x60;. | [optional] [default to null] |
| **complete** | **Boolean** |  | [optional] [default to null] |
| **tax** | **BigDecimal** | Legacy field, always &#x60;0&#x60;. Use &#x60;priceDetails.tax&#x60;. | [optional] [default to null] |
| **username** | **String** | The &#x60;username&#x60; set on the basket. | [optional] [default to null] |
| **email\_immutable** | **Boolean** |  | [optional] [default to null] |
| **discounts** | **List** | Legacy field, always &#x60;null&#x60;. Applied coupons and creator codes are listed in &#x60;priceDetails.discounts&#x60;. | [optional] [default to null] |
| **coupons** | [**List**](BasketCoupon.md) |  | [optional] [default to null] |
| **giftcards** | [**List**](BasketGiftCard.md) |  | [optional] [default to null] |
| **address** | [**Address**](Address.md) |  | [optional] [default to null] |
| **rows** | [**List**](BasketRow.md) |  | [optional] [default to null] |
| **fingerprint** | **String** | Browser fingerprint to identify the user | [optional] [default to null] |
| **creator\_code** | **String** | The creator code applied to the basket, or an empty string. The creator code is used to share a percentage of the payment with another party. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes | [optional] [default to null] |
| **roundup** | [**Basket_roundup**](Basket_roundup.md) |  | [optional] [default to null] |
| **cancel\_url** | **String** | Where the customer is sent when they leave checkout without paying. This is the &#x60;cancel_url&#x60; you sent. On standalone projects it falls back to &#x60;return_url&#x60; and then to &#x60;https://www.tebex.io/&#x60;; on other projects it falls back to your store&#39;s basket page. | [optional] [default to null] |
| **complete\_url** | **String** |  | [optional] [default to null] |
| **complete\_auto\_redirect** | **Boolean** |  | [optional] [default to null] |
| **recurring\_items** | [**List**](BasketRow.md) | The subscription rows in this basket. A basket may contain more than one subscription, alongside one-time rows. | [optional] [default to null] |
| **payment** | [**BasketPayment**](BasketPayment.md) |  | [optional] [default to null] |
| **custom** | [**oas_any_type_not_mapped**](.md) | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. | [optional] [default to null] |
| **links** | [**BasketLinks**](BasketLinks.md) |  | [optional] [default to null] |
| **company\_details** | [**CompanyDetails**](CompanyDetails.md) |  | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

