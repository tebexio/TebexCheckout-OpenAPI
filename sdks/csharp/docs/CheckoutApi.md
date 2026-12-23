# TebexCheckout.TebexCheckout.CheckoutApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**Checkout**](CheckoutApi.md#checkout) | **POST** /checkout | Create a checkout request |

<a id="checkout"></a>
# **Checkout**
> Basket Checkout (CheckoutRequest? checkoutRequest = null)

Create a checkout request

This API call allows the complete checkout flow (create basket, add items, add sale) to be made in a single API call, for when the Seller is managing the basket locally. **This endpoint requires prior approval - please contact your account manager.**

### Example
```csharp
using System.Collections.Generic;
using System.Diagnostics;
using TebexCheckout.TebexCheckout;
using TebexCheckout.Client;
using TebexCheckout.Model;

namespace Example
{
    public class CheckoutExample
    {
        public static void Main()
        {
            Configuration config = new Configuration();
            config.BasePath = "https://checkout.tebex.io/api";
            // Configure HTTP basic authorization: tebex_checkout_auth_basic
            config.Username = "YOUR_USERNAME";
            config.Password = "YOUR_PASSWORD";

            var apiInstance = new CheckoutApi(config);
            var checkoutRequest = new CheckoutRequest?(); // CheckoutRequest? | Provide a `Basket`, an array of `items` to be added to the basket, and an optional `Sale` to complete the full checkout flow in one call.  Each entry in `items` holds exactly one `package`. A basket can hold both one-time (`single`) and `subscription` packages: add a separate `items` entry for each package. Do not put two `package` fields in the same entry. See the `singleAndSubscription` example. When the basket is paid, each subscription package creates its own recurring payment (`tbx-r-` reference), and one-time packages are charged once. (optional) 

            try
            {
                // Create a checkout request
                Basket result = apiInstance.Checkout(checkoutRequest);
                Debug.WriteLine(result);
            }
            catch (ApiException  e)
            {
                Debug.Print("Exception when calling CheckoutApi.Checkout: " + e.Message);
                Debug.Print("Status Code: " + e.ErrorCode);
                Debug.Print(e.StackTrace);
            }
        }
    }
}
```

#### Using the CheckoutWithHttpInfo variant
This returns an ApiResponse object which contains the response data, status code and headers.

```csharp
try
{
    // Create a checkout request
    ApiResponse<Basket> response = apiInstance.CheckoutWithHttpInfo(checkoutRequest);
    Debug.Write("Status Code: " + response.StatusCode);
    Debug.Write("Response Headers: " + response.Headers);
    Debug.Write("Response Body: " + response.Data);
}
catch (ApiException e)
{
    Debug.Print("Exception when calling CheckoutApi.CheckoutWithHttpInfo: " + e.Message);
    Debug.Print("Status Code: " + e.ErrorCode);
    Debug.Print(e.StackTrace);
}
```

### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **checkoutRequest** | [**CheckoutRequest?**](CheckoutRequest?.md) | Provide a &#x60;Basket&#x60;, an array of &#x60;items&#x60; to be added to the basket, and an optional &#x60;Sale&#x60; to complete the full checkout flow in one call.  Each entry in &#x60;items&#x60; holds exactly one &#x60;package&#x60;. A basket can hold both one-time (&#x60;single&#x60;) and &#x60;subscription&#x60; packages: add a separate &#x60;items&#x60; entry for each package. Do not put two &#x60;package&#x60; fields in the same entry. See the &#x60;singleAndSubscription&#x60; example. When the basket is paid, each subscription package creates its own recurring payment (&#x60;tbx-r-&#x60; reference), and one-time packages are charged once. | [optional]  |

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
| **200** | Successfully created basket. The basket will be returned with &#x60;links&#x60; containing the URLs you should direct the customer to in order to complete payment. |  -  |
| **400** | The basket was not created. An &#x60;ErrorResponse&#x60; is returned with one of these &#x60;title&#x60; values: - &#x60;Invalid request&#x60;: &#x60;basket&#x60; or &#x60;items&#x60; is missing or invalid, an item&#39;s &#x60;package.price&#x60; is missing or not a JSON number, or the &#x60;sale&#x60; is invalid. - &#x60;Invalid product provided&#x60;: an item&#39;s package failed validation (for example a missing &#x60;name&#x60;, or a &#x60;price&#x60; or &#x60;expiry_length&#x60; out of range). - &#x60;The product isn&#39;t purchasable&#x60;: for example no username was provided, the quantity is not allowed, or the &#x60;trial_days&#x60; request is invalid. - &#x60;One of the options provided is invalid&#x60; - &#x60;The revenue share is invalid&#x60; - &#x60;Duplicate package&#x60;: two items use the same &#x60;package.id&#x60;.  A &#x60;PlainErrorResponse&#x60; is returned when a &#x60;basket&#x60; field fails validation (for example an unknown &#x60;creator_code&#x60; or an invalid URL or email). |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | No credentials were sent (&#x60;PlainErrorResponse&#x60;), or the Checkout API is not enabled on your project (&#x60;ErrorResponse&#x60; titled &#x60;Invalid Permissions&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

