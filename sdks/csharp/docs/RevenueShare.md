# TebexCheckout.Model.RevenueShare
A payment destination. The `amount` values of all destinations for an item must not add up to more than the package price, and their `gateway_fee_percent` values must not add up to more than 100.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**WalletRef** | **string** | A valid Tebex wallet reference. | 
**Amount** | **float** | A float (decimal) value representing the amount of this payment in your account currency that is credited to the &#x60;wallet_ref&#x60; | 
**GatewayFeePercent** | **float** | A float (decimal) value representing the percentage of the gateway fee that should be dedicated from this wallet’s revenue share. This optional value can be anywhere between 0 - 100. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

