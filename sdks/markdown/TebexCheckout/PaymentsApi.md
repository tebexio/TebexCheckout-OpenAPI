# PaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getPaymentById**](PaymentsApi.md#getPaymentById) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID |
| [**getPaymentInvoice**](PaymentsApi.md#getPaymentInvoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment |
| [**refundPaymentById**](PaymentsApi.md#refundPaymentById) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID |


<a name="getPaymentById"></a>
# **getPaymentById**
> Payment getPaymentById(txnId)

Fetch a payment by its transaction ID

    This will fetch the given payment associated with this transaction id. Single payment transaction IDs begin with &#x60;tbx-&#x60;.  Keep &#x60;?type&#x3D;txn_id&#x60; in the URL: without it, the ID is looked up as an internal numeric ID and a &#x60;tbx-&#x60; transaction ID returns &#x60;404&#x60;. Payments that belong to another project also return &#x60;404&#x60;.

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **txnId** | **String**| The payment reference to fetch. | [default to null] |

### Return type

[**Payment**](../Models/Payment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

<a name="getPaymentInvoice"></a>
# **getPaymentInvoice**
> File getPaymentInvoice(txnId)

Download the invoice for a payment

    Returns the invoice for the payment as a PDF file. Invoices are only available for payments where the customer entered their company and tax details at checkout (Checkout for Business); other payments return &#x60;404&#x60;.

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **txnId** | **String**| The transaction ID of the payment. | [default to null] |

### Return type

**File**

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/pdf, application/json

<a name="refundPaymentById"></a>
# **refundPaymentById**
> Payment refundPaymentById(txnId)

Refund a payment by its transaction ID

    This will refund the full amount of the given payment associated with this transaction id. Partial refunds are not supported. No request body is needed.  Many payment methods refund asynchronously, so the returned payment usually has the status &#x60;Refund Pending&#x60; (id 21) rather than &#x60;Refund&#x60;.

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **txnId** | **String**| The payment reference to refund. | [default to null] |

### Return type

[**Payment**](../Models/Payment.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json, application/problem+json

