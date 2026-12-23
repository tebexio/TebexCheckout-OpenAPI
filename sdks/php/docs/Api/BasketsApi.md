# TebexCheckout\BasketsApi

All URIs are relative to https://checkout.tebex.io/api, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**addPackage()**](BasketsApi.md#addPackage) | **POST** /baskets/{ident}/packages | Add a package to the basket |
| [**addSaleToBasket()**](BasketsApi.md#addSaleToBasket) | **POST** /baskets/{ident}/sales | Add a sale to the basket |
| [**createBasket()**](BasketsApi.md#createBasket) | **POST** /baskets | Create a basket that can be used to pay for items |
| [**getBasketById()**](BasketsApi.md#getBasketById) | **GET** /baskets/{ident} | Fetch a basket by its identifier |
| [**removeRowFromBasket()**](BasketsApi.md#removeRowFromBasket) | **DELETE** /baskets/{ident}/packages/{rows.id} | Remove a row from the basket |
| [**updateBasket()**](BasketsApi.md#updateBasket) | **PUT** /baskets/{ident} | Update a basket&#39;s details, including expiry date. |


## `addPackage()`

```php
addPackage($ident, $add_package_request): \TebexCheckout\Model\Basket
```

Add a package to the basket

This adds a package (an object describing the product) to the basket `{ident}`. Each request adds exactly **one** package.  A basket can hold both one-time (`single`) and `subscription` packages. To build a mixed basket, call this endpoint once per package against the same basket, for example one request with the one-time package and a second request with the subscription package. Two packages cannot be sent in the same request.  For a subscription, set `package.type` to `subscription` and provide `package.expiry_period` and `package.expiry_length`. When the basket is paid, each subscription package creates its own recurring payment (`tbx-r-` reference). One-time packages in the same basket are charged once. By default, a basket containing a subscription can only be paid with payment methods that support recurring billing.  On projects that identify customers, each package needs a username: send `targetUsername`, or set `username` on the basket first. Otherwise the request returns `400` \"Username not provided\". The basket's `username` is still required before the customer can pay.  **This endpoint requires prior approval. Please contact your account manager.**

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ident = 1a-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The basket identifier.
$add_package_request = new \TebexCheckout\Model\AddPackageRequest(); // \TebexCheckout\Model\AddPackageRequest

try {
    $result = $apiInstance->addPackage($ident, $add_package_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->addPackage: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ident** | **string**| The basket identifier. | |
| **add_package_request** | [**\TebexCheckout\Model\AddPackageRequest**](../Model/AddPackageRequest.md)|  | [optional] |

### Return type

[**\TebexCheckout\Model\Basket**](../Model/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `application/problem+json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `addSaleToBasket()`

```php
addSaleToBasket($ident, $sale): \TebexCheckout\Model\Basket
```

Add a sale to the basket

Adds a `Sale` to the basket with `{ident}`. **Sales cannot be applied to baskets with `revenue_share` set.**  A basket has at most one sale added through the API: adding a sale replaces the one already added. Sales configured on your project still apply as well. The sale applies to every row in the basket. An `amount` discount is taken from each item and never takes an item below zero.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ident = 1a-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The basket identifier.
$sale = new \TebexCheckout\Model\Sale(); // \TebexCheckout\Model\Sale | Provide a `Sale` as an object to apply it to the basket.

try {
    $result = $apiInstance->addSaleToBasket($ident, $sale);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->addSaleToBasket: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ident** | **string**| The basket identifier. | |
| **sale** | [**\TebexCheckout\Model\Sale**](../Model/Sale.md)| Provide a &#x60;Sale&#x60; as an object to apply it to the basket. | [optional] |

### Return type

[**\TebexCheckout\Model\Basket**](../Model/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `application/problem+json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `createBasket()`

```php
createBasket($create_basket_request): \TebexCheckout\Model\Basket
```

Create a basket that can be used to pay for items

This will create and return a `Basket` that can be paid for by redirecting the user to `links.checkout`

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$create_basket_request = new \TebexCheckout\Model\CreateBasketRequest(); // \TebexCheckout\Model\CreateBasketRequest | Create a basket, returning the full basket object and payment link.

try {
    $result = $apiInstance->createBasket($create_basket_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->createBasket: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **create_basket_request** | [**\TebexCheckout\Model\CreateBasketRequest**](../Model/CreateBasketRequest.md)| Create a basket, returning the full basket object and payment link. | [optional] |

### Return type

[**\TebexCheckout\Model\Basket**](../Model/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`, `application/problem+json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getBasketById()`

```php
getBasketById($ident): \TebexCheckout\Model\Basket
```

Fetch a basket by its identifier

Gets the basket associated with the provided identifier.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ident = 1a-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The basket identifier.

try {
    $result = $apiInstance->getBasketById($ident);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->getBasketById: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ident** | **string**| The basket identifier. | |

### Return type

[**\TebexCheckout\Model\Basket**](../Model/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `removeRowFromBasket()`

```php
removeRowFromBasket($ident, $rows_id)
```

Remove a row from the basket

This will remove the given `{rows.id}` from the basket `{ident}`. Rows for packages that require the removed package are removed too. The basket must be re-fetched after running to receive updated totals.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ident = 1a-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The basket identifier.
$rows_id = 1; // int | The `id` of the `basket.rows` row to remove.

try {
    $apiInstance->removeRowFromBasket($ident, $rows_id);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->removeRowFromBasket: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ident** | **string**| The basket identifier. | |
| **rows_id** | **int**| The &#x60;id&#x60; of the &#x60;basket.rows&#x60; row to remove. | |

### Return type

void (empty response body)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `updateBasket()`

```php
updateBasket($ident, $update_basket_request): \TebexCheckout\Model\Basket
```

Update a basket's details, including expiry date.

This will update the customer's details on the basket. Only the fields you send are changed. If the customer is already logged in and a new email is provided, they will be logged out.  The basket must belong to the authenticated project.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure HTTP basic authorization: tebex_checkout_auth_basic
$config = TebexCheckout\Configuration::getDefaultConfiguration()
              ->setUsername('YOUR_USERNAME')
              ->setPassword('YOUR_PASSWORD');


$apiInstance = new TebexCheckout\Api\BasketsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$ident = 1a-55fff4107740a1f40d844ff89607557f45bfafb3; // string | The basket identifier.
$update_basket_request = new \TebexCheckout\Model\UpdateBasketRequest(); // \TebexCheckout\Model\UpdateBasketRequest | The parameters of the basket you wish to update.

try {
    $result = $apiInstance->updateBasket($ident, $update_basket_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling BasketsApi->updateBasket: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **ident** | **string**| The basket identifier. | |
| **update_basket_request** | [**\TebexCheckout\Model\UpdateBasketRequest**](../Model/UpdateBasketRequest.md)| The parameters of the basket you wish to update. | [optional] |

### Return type

[**\TebexCheckout\Model\Basket**](../Model/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
