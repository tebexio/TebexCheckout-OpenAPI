# CheckoutApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**checkout**](CheckoutApi.md#checkout) | **POST** /checkout | Create a checkout request |


<a name="checkout"></a>
# **checkout**
> Basket checkout(checkout\_request)

Create a checkout request

    This API call allows the complete checkout flow (create basket, add items, add sale) to be made in a single API call, for when the Seller is managing the basket locally. **This endpoint requires prior approval - please contact your account manager.**

### Parameters

|Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **checkout\_request** | [**checkout_request**](../Models/checkout_request.md)| Provide a &#x60;Basket&#x60;, an array of &#x60;items&#x60; to be added to the basket, and an optional &#x60;Sale&#x60; to complete the full checkout flow in one call.  Each entry in &#x60;items&#x60; holds exactly one &#x60;package&#x60;. A basket can hold both one-time (&#x60;single&#x60;) and &#x60;subscription&#x60; packages: add a separate &#x60;items&#x60; entry for each package. Do not put two &#x60;package&#x60; fields in the same entry. See the &#x60;singleAndSubscription&#x60; example. When the basket is paid, each subscription package creates its own recurring payment (&#x60;tbx-r-&#x60; reference), and one-time packages are charged once. | [optional] |

### Return type

[**Basket**](../Models/Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/problem+json

