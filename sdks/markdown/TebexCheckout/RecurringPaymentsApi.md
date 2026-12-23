# RecurringPaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**cancelRecurringPayment**](RecurringPaymentsApi.md#cancelRecurringPayment) | **DELETE** /recurring-payments/{reference} | Cancel a recurring payment |
| [**getRecurringPayment**](RecurringPaymentsApi.md#getRecurringPayment) | **GET** /recurring-payments/{reference} | Fetch a recurring payment (subscription) by its reference |
| [**updateRecurringPayment**](RecurringPaymentsApi.md#updateRecurringPayment) | **PUT** /recurring-payments/{reference}/status | Pause or reactivate a recurring payment |
| [**updateSubscription**](RecurringPaymentsApi.md#updateSubscription) | **PUT** /recurring-payments/{reference} | Update a subscription with a new product / amount to pay - replacing the existing product |


<a name="cancelRecurringPayment"></a>
# **cancelRecurringPayment**
> RecurringPayment cancelRecurringPayment(reference)

Cancel a recurring payment

    This requests cancellation of the recurring payment for the reference provided. Recurring payment references start with &#x60;tbx-r-&#x60;.  The cancellation takes effect at the next renewal: &#x60;cancellation_requested_at&#x60; is set now, and the recurring payment keeps its current status (and the customer keeps access) until then. &#x60;cancelled_at&#x60; is set when it is actually cancelled.  A recurring payment that is not active (for example &#x60;Paused&#x60;, &#x60;Pending&#x60;, &#x60;Expired&#x60; or &#x60;Cancelled&#x60;) is returned unchanged with &#x60;200&#x60;.

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to cancel. | [default to null] |

### Return type

[**RecurringPayment**](../Models/RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

<a name="getRecurringPayment"></a>
# **getRecurringPayment**
> RecurringPayment getRecurringPayment(reference)

Fetch a recurring payment (subscription) by its reference

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to fetch. | [default to null] |

### Return type

[**RecurringPayment**](../Models/RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

<a name="updateRecurringPayment"></a>
# **updateRecurringPayment**
> RecurringPayment updateRecurringPayment(reference, updateRecurringPayment\_request)

Pause or reactivate a recurring payment

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to update. | [default to null] |
| **updateRecurringPayment\_request** | [**updateRecurringPayment_request**](../Models/updateRecurringPayment_request.md)|  | [optional] |

### Return type

[**RecurringPayment**](../Models/RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/problem+json

<a name="updateSubscription"></a>
# **updateSubscription**
> RecurringPayment updateSubscription(reference, updateSubscription\_request)

Update a subscription with a new product / amount to pay - replacing the existing product

    If the new subscription amount is higher than the existing amount, a pro-rata charge will be made to cover the cost of the new price up until the next billing date.  ### Scheduling an upgrade Provide &#x60;\&quot;immediate\&quot;: false&#x60; to schedule the price change for the next renewal interval instead of applying it now. No charge is made at the time of the request: - The recurring payment&#39;s &#x60;status.description&#x60; becomes &#x60;Pending Upgrade&#x60;, and &#x60;amount&#x60; continues to show the current (pre-upgrade) price. - At the next renewal the customer is charged the new price, the status returns to &#x60;Active&#x60;, and &#x60;amount&#x60; shows the new price.  Things to be aware of: - &#x60;\&quot;immediate\&quot;: false&#x60; only schedules price increases. Scheduling a price decrease is not supported; apply it with &#x60;\&quot;immediate\&quot;: true&#x60; instead. - To change a pending upgrade, send another request with &#x60;\&quot;immediate\&quot;: false&#x60; and the updated information. - Pausing a recurring payment does not cancel a pending upgrade. - To cancel a pending upgrade, send an &#x60;\&quot;immediate\&quot;: true&#x60; update containing the currently active (pre-upgrade) subscription information, without &#x60;package.id&#x60;. This restores the &#x60;Active&#x60; status and no additional charge is made. - &#x60;\&quot;immediate\&quot;: false&#x60; returns &#x60;400&#x60; for a recurring payment that is cancelled, expired or paused, or that has a pending billing frequency change. - A subscription that is still in its free trial, or that has an overdue payment, cannot be changed and returns &#x60;400&#x60;.  ### Changing the billing frequency Sending a &#x60;package.expiry_period&#x60; and &#x60;package.expiry_length&#x60; that differ from the current &#x60;interval&#x60; changes the billing frequency. The new price and frequency apply from the next renewal, and no charge is made now; &#x60;immediate&#x60; is ignored. Frequency changes return &#x60;400&#x60; while the recurring payment is cancelled, expired, overdue, paused, in a free trial, or has a pending upgrade or downgrade. While a frequency change is pending, an &#x60;\&quot;immediate\&quot;: true&#x60; change makes no pro-rata charge.  **This endpoint requires prior approval - please contact your account manager.**

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to fetch. | [default to null] |
| **updateSubscription\_request** | [**updateSubscription_request**](../Models/updateSubscription_request.md)|  | [optional] |

### Return type

[**RecurringPayment**](../Models/RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/problem+json

