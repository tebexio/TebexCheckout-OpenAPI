# TebexCheckout.RecurringPaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_recurring_payment**](RecurringPaymentsApi.md#cancel_recurring_payment) | **DELETE** /recurring-payments/{reference} | Cancel a recurring payment
[**get_recurring_payment**](RecurringPaymentsApi.md#get_recurring_payment) | **GET** /recurring-payments/{reference} | Fetch a recurring payment (subscription) by its reference
[**update_recurring_payment**](RecurringPaymentsApi.md#update_recurring_payment) | **PUT** /recurring-payments/{reference}/status | Pause or reactivate a recurring payment
[**update_subscription**](RecurringPaymentsApi.md#update_subscription) | **PUT** /recurring-payments/{reference} | Update a subscription with a new product / amount to pay - replacing the existing product


# **cancel_recurring_payment**
> RecurringPayment cancel_recurring_payment(reference)

Cancel a recurring payment

This requests cancellation of the recurring payment for the reference provided. Recurring payment references start with `tbx-r-`.  The cancellation takes effect at the next renewal: `cancellation_requested_at` is set now, and the recurring payment keeps its current status (and the customer keeps access) until then. `cancelled_at` is set when it is actually cancelled.  A recurring payment that is not active (for example `Paused`, `Pending`, `Expired` or `Cancelled`) is returned unchanged with `200`.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.recurring_payment import RecurringPayment
from TebexCheckout.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://checkout.tebex.io/api
# See configuration.py for a list of all supported configuration parameters.
configuration = TebexCheckout.Configuration(
    host = "https://checkout.tebex.io/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: tebex_checkout_auth_basic
configuration = TebexCheckout.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
with TebexCheckout.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = TebexCheckout.RecurringPaymentsApi(api_client)
    reference = 'tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The recurring payment reference to cancel.

    try:
        # Cancel a recurring payment
        api_response = api_instance.cancel_recurring_payment(reference)
        print("The response of RecurringPaymentsApi->cancel_recurring_payment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecurringPaymentsApi->cancel_recurring_payment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reference** | **str**| The recurring payment reference to cancel. | 

### Return type

[**RecurringPayment**](RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Cancellation requested. The &#x60;RecurringPayment&#x60; is returned. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found, or it belongs to another project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_recurring_payment**
> RecurringPayment get_recurring_payment(reference)

Fetch a recurring payment (subscription) by its reference

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.recurring_payment import RecurringPayment
from TebexCheckout.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://checkout.tebex.io/api
# See configuration.py for a list of all supported configuration parameters.
configuration = TebexCheckout.Configuration(
    host = "https://checkout.tebex.io/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: tebex_checkout_auth_basic
configuration = TebexCheckout.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
with TebexCheckout.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = TebexCheckout.RecurringPaymentsApi(api_client)
    reference = 'tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The recurring payment reference to fetch.

    try:
        # Fetch a recurring payment (subscription) by its reference
        api_response = api_instance.get_recurring_payment(reference)
        print("The response of RecurringPaymentsApi->get_recurring_payment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecurringPaymentsApi->get_recurring_payment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reference** | **str**| The recurring payment reference to fetch. | 

### Return type

[**RecurringPayment**](RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully fetched recurring payment. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found, or it belongs to another project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_recurring_payment**
> RecurringPayment update_recurring_payment(reference, update_recurring_payment_request=update_recurring_payment_request)

Pause or reactivate a recurring payment

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.recurring_payment import RecurringPayment
from TebexCheckout.models.update_recurring_payment_request import UpdateRecurringPaymentRequest
from TebexCheckout.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://checkout.tebex.io/api
# See configuration.py for a list of all supported configuration parameters.
configuration = TebexCheckout.Configuration(
    host = "https://checkout.tebex.io/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: tebex_checkout_auth_basic
configuration = TebexCheckout.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
with TebexCheckout.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = TebexCheckout.RecurringPaymentsApi(api_client)
    reference = 'tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The recurring payment reference to update.
    update_recurring_payment_request = TebexCheckout.UpdateRecurringPaymentRequest() # UpdateRecurringPaymentRequest |  (optional)

    try:
        # Pause or reactivate a recurring payment
        api_response = api_instance.update_recurring_payment(reference, update_recurring_payment_request=update_recurring_payment_request)
        print("The response of RecurringPaymentsApi->update_recurring_payment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecurringPaymentsApi->update_recurring_payment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reference** | **str**| The recurring payment reference to update. | 
 **update_recurring_payment_request** | [**UpdateRecurringPaymentRequest**](UpdateRecurringPaymentRequest.md)|  | [optional] 

### Return type

[**RecurringPayment**](RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully paused or reactivated a payment. The &#x60;RecurringPayment&#x60; is returned. |  -  |
**400** | The recurring payment is already in the requested state (already active or already paused), or another change to it is in progress. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found, or it belongs to another project. |  -  |
**422** | The request failed validation, for example &#x60;status&#x60; is not &#x60;Paused&#x60; or &#x60;Active&#x60;, or &#x60;paused_until&#x60; is not a date after today. &#x60;errors&#x60; lists the invalid fields. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_subscription**
> RecurringPayment update_subscription(reference, update_subscription_request=update_subscription_request)

Update a subscription with a new product / amount to pay - replacing the existing product

If the new subscription amount is higher than the existing amount, a pro-rata charge will be made to cover the cost of the new price up until the next billing date.  ### Scheduling an upgrade Provide `\"immediate\": false` to schedule the price change for the next renewal interval instead of applying it now. No charge is made at the time of the request: - The recurring payment's `status.description` becomes `Pending Upgrade`, and `amount` continues to show the current (pre-upgrade) price. - At the next renewal the customer is charged the new price, the status returns to `Active`, and `amount` shows the new price.  Things to be aware of: - `\"immediate\": false` only schedules price increases. Scheduling a price decrease is not supported; apply it with `\"immediate\": true` instead. - To change a pending upgrade, send another request with `\"immediate\": false` and the updated information. - Pausing a recurring payment does not cancel a pending upgrade. - To cancel a pending upgrade, send an `\"immediate\": true` update containing the currently active (pre-upgrade) subscription information, without `package.id`. This restores the `Active` status and no additional charge is made. - `\"immediate\": false` returns `400` for a recurring payment that is cancelled, expired or paused, or that has a pending billing frequency change. - A subscription that is still in its free trial, or that has an overdue payment, cannot be changed and returns `400`.  ### Changing the billing frequency Sending a `package.expiry_period` and `package.expiry_length` that differ from the current `interval` changes the billing frequency. The new price and frequency apply from the next renewal, and no charge is made now; `immediate` is ignored. Frequency changes return `400` while the recurring payment is cancelled, expired, overdue, paused, in a free trial, or has a pending upgrade or downgrade. While a frequency change is pending, an `\"immediate\": true` change makes no pro-rata charge.  **This endpoint requires prior approval - please contact your account manager.**

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.recurring_payment import RecurringPayment
from TebexCheckout.models.update_subscription_request import UpdateSubscriptionRequest
from TebexCheckout.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://checkout.tebex.io/api
# See configuration.py for a list of all supported configuration parameters.
configuration = TebexCheckout.Configuration(
    host = "https://checkout.tebex.io/api"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure HTTP basic authorization: tebex_checkout_auth_basic
configuration = TebexCheckout.Configuration(
    username = os.environ["USERNAME"],
    password = os.environ["PASSWORD"]
)

# Enter a context with an instance of the API client
with TebexCheckout.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = TebexCheckout.RecurringPaymentsApi(api_client)
    reference = 'tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The recurring payment reference to fetch.
    update_subscription_request = TebexCheckout.UpdateSubscriptionRequest() # UpdateSubscriptionRequest |  (optional)

    try:
        # Update a subscription with a new product / amount to pay - replacing the existing product
        api_response = api_instance.update_subscription(reference, update_subscription_request=update_subscription_request)
        print("The response of RecurringPaymentsApi->update_subscription:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecurringPaymentsApi->update_subscription: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **reference** | **str**| The recurring payment reference to fetch. | 
 **update_subscription_request** | [**UpdateSubscriptionRequest**](UpdateSubscriptionRequest.md)|  | [optional] 

### Return type

[**RecurringPayment**](RecurringPayment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully updated subscription. The updated &#x60;RecurringPayment&#x60; is returned. |  -  |
**400** | The subscription was not changed. Common &#x60;detail&#x60; values include: - the subscription is still in its free trial, or has an overdue payment; - &#x60;This subscription is already on this package.&#x60;; - the package failed validation (&#x60;Invalid product provided&#x60;), or &#x60;package.regional_currency_code&#x60; is not a known currency; - the status does not allow scheduling a package change (&#x60;immediate: false&#x60;) or a frequency change; - &#x60;A package id is required to schedule a downgrade&#x60;: &#x60;immediate: false&#x60; was sent with a price that is not higher than the current one; - the new price could not be charged to the customer&#39;s payment method; - another change to this subscription is in progress. Try again later. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent (&#x60;PlainErrorResponse&#x60;), or the Checkout API is not enabled on your project (&#x60;ErrorResponse&#x60; titled &#x60;Invalid Permissions&#x60;). |  -  |
**404** | Not found, or it belongs to another project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

