# PaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getPaymentById**](PaymentsApi.md#getPaymentById) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID |
| [**getPaymentInvoice**](PaymentsApi.md#getPaymentInvoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment |
| [**refundPaymentById**](PaymentsApi.md#refundPaymentById) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID |


<a id="getPaymentById"></a>
# **getPaymentById**
> Payment getPaymentById(txnId)

Fetch a payment by its transaction ID

This will fetch the given payment associated with this transaction id. Single payment transaction IDs begin with &#x60;tbx-&#x60;.  Keep &#x60;?type&#x3D;txn_id&#x60; in the URL: without it, the ID is looked up as an internal numeric ID and a &#x60;tbx-&#x60; transaction ID returns &#x60;404&#x60;. Payments that belong to another project also return &#x60;404&#x60;.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.PaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    PaymentsApi apiInstance = new PaymentsApi(defaultClient);
    String txnId = "tbx-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The payment reference to fetch.
    try {
      Payment result = apiInstance.getPaymentById(txnId);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling PaymentsApi#getPaymentById");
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
| **txnId** | **String**| The payment reference to fetch. | |

### Return type

[**Payment**](Payment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Payment fetched successfully. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found, or it belongs to another project. |  -  |

<a id="getPaymentInvoice"></a>
# **getPaymentInvoice**
> File getPaymentInvoice(txnId)

Download the invoice for a payment

Returns the invoice for the payment as a PDF file. Invoices are only available for payments where the customer entered their company and tax details at checkout (Checkout for Business); other payments return &#x60;404&#x60;.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.PaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    PaymentsApi apiInstance = new PaymentsApi(defaultClient);
    String txnId = "tbx-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The transaction ID of the payment.
    try {
      File result = apiInstance.getPaymentInvoice(txnId);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling PaymentsApi#getPaymentInvoice");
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
| **txnId** | **String**| The transaction ID of the payment. | |

### Return type

[**File**](File.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The invoice PDF, sent as an attachment named &#x60;{txnId}.pdf&#x60;. |  -  |
| **400** | The payment belongs to another project. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Payment not found, or the payment has no company and tax details to invoice. |  -  |

<a id="refundPaymentById"></a>
# **refundPaymentById**
> Payment refundPaymentById(txnId)

Refund a payment by its transaction ID

This will refund the full amount of the given payment associated with this transaction id. Partial refunds are not supported. No request body is needed.  Many payment methods refund asynchronously, so the returned payment usually has the status &#x60;Refund Pending&#x60; (id 21) rather than &#x60;Refund&#x60;.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.PaymentsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    PaymentsApi apiInstance = new PaymentsApi(defaultClient);
    String txnId = "tbx-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The payment reference to refund.
    try {
      Payment result = apiInstance.refundPaymentById(txnId);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling PaymentsApi#refundPaymentById");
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
| **txnId** | **String**| The payment reference to refund. | |

### Return type

[**Payment**](Payment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The refund was started. The payment details are returned. |  -  |
| **400** | The refund could not be started with the payment provider. Contact Tebex support. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found, or it belongs to another project. |  -  |
| **422** | The payment cannot be refunded. - If the payment&#39;s &#x60;status&#x60; is not &#x60;Complete&#x60;, a &#x60;PlainErrorResponse&#x60; is returned with an &#x60;error&#x60; message. - Otherwise an &#x60;ErrorResponse&#x60; titled &#x60;The refund could not be processed&#x60; is returned, and its &#x60;detail&#x60; gives the reason. For example: the payment is older than 6 months, it was already partially refunded, it was made before the most recent project transfer, its payment method cannot be refunded, or your Tebex wallet is missing, restricted, or does not have enough withdrawable funds. |  -  |

