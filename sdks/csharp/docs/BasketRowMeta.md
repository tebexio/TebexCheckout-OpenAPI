# TebexCheckout.Model.BasketRowMeta
Data stored on the row. Only the documented keys are part of the API; other keys can be present and can change without notice.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | **string** |  | [optional] 
**Rowprice** | **float** |  | [optional] 
**Initialprice** | **float** |  | [optional] 
**IsCumulative** | **bool** |  | [optional] 
**RequiredPackages** | **List&lt;int&gt;** |  | [optional] 
**RequiresAny** | **bool** |  | [optional] 
**Category** | **bool** |  | [optional] 
**ProducesGiftCard** | **bool** |  | [optional] 
**AllowsGiftCards** | **bool** |  | [optional] 
**Servers** | **List&lt;int&gt;** |  | [optional] 
**Limits** | [**BasketRowMetaLimits**](BasketRowMetaLimits.md) |  | [optional] 
**HasDeliverables** | **bool** |  | [optional] 
**DeliverableTypes** | **List&lt;string&gt;** |  | [optional] 
**DownloadLink** | **string** |  | [optional] 
**HasSellerProtection** | **bool** |  | [optional] 
**ItemType** | [**BasketRowMetaItemType**](BasketRowMetaItemType.md) |  | [optional] 
**RevenueShare** | [**List&lt;BasketRowMetaRevenueShareInner&gt;**](BasketRowMetaRevenueShareInner.md) |  | [optional] 
**Image** | **string** |  | [optional] 
**Realprice** | **float** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

