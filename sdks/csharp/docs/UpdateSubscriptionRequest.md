# TebexCheckout.Model.UpdateSubscriptionRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Immediate** | **bool** | When &#x60;true&#x60; (default), the change is applied immediately and any pro-rata charge is made now. When &#x60;false&#x60;, a price increase is scheduled for the next renewal interval and the recurring payment&#39;s status becomes &#x60;Pending Upgrade&#x60; until then. Must be a JSON boolean. Ignored for billing frequency changes. | [optional] [default to true]
**Items** | [**List&lt;UpdateSubscriptionRequestItemsInner&gt;**](UpdateSubscriptionRequestItemsInner.md) | An array containing the new item for the recurring payment. **Exactly 1 item must be provided.** | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

