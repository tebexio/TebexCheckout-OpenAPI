

# BasketRow


## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**id** | **Integer** |  |  [optional] |
|**basket** | **Integer** | Numeric basket ID |  [optional] |
|**_package** | **Integer** | Package ID associated with this item |  [optional] |
|**override** | **Integer** | Package ID associated with this item |  [optional] |
|**quantity** | **Integer** |  |  [optional] |
|**server** | **Integer** |  |  [optional] |
|**price** | **Float** |  |  [optional] |
|**giftUsernameId** | **Integer** |  |  [optional] |
|**options** | **Object** |  |  [optional] |
|**recurring** | **Boolean** |  |  [optional] |
|**recurringPeriod** | **String** |  |  [optional] |
|**recurringNextPaymentDate** | **OffsetDateTime** |  |  [optional] |
|**meta** | [**BasketRowMeta**](BasketRowMeta.md) |  |  [optional] |
|**custom** | **Object** |  |  [optional] |
|**imageUrl** | **String** |  |  [optional] |
|**recurringPrice** | **Float** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. |  [optional] |



