# # BasketLinks

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payment** | **string** | The &#x60;links.payment&#x60; property is only returned when the basket has a payment with a final status such as &#x60;Complete&#x60;, &#x60;Refund&#x60; or &#x60;Chargeback&#x60; (not &#x60;Pending&#x60;, payment processing or &#x60;Refund Pending&#x60;). It is the API URL of that payment. | [optional]
**checkout** | **string** | The &#x60;links.checkout&#x60; property is returned when there is no such payment, and is the URL to send the customer to make payment. It is also returned while a refund is pending. | [optional]

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
