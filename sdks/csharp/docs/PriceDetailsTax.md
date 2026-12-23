# TebexCheckout.Model.PriceDetailsTax
The tax calculated for the basket. It is the number `0` until tax has been calculated, for example before the customer's location is known.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | **string** | The name of the tax, for example &#x60;VAT&#x60;. | [optional] 
**TaxAmount** | **float** |  | [optional] 
**TaxableAmount** | **float** |  | [optional] 
**DocumentCode** | **string** |  | [optional] 
**ReportingTax** | [**TaxDetailsReportingTax**](TaxDetailsReportingTax.md) |  | [optional] 
**TaxPerItem** | [**List&lt;TaxDetailsTaxPerItemInner&gt;**](TaxDetailsTaxPerItemInner.md) |  | [optional] 
**TaxMode** | **string** |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

