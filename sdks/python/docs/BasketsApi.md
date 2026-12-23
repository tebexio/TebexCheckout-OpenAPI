# TebexCheckout.BasketsApi

All URIs are relative to *https://checkout.tebex.io/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_package**](BasketsApi.md#add_package) | **POST** /baskets/{ident}/packages | Add a package to the basket
[**add_sale_to_basket**](BasketsApi.md#add_sale_to_basket) | **POST** /baskets/{ident}/sales | Add a sale to the basket
[**create_basket**](BasketsApi.md#create_basket) | **POST** /baskets | Create a basket that can be used to pay for items
[**get_basket_by_id**](BasketsApi.md#get_basket_by_id) | **GET** /baskets/{ident} | Fetch a basket by its identifier
[**remove_row_from_basket**](BasketsApi.md#remove_row_from_basket) | **DELETE** /baskets/{ident}/packages/{rows.id} | Remove a row from the basket
[**update_basket**](BasketsApi.md#update_basket) | **PUT** /baskets/{ident} | Update a basket&#39;s details, including expiry date.


# **add_package**
> Basket add_package(ident, add_package_request=add_package_request)

Add a package to the basket

This adds a package (an object describing the product) to the basket `{ident}`. Each request adds exactly **one** package.  A basket can hold both one-time (`single`) and `subscription` packages. To build a mixed basket, call this endpoint once per package against the same basket, for example one request with the one-time package and a second request with the subscription package. Two packages cannot be sent in the same request.  For a subscription, set `package.type` to `subscription` and provide `package.expiry_period` and `package.expiry_length`. When the basket is paid, each subscription package creates its own recurring payment (`tbx-r-` reference). One-time packages in the same basket are charged once. By default, a basket containing a subscription can only be paid with payment methods that support recurring billing.  On projects that identify customers, each package needs a username: send `targetUsername`, or set `username` on the basket first. Otherwise the request returns `400` \"Username not provided\". The basket's `username` is still required before the customer can pay.  **This endpoint requires prior approval. Please contact your account manager.**

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.add_package_request import AddPackageRequest
from TebexCheckout.models.basket import Basket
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
    api_instance = TebexCheckout.BasketsApi(api_client)
    ident = '1a-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The basket identifier.
    add_package_request = TebexCheckout.AddPackageRequest() # AddPackageRequest |  (optional)

    try:
        # Add a package to the basket
        api_response = api_instance.add_package(ident, add_package_request=add_package_request)
        print("The response of BasketsApi->add_package:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BasketsApi->add_package: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ident** | **str**| The basket identifier. | 
 **add_package_request** | [**AddPackageRequest**](AddPackageRequest.md)|  | [optional] 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Package is successfully added to the basket, and basket is returned. |  -  |
**400** | The package could not be added. The &#x60;ErrorResponse&#x60; &#x60;title&#x60; is one of: - &#x60;Invalid product provided&#x60;: the package failed validation (for example a missing &#x60;name&#x60;, or a &#x60;price&#x60; or &#x60;expiry_length&#x60; out of range). - &#x60;The product isn&#39;t purchasable&#x60;: for example no username was provided, the quantity is not allowed, or the &#x60;trial_days&#x60; request is invalid. - &#x60;One of the options provided is invalid&#x60; - &#x60;The revenue share is invalid&#x60; - &#x60;Duplicate package&#x60;: the basket already holds this &#x60;package.id&#x60;.  A &#x60;PlainErrorResponse&#x60; is returned when the basket is being changed by another request. Try again. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | The Checkout API is not enabled on your project. |  -  |
**404** | Not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **add_sale_to_basket**
> Basket add_sale_to_basket(ident, sale=sale)

Add a sale to the basket

Adds a `Sale` to the basket with `{ident}`. **Sales cannot be applied to baskets with `revenue_share` set.**  A basket has at most one sale added through the API: adding a sale replaces the one already added. Sales configured on your project still apply as well. The sale applies to every row in the basket. An `amount` discount is taken from each item and never takes an item below zero.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.basket import Basket
from TebexCheckout.models.sale import Sale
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
    api_instance = TebexCheckout.BasketsApi(api_client)
    ident = '1a-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The basket identifier.
    sale = TebexCheckout.Sale() # Sale | Provide a `Sale` as an object to apply it to the basket. (optional)

    try:
        # Add a sale to the basket
        api_response = api_instance.add_sale_to_basket(ident, sale=sale)
        print("The response of BasketsApi->add_sale_to_basket:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BasketsApi->add_sale_to_basket: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ident** | **str**| The basket identifier. | 
 **sale** | [**Sale**](Sale.md)| Provide a &#x60;Sale&#x60; as an object to apply it to the basket. | [optional] 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully adds sale to basket. |  -  |
**400** | The &#x60;Sale&#x60; failed validation, or the basket has &#x60;revenue_share&#x60; set and cannot accept sales. &#x60;field_details&#x60; names the field. |  -  |
**401** | The credentials are invalid, or the basket belongs to another project. |  -  |
**403** | No credentials were sent. |  -  |
**404** | Not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_basket**
> Basket create_basket(create_basket_request=create_basket_request)

Create a basket that can be used to pay for items

This will create and return a `Basket` that can be paid for by redirecting the user to `links.checkout`

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.basket import Basket
from TebexCheckout.models.create_basket_request import CreateBasketRequest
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
    api_instance = TebexCheckout.BasketsApi(api_client)
    create_basket_request = TebexCheckout.CreateBasketRequest() # CreateBasketRequest | Create a basket, returning the full basket object and payment link. (optional)

    try:
        # Create a basket that can be used to pay for items
        api_response = api_instance.create_basket(create_basket_request=create_basket_request)
        print("The response of BasketsApi->create_basket:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BasketsApi->create_basket: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_basket_request** | [**CreateBasketRequest**](CreateBasketRequest.md)| Create a basket, returning the full basket object and payment link. | [optional] 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Basket created successfully |  -  |
**400** | A field failed validation (for example an unknown &#x60;creator_code&#x60;, an invalid URL or email, or an &#x60;expires_at&#x60; in the past), or the request was sent without credentials (&#x60;Account not found&#x60;). |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | The Checkout API is not enabled on your project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_basket_by_id**
> Basket get_basket_by_id(ident)

Fetch a basket by its identifier

Gets the basket associated with the provided identifier.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.basket import Basket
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
    api_instance = TebexCheckout.BasketsApi(api_client)
    ident = '1a-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The basket identifier.

    try:
        # Fetch a basket by its identifier
        api_response = api_instance.get_basket_by_id(ident)
        print("The response of BasketsApi->get_basket_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BasketsApi->get_basket_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ident** | **str**| The basket identifier. | 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response returns the basket.  The &#x60;links.payment&#x60; property is only returned when the basket has a payment with a final status such as **Complete**, **Refund** or **Chargeback**. A payment that is still pending or processing, or whose refund is still pending (&#x60;Refund Pending&#x60;), does not count.  The &#x60;links.checkout&#x60; property is returned otherwise, and is the URL to send the customer to in order to complete payment. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**404** | Not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **remove_row_from_basket**
> remove_row_from_basket(ident, rows_id)

Remove a row from the basket

This will remove the given `{rows.id}` from the basket `{ident}`. Rows for packages that require the removed package are removed too. The basket must be re-fetched after running to receive updated totals.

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
    api_instance = TebexCheckout.BasketsApi(api_client)
    ident = '1a-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The basket identifier.
    rows_id = 1 # int | The `id` of the `basket.rows` row to remove.

    try:
        # Remove a row from the basket
        api_instance.remove_row_from_basket(ident, rows_id)
    except Exception as e:
        print("Exception when calling BasketsApi->remove_row_from_basket: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ident** | **str**| The basket identifier. | 
 **rows_id** | **int**| The &#x60;id&#x60; of the &#x60;basket.rows&#x60; row to remove. | 

### Return type

void (empty response body)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Successfully deleted a row from the basket. The response has no body. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**404** | Not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_basket**
> Basket update_basket(ident, update_basket_request=update_basket_request)

Update a basket's details, including expiry date.

This will update the customer's details on the basket. Only the fields you send are changed. If the customer is already logged in and a new email is provided, they will be logged out.  The basket must belong to the authenticated project.

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.basket import Basket
from TebexCheckout.models.update_basket_request import UpdateBasketRequest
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
    api_instance = TebexCheckout.BasketsApi(api_client)
    ident = '1a-55fff4107740a1f40d844ff89607557f45bfafb3' # str | The basket identifier.
    update_basket_request = TebexCheckout.UpdateBasketRequest() # UpdateBasketRequest | The parameters of the basket you wish to update. (optional)

    try:
        # Update a basket's details, including expiry date.
        api_response = api_instance.update_basket(ident, update_basket_request=update_basket_request)
        print("The response of BasketsApi->update_basket:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BasketsApi->update_basket: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ident** | **str**| The basket identifier. | 
 **update_basket_request** | [**UpdateBasketRequest**](UpdateBasketRequest.md)| The parameters of the basket you wish to update. | [optional] 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Basket updated successfully. The updated basket is returned. |  -  |
**400** | A field failed validation (for example an unknown &#x60;creator_code&#x60;, an invalid URL or email), or the basket is being changed by another request. Try again. |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**404** | Basket not found, or it belongs to another project. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

