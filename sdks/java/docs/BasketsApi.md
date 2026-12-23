# BasketsApi

All URIs are relative to *https://checkout.tebex.io/api*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**addPackage**](BasketsApi.md#addPackage) | **POST** /baskets/{ident}/packages | Add a package to the basket |
| [**addSaleToBasket**](BasketsApi.md#addSaleToBasket) | **POST** /baskets/{ident}/sales | Add a sale to the basket |
| [**createBasket**](BasketsApi.md#createBasket) | **POST** /baskets | Create a basket that can be used to pay for items |
| [**getBasketById**](BasketsApi.md#getBasketById) | **GET** /baskets/{ident} | Fetch a basket by its identifier |
| [**removeRowFromBasket**](BasketsApi.md#removeRowFromBasket) | **DELETE** /baskets/{ident}/packages/{rows.id} | Remove a row from the basket |
| [**updateBasket**](BasketsApi.md#updateBasket) | **PUT** /baskets/{ident} | Update a basket&#39;s details, including expiry date. |


<a id="addPackage"></a>
# **addPackage**
> Basket addPackage(ident, addPackageRequest)

Add a package to the basket

This adds a package (an object describing the product) to the basket &#x60;{ident}&#x60;. Each request adds exactly **one** package.  A basket can hold both one-time (&#x60;single&#x60;) and &#x60;subscription&#x60; packages. To build a mixed basket, call this endpoint once per package against the same basket, for example one request with the one-time package and a second request with the subscription package. Two packages cannot be sent in the same request.  For a subscription, set &#x60;package.type&#x60; to &#x60;subscription&#x60; and provide &#x60;package.expiry_period&#x60; and &#x60;package.expiry_length&#x60;. When the basket is paid, each subscription package creates its own recurring payment (&#x60;tbx-r-&#x60; reference). One-time packages in the same basket are charged once. By default, a basket containing a subscription can only be paid with payment methods that support recurring billing.  On projects that identify customers, each package needs a username: send &#x60;targetUsername&#x60;, or set &#x60;username&#x60; on the basket first. Otherwise the request returns &#x60;400&#x60; \&quot;Username not provided\&quot;. The basket&#39;s &#x60;username&#x60; is still required before the customer can pay.  **This endpoint requires prior approval. Please contact your account manager.**

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    String ident = "1a-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The basket identifier.
    AddPackageRequest addPackageRequest = new AddPackageRequest(); // AddPackageRequest | 
    try {
      Basket result = apiInstance.addPackage(ident, addPackageRequest);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#addPackage");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **ident** | **String**| The basket identifier. | |
| **addPackageRequest** | [**AddPackageRequest**](AddPackageRequest.md)|  | [optional] |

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
| **200** | Package is successfully added to the basket, and basket is returned. |  -  |
| **400** | The package could not be added. The &#x60;ErrorResponse&#x60; &#x60;title&#x60; is one of: - &#x60;Invalid product provided&#x60;: the package failed validation (for example a missing &#x60;name&#x60;, or a &#x60;price&#x60; or &#x60;expiry_length&#x60; out of range). - &#x60;The product isn&#39;t purchasable&#x60;: for example no username was provided, the quantity is not allowed, or the &#x60;trial_days&#x60; request is invalid. - &#x60;One of the options provided is invalid&#x60; - &#x60;The revenue share is invalid&#x60; - &#x60;Duplicate package&#x60;: the basket already holds this &#x60;package.id&#x60;.  A &#x60;PlainErrorResponse&#x60; is returned when the basket is being changed by another request. Try again. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | The Checkout API is not enabled on your project. |  -  |
| **404** | Not found. |  -  |

<a id="addSaleToBasket"></a>
# **addSaleToBasket**
> Basket addSaleToBasket(ident, sale)

Add a sale to the basket

Adds a &#x60;Sale&#x60; to the basket with &#x60;{ident}&#x60;. **Sales cannot be applied to baskets with &#x60;revenue_share&#x60; set.**  A basket has at most one sale added through the API: adding a sale replaces the one already added. Sales configured on your project still apply as well. The sale applies to every row in the basket. An &#x60;amount&#x60; discount is taken from each item and never takes an item below zero.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    String ident = "1a-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The basket identifier.
    Sale sale = new Sale(); // Sale | Provide a `Sale` as an object to apply it to the basket.
    try {
      Basket result = apiInstance.addSaleToBasket(ident, sale);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#addSaleToBasket");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **ident** | **String**| The basket identifier. | |
| **sale** | [**Sale**](Sale.md)| Provide a &#x60;Sale&#x60; as an object to apply it to the basket. | [optional] |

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
| **200** | Successfully adds sale to basket. |  -  |
| **400** | The &#x60;Sale&#x60; failed validation, or the basket has &#x60;revenue_share&#x60; set and cannot accept sales. &#x60;field_details&#x60; names the field. |  -  |
| **401** | The credentials are invalid, or the basket belongs to another project. |  -  |
| **403** | No credentials were sent. |  -  |
| **404** | Not found. |  -  |

<a id="createBasket"></a>
# **createBasket**
> Basket createBasket(createBasketRequest)

Create a basket that can be used to pay for items

This will create and return a &#x60;Basket&#x60; that can be paid for by redirecting the user to &#x60;links.checkout&#x60;

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    CreateBasketRequest createBasketRequest = new CreateBasketRequest(); // CreateBasketRequest | Create a basket, returning the full basket object and payment link.
    try {
      Basket result = apiInstance.createBasket(createBasketRequest);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#createBasket");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **createBasketRequest** | [**CreateBasketRequest**](CreateBasketRequest.md)| Create a basket, returning the full basket object and payment link. | [optional] |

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
| **200** | Basket created successfully |  -  |
| **400** | A field failed validation (for example an unknown &#x60;creator_code&#x60;, an invalid URL or email, or an &#x60;expires_at&#x60; in the past), or the request was sent without credentials (&#x60;Account not found&#x60;). |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **403** | The Checkout API is not enabled on your project. |  -  |

<a id="getBasketById"></a>
# **getBasketById**
> Basket getBasketById(ident)

Fetch a basket by its identifier

Gets the basket associated with the provided identifier.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    String ident = "1a-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The basket identifier.
    try {
      Basket result = apiInstance.getBasketById(ident);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#getBasketById");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **ident** | **String**| The basket identifier. | |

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
| **200** | Successful response returns the basket.  The &#x60;links.payment&#x60; property is only returned when the basket has a payment with a final status such as **Complete**, **Refund** or **Chargeback**. A payment that is still pending or processing, or whose refund is still pending (&#x60;Refund Pending&#x60;), does not count.  The &#x60;links.checkout&#x60; property is returned otherwise, and is the URL to send the customer to in order to complete payment. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **404** | Not found. |  -  |

<a id="removeRowFromBasket"></a>
# **removeRowFromBasket**
> removeRowFromBasket(ident, rowsId)

Remove a row from the basket

This will remove the given &#x60;{rows.id}&#x60; from the basket &#x60;{ident}&#x60;. Rows for packages that require the removed package are removed too. The basket must be re-fetched after running to receive updated totals.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    String ident = "1a-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The basket identifier.
    Integer rowsId = 1; // Integer | The `id` of the `basket.rows` row to remove.
    try {
      apiInstance.removeRowFromBasket(ident, rowsId);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#removeRowFromBasket");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **ident** | **String**| The basket identifier. | |
| **rowsId** | **Integer**| The &#x60;id&#x60; of the &#x60;basket.rows&#x60; row to remove. | |

### Return type

null (empty response body)

### Authorization

[tebex_checkout_auth_basic](../README.md#tebex_checkout_auth_basic)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **204** | Successfully deleted a row from the basket. The response has no body. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **404** | Not found. |  -  |

<a id="updateBasket"></a>
# **updateBasket**
> Basket updateBasket(ident, updateBasketRequest)

Update a basket&#39;s details, including expiry date.

This will update the customer&#39;s details on the basket. Only the fields you send are changed. If the customer is already logged in and a new email is provided, they will be logged out.  The basket must belong to the authenticated project.

### Example
```java
// Import classes:
import TebexCheckout.ApiClient;
import TebexCheckout.ApiException;
import TebexCheckout.Configuration;
import TebexCheckout.auth.*;
import TebexCheckout.models.*;
import TebexCheckout.BasketsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("https://checkout.tebex.io/api");
    
    // Configure HTTP basic authorization: tebex_checkout_auth_basic
    HttpBasicAuth tebex_checkout_auth_basic = (HttpBasicAuth) defaultClient.getAuthentication("tebex_checkout_auth_basic");
    tebex_checkout_auth_basic.setUsername("YOUR USERNAME");
    tebex_checkout_auth_basic.setPassword("YOUR PASSWORD");

    BasketsApi apiInstance = new BasketsApi(defaultClient);
    String ident = "1a-55fff4107740a1f40d844ff89607557f45bfafb3"; // String | The basket identifier.
    UpdateBasketRequest updateBasketRequest = new UpdateBasketRequest(); // UpdateBasketRequest | The parameters of the basket you wish to update.
    try {
      Basket result = apiInstance.updateBasket(ident, updateBasketRequest);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling BasketsApi#updateBasket");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **ident** | **String**| The basket identifier. | |
| **updateBasketRequest** | [**UpdateBasketRequest**](UpdateBasketRequest.md)| The parameters of the basket you wish to update. | [optional] |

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
| **200** | Basket updated successfully. The updated basket is returned. |  -  |
| **400** | A field failed validation (for example an unknown &#x60;creator_code&#x60;, an invalid URL or email), or the basket is being changed by another request. Try again. |  -  |
| **401** | The credentials are invalid. Send &#x60;Accept: application/json&#x60; to receive this as JSON. |  -  |
| **404** | Basket not found, or it belongs to another project. |  -  |

