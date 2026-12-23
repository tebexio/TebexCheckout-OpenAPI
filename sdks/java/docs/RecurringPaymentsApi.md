# RecurringPaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**cancelRecurringPayment**](RecurringPaymentsApi.md#cancelRecurringPayment) | **DELETE** /recurring-payments/{reference} | Cancel a recurring payment |
| [**getRecurringPayment**](RecurringPaymentsApi.md#getRecurringPayment) | **GET** /recurring-payments/{reference} | Fetch a recurring payment (subscription) by its reference |
| [**updateRecurringPayment**](RecurringPaymentsApi.md#updateRecurringPayment) | **PUT** /recurring-payments/{reference}/status | Pause or reactivate a recurring payment |
| [**updateSubscription**](RecurringPaymentsApi.md#updateSubscription) | **PUT** /recurring-payments/{reference} | Update a subscription with a new product / amount to pay - replacing the existing product |


<a id="cancelRecurringPayment"></a>
# **cancelRecurringPayment**
> RecurringPayment cancelRecurringPayment(reference)

Cancel a recurring payment

This requests cancellation of the recurring payment for the reference provided. Recurring payment references start with &#x60;tbx-r-&#x60;.  The cancellation takes effect at the next renewal: &#x60;cancellation_requested_at&#x60; is set now, and the recurring payment keeps its current status (and the customer keeps access) until then. &#x60;cancelled_at&#x60; is set when it is actually cancelled.  A recurring payment that is not active (for example &#x60;Paused&#x60;, &#x60;Pending&#x60;, &#x60;Expired&#x60; or &#x60;Cancelled&#x60;) is returned unchanged with &#x60;200&#x60;.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.RecurringPaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    RecurringPaymentsApi apiInstance = new RecurringPaymentsApi(defaultClient);
    String reference = "tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The recurring payment reference to cancel.
    try {
      RecurringPayment result = apiInstance.cancelRecurringPayment(reference);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RecurringPaymentsApi#cancelRecurringPayment");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to cancel. | |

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
| **200** | Cancellation requested. The &#x60;RecurringPayment&#x60; is returned. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found, or it belongs to another project. |  -  |

<a id="getRecurringPayment"></a>
# **getRecurringPayment**
> RecurringPayment getRecurringPayment(reference)

Fetch a recurring payment (subscription) by its reference

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.RecurringPaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    RecurringPaymentsApi apiInstance = new RecurringPaymentsApi(defaultClient);
    String reference = "tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The recurring payment reference to fetch.
    try {
      RecurringPayment result = apiInstance.getRecurringPayment(reference);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RecurringPaymentsApi#getRecurringPayment");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to fetch. | |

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
| **200** | Successfully fetched recurring payment. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found, or it belongs to another project. |  -  |

<a id="updateRecurringPayment"></a>
# **updateRecurringPayment**
> RecurringPayment updateRecurringPayment(reference, updateRecurringPaymentRequest)

Pause or reactivate a recurring payment

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.RecurringPaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    RecurringPaymentsApi apiInstance = new RecurringPaymentsApi(defaultClient);
    String reference = "tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The recurring payment reference to update.
    UpdateRecurringPaymentRequest updateRecurringPaymentRequest = new UpdateRecurringPaymentRequest(); // UpdateRecurringPaymentRequest | 
    try {
      RecurringPayment result = apiInstance.updateRecurringPayment(reference, updateRecurringPaymentRequest);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RecurringPaymentsApi#updateRecurringPayment");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to update. | |
| **updateRecurringPaymentRequest** | [**UpdateRecurringPaymentRequest**](UpdateRecurringPaymentRequest.md)|  | [optional] |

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
| **200** | Successfully paused or reactivated a payment. The &#x60;RecurringPayment&#x60; is returned. |  -  |
| **400** | The recurring payment is already in the requested state (already active or already paused), or another change to it is in progress. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found, or it belongs to another project. |  -  |
| **422** | The request failed validation, for example &#x60;status&#x60; is not &#x60;Paused&#x60; or &#x60;Active&#x60;, or &#x60;paused_until&#x60; is not a date after today. &#x60;errors&#x60; lists the invalid fields. |  -  |

<a id="updateSubscription"></a>
# **updateSubscription**
> RecurringPayment updateSubscription(reference, updateSubscriptionRequest)

Update a subscription with a new product / amount to pay - replacing the existing product

If the new subscription amount is higher than the existing amount, a pro-rata charge will be made to cover the cost of the new price up until the next billing date.  ### Scheduling an upgrade Provide &#x60;\&quot;immediate\&quot;: false&#x60; to schedule the price change for the next renewal interval instead of applying it now. No charge is made at the time of the request: - The recurring payment&#39;s &#x60;status.description&#x60; becomes &#x60;Pending Upgrade&#x60;, and &#x60;amount&#x60; continues to show the current (pre-upgrade) price. - At the next renewal the customer is charged the new price, the status returns to &#x60;Active&#x60;, and &#x60;amount&#x60; shows the new price.  Things to be aware of: - &#x60;\&quot;immediate\&quot;: false&#x60; only schedules price increases. Scheduling a price decrease is not supported; apply it with &#x60;\&quot;immediate\&quot;: true&#x60; instead. - To change a pending upgrade, send another request with &#x60;\&quot;immediate\&quot;: false&#x60; and the updated information. - Pausing a recurring payment does not cancel a pending upgrade. - To cancel a pending upgrade, send an &#x60;\&quot;immediate\&quot;: true&#x60; update containing the currently active (pre-upgrade) subscription information, without &#x60;package.id&#x60;. This restores the &#x60;Active&#x60; status and no additional charge is made. - &#x60;\&quot;immediate\&quot;: false&#x60; returns &#x60;400&#x60; for a recurring payment that is cancelled, expired or paused, or that has a pending billing frequency change. - A subscription that is still in its free trial, or that has an overdue payment, cannot be changed and returns &#x60;400&#x60;.  ### Changing the billing frequency Sending a &#x60;package.expiry_period&#x60; and &#x60;package.expiry_length&#x60; that differ from the current &#x60;interval&#x60; changes the billing frequency. The new price and frequency apply from the next renewal, and no charge is made now; &#x60;immediate&#x60; is ignored. Frequency changes return &#x60;400&#x60; while the recurring payment is cancelled, expired, overdue, paused, in a free trial, or has a pending upgrade or downgrade. While a frequency change is pending, an &#x60;\&quot;immediate\&quot;: true&#x60; change makes no pro-rata charge.  **This endpoint requires prior approval - please contact your account manager.**

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.RecurringPaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    RecurringPaymentsApi apiInstance = new RecurringPaymentsApi(defaultClient);
    String reference = "tbx-r-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The recurring payment reference to fetch.
    UpdateSubscriptionRequest updateSubscriptionRequest = new UpdateSubscriptionRequest(); // UpdateSubscriptionRequest | 
    try {
      RecurringPayment result = apiInstance.updateSubscription(reference, updateSubscriptionRequest);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RecurringPaymentsApi#updateSubscription");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **reference** | **String**| The recurring payment reference to fetch. | |
| **updateSubscriptionRequest** | [**UpdateSubscriptionRequest**](UpdateSubscriptionRequest.md)|  | [optional] |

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
| **200** | Successfully updated subscription. The updated &#x60;RecurringPayment&#x60; is returned. |  -  |
| **400** | The subscription was not changed. Common &#x60;detail&#x60; values include: - the subscription is still in its free trial, or has an overdue payment; - &#x60;This subscription is already on this package.&#x60;; - the package failed validation (&#x60;Invalid product provided&#x60;), or &#x60;package.regional_currency_code&#x60; is not a known currency; - the status does not allow scheduling a package change (&#x60;immediate: false&#x60;) or a frequency change; - &#x60;A package id is required to schedule a downgrade&#x60;: &#x60;immediate: false&#x60; was sent with a price that is not higher than the current one; - the new price could not be charged to the customer&#39;s payment method; - another change to this subscription is in progress. Try again later. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent (&#x60;PlainErrorResponse&#x60;), or the Checkout API is not enabled on your project (&#x60;ErrorResponse&#x60; titled &#x60;Invalid Permissions&#x60;). |  -  |
| **404** | Not found, or it belongs to another project. |  -  |

