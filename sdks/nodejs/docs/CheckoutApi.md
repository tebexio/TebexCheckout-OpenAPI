# TebexCheckoutApi.CheckoutApi

All URIs are relative to *https://checkout.tebex.io/api*

Method | HTTP request | Description
------------- | ------------- | -------------
[**checkout**](CheckoutApi.md#checkout) | **POST** /checkout | Create a checkout request



## checkout

> Basket checkout(opts)

Create a checkout request

This API call allows the complete checkout flow (create basket, add items, add sale) to be made in a single API call, for when the Seller is managing the basket locally. **This endpoint requires prior approval - please contact your account manager.**

### Example

```javascript
import TebexCheckoutApi from 'tebex_checkout_api';
let defaultClient = TebexCheckoutApi.ApiClient.instance;
// Configure HTTP basic authorization: tebex_checkout_auth_basic
let tebex_checkout_auth_basic = defaultClient.authentications['tebex_checkout_auth_basic'];
tebex_checkout_auth_basic.username = 'YOUR USERNAME';
tebex_checkout_auth_basic.password = 'YOUR PASSWORD';

let apiInstance = new TebexCheckoutApi.CheckoutApi();
let opts = {
  'checkoutRequest': {"basket":{"first_name":"Neil","last_name":"McNeil","email":"example@tebex.io","ip":"203.0.113.10","return_url":"https://tebex.io","complete_url":"https://tebex.io","custom":{"trackingId":127}},"items":[{"package":{"name":"1000 Gold","price":1.27,"type":"single"},"qty":1},{"package":{"name":"VIP Membership","price":4.99,"type":"subscription","expiry_period":"month","expiry_length":1},"qty":1}]} // CheckoutRequest | Provide a `Basket`, an array of `items` to be added to the basket, and an optional `Sale` to complete the full checkout flow in one call.  Each entry in `items` holds exactly one `package`. A basket can hold both one-time (`single`) and `subscription` packages: add a separate `items` entry for each package. Do not put two `package` fields in the same entry. See the `singleAndSubscription` example. When the basket is paid, each subscription package creates its own recurring payment (`tbx-r-` reference), and one-time packages are charged once.
};
apiInstance.checkout(opts, (error, data, response) => {
  if (error) {
    console.error(error);
  } else {
    console.log('API called successfully. Returned data: ' + data);
  }
});
```

### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **checkoutRequest** | [**CheckoutRequest**](CheckoutRequest.md)| Provide a &#x60;Basket&#x60;, an array of &#x60;items&#x60; to be added to the basket, and an optional &#x60;Sale&#x60; to complete the full checkout flow in one call.  Each entry in &#x60;items&#x60; holds exactly one &#x60;package&#x60;. A basket can hold both one-time (&#x60;single&#x60;) and &#x60;subscription&#x60; packages: add a separate &#x60;items&#x60; entry for each package. Do not put two &#x60;package&#x60; fields in the same entry. See the &#x60;singleAndSubscription&#x60; example. When the basket is paid, each subscription package creates its own recurring payment (&#x60;tbx-r-&#x60; reference), and one-time packages are charged once. | [optional] 

### Return type

[**Basket**](Basket.md)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json, application/problem+json

