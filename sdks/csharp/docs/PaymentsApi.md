# TebexCheckout.TebexCheckout.PaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**GetPaymentById**](PaymentsApi.md#getpaymentbyid) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID |
| [**GetPaymentInvoice**](PaymentsApi.md#getpaymentinvoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment |
| [**RefundPaymentById**](PaymentsApi.md#refundpaymentbyid) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID |

<a id="getpaymentbyid"></a>
# **GetPaymentById**
> Payment GetPaymentById (string txnId)

Fetch a payment by its transaction ID

This will fetch the given payment associated with this transaction id. Single payment transaction IDs begin with `tbx-`.  Keep `?type=txn_id` in the URL: without it, the ID is looked up as an internal numeric ID and a `tbx-` transaction ID returns `404`. Payments that belong to another project also return `404`.

### Example
```csharp
using System.Collections.Generic;
using System.Diagnostics;
using TebexCheckout.TebexCheckout;
using TebexCheckout.Client;
using TebexCheckout.Model;

namespace Example
{
    public class GetPaymentByIdExample
    {
        public static void Main()
        {
            Configuration config = new Configuration();
            config.BasePath = "https://checkout.tebex.io/api";
            // Configure HTTP basic authorization: tebex_checkout_auth_basic
            config.Username = "YOUR_USERNAME";
            config.Password = "YOUR_PASSWORD";

            var apiInstance = new PaymentsApi(config);
            var txnId = tbx-55fff4107740a1f40d844ff89607557f45bfafb3;  // string | The payment reference to fetch.

            try
            {
                // Fetch a payment by its transaction ID
                Payment result = apiInstance.GetPaymentById(txnId);
                Debug.WriteLine(result);
            }
            catch (ApiException  e)
            {
                Debug.Print("Exception when calling PaymentsApi.GetPaymentById: " + e.Message);
                Debug.Print("Status Code: " + e.ErrorCode);
                Debug.Print(e.StackTrace);
            }
        }
    }
}
```

#### Using the GetPaymentByIdWithHttpInfo variant
This returns an ApiResponse object which contains the response data, status code and headers.

```csharp
try
{
    // Fetch a payment by its transaction ID
    ApiResponse<Payment> response = apiInstance.GetPaymentByIdWithHttpInfo(txnId);
    Debug.Write("Status Code: " + response.StatusCode);
    Debug.Write("Response Headers: " + response.Headers);
    Debug.Write("Response Body: " + response.Data);
}
catch (ApiException e)
{
    Debug.Print("Exception when calling PaymentsApi.GetPaymentByIdWithHttpInfo: " + e.Message);
    Debug.Print("Status Code: " + e.ErrorCode);
    Debug.Print(e.StackTrace);
}
```

### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **txnId** | **string** | The payment reference to fetch. |  |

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

<a id="getpaymentinvoice"></a>
# **GetPaymentInvoice**
> System.IO.Stream GetPaymentInvoice (string txnId)

Download the invoice for a payment

Returns the invoice for the payment as a PDF file. Invoices are only available for payments where the customer entered their company and tax details at checkout (Checkout for Business); other payments return `404`.

### Example
```csharp
using System.Collections.Generic;
using System.Diagnostics;
using TebexCheckout.TebexCheckout;
using TebexCheckout.Client;
using TebexCheckout.Model;

namespace Example
{
    public class GetPaymentInvoiceExample
    {
        public static void Main()
        {
            Configuration config = new Configuration();
            config.BasePath = "https://checkout.tebex.io/api";
            // Configure HTTP basic authorization: tebex_checkout_auth_basic
            config.Username = "YOUR_USERNAME";
            config.Password = "YOUR_PASSWORD";

            var apiInstance = new PaymentsApi(config);
            var txnId = tbx-55fff4107740a1f40d844ff89607557f45bfafb3;  // string | The transaction ID of the payment.

            try
            {
                // Download the invoice for a payment
                System.IO.Stream result = apiInstance.GetPaymentInvoice(txnId);
                Debug.WriteLine(result);
            }
            catch (ApiException  e)
            {
                Debug.Print("Exception when calling PaymentsApi.GetPaymentInvoice: " + e.Message);
                Debug.Print("Status Code: " + e.ErrorCode);
                Debug.Print(e.StackTrace);
            }
        }
    }
}
```

#### Using the GetPaymentInvoiceWithHttpInfo variant
This returns an ApiResponse object which contains the response data, status code and headers.

```csharp
try
{
    // Download the invoice for a payment
    ApiResponse<System.IO.Stream> response = apiInstance.GetPaymentInvoiceWithHttpInfo(txnId);
    Debug.Write("Status Code: " + response.StatusCode);
    Debug.Write("Response Headers: " + response.Headers);
    Debug.Write("Response Body: " + response.Data);
}
catch (ApiException e)
{
    Debug.Print("Exception when calling PaymentsApi.GetPaymentInvoiceWithHttpInfo: " + e.Message);
    Debug.Print("Status Code: " + e.ErrorCode);
    Debug.Print(e.StackTrace);
}
```

### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **txnId** | **string** | The transaction ID of the payment. |  |

### Return type

**System.IO.Stream**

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

<a id="refundpaymentbyid"></a>
# **RefundPaymentById**
> Payment RefundPaymentById (string txnId)

Refund a payment by its transaction ID

This will refund the full amount of the given payment associated with this transaction id. Partial refunds are not supported. No request body is needed.  Many payment methods refund asynchronously, so the returned payment usually has the status `Refund Pending` (id 21) rather than `Refund`.

### Example
```csharp
using System.Collections.Generic;
using System.Diagnostics;
using TebexCheckout.TebexCheckout;
using TebexCheckout.Client;
using TebexCheckout.Model;

namespace Example
{
    public class RefundPaymentByIdExample
    {
        public static void Main()
        {
            Configuration config = new Configuration();
            config.BasePath = "https://checkout.tebex.io/api";
            // Configure HTTP basic authorization: tebex_checkout_auth_basic
            config.Username = "YOUR_USERNAME";
            config.Password = "YOUR_PASSWORD";

            var apiInstance = new PaymentsApi(config);
            var txnId = tbx-55fff4107740a1f40d844ff89607557f45bfafb3;  // string | The payment reference to refund.

            try
            {
                // Refund a payment by its transaction ID
                Payment result = apiInstance.RefundPaymentById(txnId);
                Debug.WriteLine(result);
            }
            catch (ApiException  e)
            {
                Debug.Print("Exception when calling PaymentsApi.RefundPaymentById: " + e.Message);
                Debug.Print("Status Code: " + e.ErrorCode);
                Debug.Print(e.StackTrace);
            }
        }
    }
}
```

#### Using the RefundPaymentByIdWithHttpInfo variant
This returns an ApiResponse object which contains the response data, status code and headers.

```csharp
try
{
    // Refund a payment by its transaction ID
    ApiResponse<Payment> response = apiInstance.RefundPaymentByIdWithHttpInfo(txnId);
    Debug.Write("Status Code: " + response.StatusCode);
    Debug.Write("Response Headers: " + response.Headers);
    Debug.Write("Response Body: " + response.Data);
}
catch (ApiException e)
{
    Debug.Print("Exception when calling PaymentsApi.RefundPaymentByIdWithHttpInfo: " + e.Message);
    Debug.Print("Status Code: " + e.ErrorCode);
    Debug.Print(e.StackTrace);
}
```

### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **txnId** | **string** | The payment reference to refund. |  |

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

