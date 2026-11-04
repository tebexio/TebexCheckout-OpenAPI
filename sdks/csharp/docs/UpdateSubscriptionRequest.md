# TebexCheckout.Model.UpdateSubscriptionRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Immediate** | **bool** | When &#x60;true&#x60; (default), the change is applied immediately and any pro-rata charge is made now. When &#x60;false&#x60;, the change is scheduled for the next renewal interval and the recurring payment&#39;s status becomes &#x60;Pending Upgrade&#x60; until then. | [optional] [default to true]
**Items** | [**List&lt;UpdateSubscriptionRequestItemsInner&gt;**](UpdateSubscriptionRequestItemsInner.md) | An array containing the items to be added to the recurring payment. **Only 1 item is supported at this time.** | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

