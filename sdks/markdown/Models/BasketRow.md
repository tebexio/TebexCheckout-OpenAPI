# BasketRow
## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
| **id** | **Integer** |  | [optional] [default to null] |
| **basket** | **Integer** | Numeric basket ID | [optional] [default to null] |
| **package** | **Integer** | The Tebex package ID associated with this item. &#x60;null&#x60; unless the item was added with &#x60;trial_days&#x60;. | [optional] [default to null] |
| **override** | **Float** | An override price for this item. &#x60;0&#x60; when there is none. | [optional] [default to null] |
| **quantity** | **Integer** |  | [optional] [default to null] |
| **server** | **Integer** |  | [optional] [default to null] |
| **price** | **Float** |  | [optional] [default to null] |
| **gift\_username\_id** | **String** | The &#x60;targetUsername&#x60; of a gifted item, or &#x60;null&#x60; when the item is for the basket&#39;s &#x60;username&#x60;. | [optional] [default to null] |
| **options** | [**Object**](.md) |  | [optional] [default to null] |
| **recurring** | **Boolean** |  | [optional] [default to null] |
| **is\_recurring** | **Boolean** | The same as &#x60;recurring&#x60;. | [optional] [default to null] |
| **recurring\_period** | **String** | The renewal period of a subscription row in words. | [optional] [default to null] |
| **recurring\_next\_payment\_date** | **String** | Only set on baskets that update a subscription&#39;s payment method. Formatted as &#x60;DD/MM/YYYY&#x60;. | [optional] [default to null] |
| **meta** | [**BasketRow_meta**](BasketRow_meta.md) |  | [optional] [default to null] |
| **custom** | [**oas_any_type_not_mapped**](.md) | The custom data stored on this row. | [optional] [default to null] |
| **image\_url** | **String** |  | [optional] [default to null] |
| **recurring\_price** | **Float** | The per-unit renewal price of this row if it is a subscription (multiply by &#x60;quantity&#x60;; before tax and discounts), otherwise &#x60;null&#x60;. | [optional] [default to null] |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

