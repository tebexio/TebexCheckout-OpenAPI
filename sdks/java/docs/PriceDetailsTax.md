

# PriceDetailsTax

The tax calculated for the basket. It is the number `0` until tax has been calculated, for example before the customer's location is known.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**name** | **String** | The name of the tax, for example &#x60;VAT&#x60;. |  [optional] |
|**taxAmount** | **Float** |  |  [optional] |
|**taxableAmount** | **Float** |  |  [optional] |
|**documentCode** | **String** |  |  [optional] |
|**reportingTax** | [**TaxDetailsReportingTax**](TaxDetailsReportingTax.md) |  |  [optional] |
|**taxPerItem** | [**List&lt;TaxDetailsTaxPerItemInner&gt;**](TaxDetailsTaxPerItemInner.md) |  |  [optional] |
|**taxMode** | [**TaxModeEnum**](#TaxModeEnum) |  |  [optional] |



## Enum: TaxModeEnum

| Name | Value |
|---- | -----|
| INCLUSIVE | &quot;inclusive&quot; |
| EXCLUSIVE | &quot;exclusive&quot; |



