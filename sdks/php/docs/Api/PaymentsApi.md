# TebexCheckout\PaymentsApi

All URIs are relative to https://checkout.tebex.io/api, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**getPaymentById()**](PaymentsApi.md#getPaymentById) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID |
| [**getPaymentInvoice()**](PaymentsApi.md#getPaymentInvoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment |
| [**refundPaymentById()**](PaymentsApi.md#refundPaymentById) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID |


## `getPaymentById()`

```php
getPaymentById($txn_id): \TebexCheckout\Model\Payment
```

Fetch a payment by its transaction ID

This will fetch the given payment associated with this transaction id. Single payment transaction IDs begin with `tbx-`.  Keep `?type=txn_id` in the URL: without it, the ID is looked up as an internal numeric ID and a `tbx-` transaction ID returns `404`. Payments that belong to another project also return `404`.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\PaymentsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$txn_id = tbx-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The payment reference to fetch.

try {
    $result = $apiInstance->getPaymentById($txn_id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling PaymentsApi->getPaymentById: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **txn_id** | **string**| The payment reference to fetch. | |

### Return type

[**\TebexCheckout\Model\Payment**](../Model/Payment.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getPaymentInvoice()`

```php
getPaymentInvoice($txn_id): \SplFileObject
```

Download the invoice for a payment

Returns the invoice for the payment as a PDF file. Invoices are only available for payments where the customer entered their company and tax details at checkout (Checkout for Business); other payments return `404`.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\PaymentsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$txn_id = tbx-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The transaction ID of the payment.

try {
    $result = $apiInstance->getPaymentInvoice($txn_id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling PaymentsApi->getPaymentInvoice: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **txn_id** | **string**| The transaction ID of the payment. | |

### Return type

**\SplFileObject**

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/pdf`, `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `refundPaymentById()`

```php
refundPaymentById($txn_id): \TebexCheckout\Model\Payment
```

Refund a payment by its transaction ID

This will refund the full amount of the given payment associated with this transaction id. Partial refunds are not supported. No request body is needed.  Many payment methods refund asynchronously, so the returned payment usually has the status `Refund Pending` (id 21) rather than `Refund`.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\PaymentsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$txn_id = tbx-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The payment reference to refund.

try {
    $result = $apiInstance->refundPaymentById($txn_id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling PaymentsApi->refundPaymentById: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **txn_id** | **string**| The payment reference to refund. | |

### Return type

[**\TebexCheckout\Model\Payment**](../Model/Payment.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`, `application/problem+json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
