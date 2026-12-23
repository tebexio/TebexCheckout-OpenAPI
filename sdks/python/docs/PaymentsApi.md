# TebexCheckout.PaymentsApi

All URIs are relative to *https://checkout.tebex.io/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_payment_by_id**](PaymentsApi.md#get_payment_by_id) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID
[**get_payment_invoice**](PaymentsApi.md#get_payment_invoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment
[**refund_payment_by_id**](PaymentsApi.md#refund_payment_by_id) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID


# **get_payment_by_id**
> Payment get_payment_by_id(txn_id)

Fetch a payment by its transaction ID

This will fetch the given payment associated with this transaction id. Single payment transaction IDs begin with `tbx-`.  Keep `?type=txn_id` in the URL: without it, the ID is looked up as an internal numeric ID and a `tbx-` transaction ID returns `404`. Payments that belong to another project also return `404`.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.payment import Payment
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
    api_instance = TebexCheckout.PaymentsApi(api_client)
    txn_id = 'tbx-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The payment reference to fetch.

    try:
        # Fetch a payment by its transaction ID
        api_response = api_instance.get_payment_by_id(txn_id)
        print("The response of PaymentsApi->get_payment_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PaymentsApi->get_payment_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **txn_id** | **str**| The payment reference to fetch. | 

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
**200** | Payment fetched successfully. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found, or it belongs to another project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_payment_invoice**
> bytearray get_payment_invoice(txn_id)

Download the invoice for a payment

Returns the invoice for the payment as a PDF file. Invoices are only available for payments where the customer entered their company and tax details at checkout (Checkout for Business); other payments return `404`.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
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
    api_instance = TebexCheckout.PaymentsApi(api_client)
    txn_id = 'tbx-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The transaction ID of the payment.

    try:
        # Download the invoice for a payment
        api_response = api_instance.get_payment_invoice(txn_id)
        print("The response of PaymentsApi->get_payment_invoice:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PaymentsApi->get_payment_invoice: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **txn_id** | **str**| The transaction ID of the payment. | 

### Return type

**bytearray**

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The invoice PDF, sent as an attachment named &#x60;{txnId}.pdf&#x60;. |  -  |
**400** | The payment belongs to another project. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Payment not found, or the payment has no company and tax details to invoice. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **refund_payment_by_id**
> Payment refund_payment_by_id(txn_id)

Refund a payment by its transaction ID

This will refund the full amount of the given payment associated with this transaction id. Partial refunds are not supported. No request body is needed.  Many payment methods refund asynchronously, so the returned payment usually has the status `Refund Pending` (id 21) rather than `Refund`.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.payment import Payment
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
    api_instance = TebexCheckout.PaymentsApi(api_client)
    txn_id = 'tbx-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The payment reference to refund.

    try:
        # Refund a payment by its transaction ID
        api_response = api_instance.refund_payment_by_id(txn_id)
        print("The response of PaymentsApi->refund_payment_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PaymentsApi->refund_payment_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **txn_id** | **str**| The payment reference to refund. | 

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
**200** | The refund was started. The payment details are returned. |  -  |
**400** | The refund could not be started with the payment provider. Contact Tebex support. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found, or it belongs to another project. |  -  |
**422** | The payment cannot be refunded. - If the payment&#39;s &#x60;status&#x60; is not &#x60;Complete&#x60;, a &#x60;PlainErrorResponse&#x60; is returned with an &#x60;error&#x60; message. - Otherwise an &#x60;ErrorResponse&#x60; titled &#x60;The refund could not be processed&#x60; is returned, and its &#x60;detail&#x60; gives the reason. For example: the payment is older than 6 months, it was already partially refunded, it was made before the most recent project transfer, its payment method cannot be refunded, or your Tebex wallet is missing, restricted, or does not have enough withdrawable funds. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

