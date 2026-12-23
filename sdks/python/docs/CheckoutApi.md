# TebexCheckout.CheckoutApi

All URIs are relative to *https://checkout.tebex.io/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**checkout**](CheckoutApi.md#checkout) | **POST** /checkout | Create a checkout request


# **checkout**
> Basket checkout(checkout_request=checkout_request)

Create a checkout request

This API call allows the complete checkout flow (create basket, add items, add sale) to be made in a single API call, for when the Seller is managing the basket locally. **This endpoint requires prior approval - please contact your account manager.**

### Example

* Basic Authentication (tebex_checkout_auth_basic):

```python
import TebexCheckout
from TebexCheckout.models.basket import Basket
from TebexCheckout.models.checkout_request import CheckoutRequest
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
    api_instance = TebexCheckout.CheckoutApi(api_client)
    checkout_request = {"basket":{"first_name":"Neil","last_name":"McNeil","email":"example@tebex.io","ip":"203.0.113.10","return_url":"https://tebex.io","complete_url":"https://tebex.io","custom":{"trackingId":127}},"items":[{"package":{"name":"1000 Gold","price":1.27,"type":"single"},"qty":1},{"package":{"name":"VIP Membership","price":4.99,"type":"subscription","expiry_period":"month","expiry_length":1},"qty":1}]} # CheckoutRequest | Provide a `Basket`, an array of `items` to be added to the basket, and an optional `Sale` to complete the full checkout flow in one call.  Each entry in `items` holds exactly one `package`. A basket can hold both one-time (`single`) and `subscription` packages: add a separate `items` entry for each package. Do not put two `package` fields in the same entry. See the `singleAndSubscription` example. When the basket is paid, each subscription package creates its own recurring payment (`tbx-r-` reference), and one-time packages are charged once. (optional)

    try:
        # Create a checkout request
        api_response = api_instance.checkout(checkout_request=checkout_request)
        print("The response of CheckoutApi->checkout:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CheckoutApi->checkout: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkout_request** | [**CheckoutRequest**](CheckoutRequest.md)| Provide a &#x60;Basket&#x60;, an array of &#x60;items&#x60; to be added to the basket, and an optional &#x60;Sale&#x60; to complete the full checkout flow in one call.  Each entry in &#x60;items&#x60; holds exactly one &#x60;package&#x60;. A basket can hold both one-time (&#x60;single&#x60;) and &#x60;subscription&#x60; packages: add a separate &#x60;items&#x60; entry for each package. Do not put two &#x60;package&#x60; fields in the same entry. See the &#x60;singleAndSubscription&#x60; example. When the basket is paid, each subscription package creates its own recurring payment (&#x60;tbx-r-&#x60; reference), and one-time packages are charged once. | [optional] 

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
**200** | Successfully created basket. The basket will be returned with &#x60;links&#x60; containing the URLs you should direct the customer to in order to complete payment. |  -  |
**400** | The basket was not created. An &#x60;ErrorResponse&#x60; is returned with one of these &#x60;title&#x60; values: - &#x60;Invalid request&#x60;: &#x60;basket&#x60; or &#x60;items&#x60; is missing or invalid, an item&#39;s &#x60;package.price&#x60; is missing or not a JSON number, or the &#x60;sale&#x60; is invalid. - &#x60;Invalid product provided&#x60;: an item&#39;s package failed validation (for example a missing &#x60;name&#x60;, or a &#x60;price&#x60; or &#x60;expiry_length&#x60; out of range). - &#x60;The product isn&#39;t purchasable&#x60;: for example no username was provided, the quantity is not allowed, or the &#x60;trial_days&#x60; request is invalid. - &#x60;One of the options provided is invalid&#x60; - &#x60;The revenue share is invalid&#x60; - &#x60;Duplicate package&#x60;: two items use the same &#x60;package.id&#x60;.  A &#x60;PlainErrorResponse&#x60; is returned when a &#x60;basket&#x60; field fails validation (for example an unknown &#x60;creator_code&#x60; or an invalid URL or email). |  -  |
**401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
**403** | No credentials were sent (&#x60;PlainErrorResponse&#x60;), or the Checkout API is not enabled on your project (&#x60;ErrorResponse&#x60; titled &#x60;Invalid Permissions&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

