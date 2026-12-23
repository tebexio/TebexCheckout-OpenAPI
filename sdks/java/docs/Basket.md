

# Basket

A basket. Responses can also contain fields used only by the Tebex checkout page; they are not part of the API and can change without notice.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**ident** | **String** |  |  [optional] |
|**expire** | **String** | The date and time (UTC, &#x60;YYYY-MM-DD HH:MM:SS&#x60;) after which the basket can no longer be used to checkout. |  [optional] |
|**price** | **Float** |  |  [optional] |
|**priceDetails** | [**PriceDetails**](PriceDetails.md) |  |  [optional] |
|**isPaymentMethodUpdate** | **Boolean** | Whether this basket was created to update a subscription&#39;s payment method. |  [optional] |
|**returnUrl** | **String** | Only set on baskets that update a subscription&#39;s payment method. The &#x60;return_url&#x60; you send is not returned here; see &#x60;cancel_url&#x60;. |  [optional] |
|**complete** | **Boolean** |  |  [optional] |
|**tax** | **BigDecimal** | Legacy field, always &#x60;0&#x60;. Use &#x60;priceDetails.tax&#x60;. |  [optional] |
|**username** | **String** | The &#x60;username&#x60; set on the basket. |  [optional] |
|**emailImmutable** | **Boolean** |  |  [optional] |
|**discounts** | **List&lt;Object&gt;** | Legacy field, always &#x60;null&#x60;. Applied coupons and creator codes are listed in &#x60;priceDetails.discounts&#x60;. |  [optional] |
|**coupons** | [**List&lt;BasketCoupon&gt;**](BasketCoupon.md) |  |  [optional] |
|**giftcards** | [**List&lt;BasketGiftCard&gt;**](BasketGiftCard.md) |  |  [optional] |
|**address** | [**Address**](Address.md) |  |  [optional] |
|**rows** | [**List&lt;BasketRow&gt;**](BasketRow.md) |  |  [optional] |
|**fingerprint** | **String** | Browser fingerprint to identify the user |  [optional] |
|**creatorCode** | **String** | The creator code applied to the basket, or an empty string. The creator code is used to share a percentage of the payment with another party. See more about creator codes at https://docs.tebex.io/creators/tebex-control-panel/engagement/creator-codes |  [optional] |
|**roundup** | [**BasketRoundup**](BasketRoundup.md) |  |  [optional] |
|**cancelUrl** | **String** | Where the customer is sent when they leave checkout without paying. This is the &#x60;cancel_url&#x60; you sent. On standalone projects it falls back to &#x60;return_url&#x60; and then to &#x60;https://www.tebex.io/&#x60;; on other projects it falls back to your store&#39;s basket page. |  [optional] |
|**completeUrl** | **String** |  |  [optional] |
|**completeAutoRedirect** | **Boolean** |  |  [optional] |
|**recurringItems** | [**List&lt;BasketRow&gt;**](BasketRow.md) | The subscription rows in this basket. A basket may contain more than one subscription, alongside one-time rows. |  [optional] |
|**payment** | [**BasketPayment**](BasketPayment.md) |  |  [optional] |
|**custom** | **Object** | The custom data stored on the basket. This is usually an object; an empty object can be returned as an empty array. |  [optional] |
|**links** | [**BasketLinks**](BasketLinks.md) |  |  [optional] |
|**companyDetails** | [**CompanyDetails**](CompanyDetails.md) |  |  [optional] |



