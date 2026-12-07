# TebexCheckoutApi.Package

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** | The name of the item being purchased. This should be user-friendly as it is shown to the customer on checkout and receipts. | [optional] 
**price** | **Number** | A float (decimal describing the price of the package in your account currency) | [optional] 
**type** | **String** | Either &#x60;single&#x60; for a one-time payment or &#x60;subscription&#x60; for a recurring payment. When omitted, the request-level &#x60;type&#x60; is used (default &#x60;single&#x60;). A basket can contain both types; add each package as a separate item. | [optional] 
**expiryPeriod** | **String** | The renewal period of this item. Required together with &#x60;expiry_length&#x60; when &#x60;type&#x60; is &#x60;subscription&#x60;; without a valid value the item is charged once and no recurring payment is created. | [optional] 
**expiryLength** | **Number** | An integer representing the number of &#x60;expiry_periods&#x60; that make up the renewal period. Required when &#x60;type&#x60; is &#x60;subscription&#x60;; without it the item is charged once and no recurring payment is created. | [optional] 
**custom** | **Object** | A map of data that is passed back to you via the webhook (for example, a tracking ID) | [optional] 



## Enum: TypeEnum


* `single` (value: `"single"`)

* `subscription` (value: `"subscription"`)





## Enum: ExpiryPeriodEnum


* `day` (value: `"day"`)

* `month` (value: `"month"`)

* `year` (value: `"year"`)




