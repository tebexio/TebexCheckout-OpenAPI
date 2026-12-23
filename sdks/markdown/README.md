# Documentation for Tebex Checkout API

<a name="documentation-for-api-endpoints"></a>
## Documentation for API Endpoints

All URIs are relative to *https://checkout.tebex.io/api*

| Class | Method | HTTP request | Description |
|------------ | ------------- | ------------- | -------------|
| *BasketsApi* | [**addPackage**](Apis/BasketsApi.md#addpackage) | **POST** /baskets/{ident}/packages | Add a package to the basket |
*BasketsApi* | [**addSaleToBasket**](Apis/BasketsApi.md#addsaletobasket) | **POST** /baskets/{ident}/sales | Add a sale to the basket |
*BasketsApi* | [**createBasket**](Apis/BasketsApi.md#createbasket) | **POST** /baskets | Create a basket that can be used to pay for items |
*BasketsApi* | [**getBasketById**](Apis/BasketsApi.md#getbasketbyid) | **GET** /baskets/{ident} | Fetch a basket by its identifier |
*BasketsApi* | [**removeRowFromBasket**](Apis/BasketsApi.md#removerowfrombasket) | **DELETE** /baskets/{ident}/packages/{rows.id} | Remove a row from the basket |
*BasketsApi* | [**updateBasket**](Apis/BasketsApi.md#updatebasket) | **PUT** /baskets/{ident} | Update a basket's details, including expiry date. |
| *CheckoutApi* | [**checkout**](Apis/CheckoutApi.md#checkout) | **POST** /checkout | Create a checkout request |
| *PaymentsApi* | [**getPaymentById**](Apis/PaymentsApi.md#getpaymentbyid) | **GET** /payments/{txnId}?type&#x3D;txn_id | Fetch a payment by its transaction ID |
*PaymentsApi* | [**getPaymentInvoice**](Apis/PaymentsApi.md#getpaymentinvoice) | **GET** /payments/{txnId}/invoice?type&#x3D;txn_id | Download the invoice for a payment |
*PaymentsApi* | [**refundPaymentById**](Apis/PaymentsApi.md#refundpaymentbyid) | **POST** /payments/{txnId}/refund?type&#x3D;txn_id | Refund a payment by its transaction ID |
| *RecurringPaymentsApi* | [**cancelRecurringPayment**](Apis/RecurringPaymentsApi.md#cancelrecurringpayment) | **DELETE** /recurring-payments/{reference} | Cancel a recurring payment |
*RecurringPaymentsApi* | [**getRecurringPayment**](Apis/RecurringPaymentsApi.md#getrecurringpayment) | **GET** /recurring-payments/{reference} | Fetch a recurring payment (subscription) by its reference |
*RecurringPaymentsApi* | [**updateRecurringPayment**](Apis/RecurringPaymentsApi.md#updaterecurringpayment) | **PUT** /recurring-payments/{reference}/status | Pause or reactivate a recurring payment |
*RecurringPaymentsApi* | [**updateSubscription**](Apis/RecurringPaymentsApi.md#updatesubscription) | **PUT** /recurring-payments/{reference} | Update a subscription with a new product / amount to pay - replacing the existing product |


<a name="documentation-for-models"></a>
## Documentation for Models

 - [Address](./Models/Address.md)
 - [Basket](./Models/Basket.md)
 - [BasketCoupon](./Models/BasketCoupon.md)
 - [BasketCoupon_meta](./Models/BasketCoupon_meta.md)
 - [BasketGiftCard](./Models/BasketGiftCard.md)
 - [BasketItem](./Models/BasketItem.md)
 - [BasketLinks](./Models/BasketLinks.md)
 - [BasketPayment](./Models/BasketPayment.md)
 - [BasketPayment_recurringPayments_inner](./Models/BasketPayment_recurringPayments_inner.md)
 - [BasketRow](./Models/BasketRow.md)
 - [BasketRow_meta](./Models/BasketRow_meta.md)
 - [BasketRow_meta_itemType](./Models/BasketRow_meta_itemType.md)
 - [BasketRow_meta_limits](./Models/BasketRow_meta_limits.md)
 - [BasketRow_meta_limits_user](./Models/BasketRow_meta_limits_user.md)
 - [BasketRow_meta_revenue_share_inner](./Models/BasketRow_meta_revenue_share_inner.md)
 - [Basket_roundup](./Models/Basket_roundup.md)
 - [Basket_roundup_roundUpCharity](./Models/Basket_roundup_roundUpCharity.md)
 - [CheckoutItem](./Models/CheckoutItem.md)
 - [CompanyDetails](./Models/CompanyDetails.md)
 - [ErrorResponse](./Models/ErrorResponse.md)
 - [Package](./Models/Package.md)
 - [Payment](./Models/Payment.md)
 - [PaymentCoupon](./Models/PaymentCoupon.md)
 - [PaymentDeclineReason](./Models/PaymentDeclineReason.md)
 - [PaymentGiftCard](./Models/PaymentGiftCard.md)
 - [PaymentGiftCard_amount](./Models/PaymentGiftCard_amount.md)
 - [PaymentRevenueShare](./Models/PaymentRevenueShare.md)
 - [PaymentSubject](./Models/PaymentSubject.md)
 - [PaymentSubject_customer](./Models/PaymentSubject_customer.md)
 - [PaymentSubject_fees](./Models/PaymentSubject_fees.md)
 - [PaymentSubject_payment_method](./Models/PaymentSubject_payment_method.md)
 - [PaymentSubject_price](./Models/PaymentSubject_price.md)
 - [PaymentSubject_products_inner](./Models/PaymentSubject_products_inner.md)
 - [PaymentSubject_products_inner_paid_price](./Models/PaymentSubject_products_inner_paid_price.md)
 - [PaymentSubject_status](./Models/PaymentSubject_status.md)
 - [PaymentUsername](./Models/PaymentUsername.md)
 - [Payment_customer](./Models/Payment_customer.md)
 - [Payment_fees](./Models/Payment_fees.md)
 - [Payment_fees_gateway](./Models/Payment_fees_gateway.md)
 - [Payment_fees_tax](./Models/Payment_fees_tax.md)
 - [Payment_payment_method](./Models/Payment_payment_method.md)
 - [Payment_price](./Models/Payment_price.md)
 - [Payment_price_paid](./Models/Payment_price_paid.md)
 - [Payment_products_inner](./Models/Payment_products_inner.md)
 - [Payment_products_inner_base_price](./Models/Payment_products_inner_base_price.md)
 - [Payment_products_inner_paid_price](./Models/Payment_products_inner_paid_price.md)
 - [Payment_products_inner_servers_inner](./Models/Payment_products_inner_servers_inner.md)
 - [Payment_products_inner_variables_inner](./Models/Payment_products_inner_variables_inner.md)
 - [Payment_status](./Models/Payment_status.md)
 - [PlainErrorResponse](./Models/PlainErrorResponse.md)
 - [PriceDetails](./Models/PriceDetails.md)
 - [PriceDetailsDiscount](./Models/PriceDetailsDiscount.md)
 - [PriceDetailsGiftCard](./Models/PriceDetailsGiftCard.md)
 - [PriceDetailsSale](./Models/PriceDetailsSale.md)
 - [PriceDetails_recurring](./Models/PriceDetails_recurring.md)
 - [PriceDetails_tax](./Models/PriceDetails_tax.md)
 - [RecurringPayment](./Models/RecurringPayment.md)
 - [RecurringPaymentLegacyAmount](./Models/RecurringPaymentLegacyAmount.md)
 - [RecurringPaymentSubject](./Models/RecurringPaymentSubject.md)
 - [RecurringPaymentSubject_price](./Models/RecurringPaymentSubject_price.md)
 - [RecurringPaymentSubject_status](./Models/RecurringPaymentSubject_status.md)
 - [RecurringPayment_amount](./Models/RecurringPayment_amount.md)
 - [RecurringPayment_links](./Models/RecurringPayment_links.md)
 - [RecurringPayment_status](./Models/RecurringPayment_status.md)
 - [RevenueShare](./Models/RevenueShare.md)
 - [Sale](./Models/Sale.md)
 - [TaxDetails](./Models/TaxDetails.md)
 - [TaxDetails_reportingTax](./Models/TaxDetails_reportingTax.md)
 - [TaxDetails_taxPerItem_inner](./Models/TaxDetails_taxPerItem_inner.md)
 - [TebexWebhook](./Models/TebexWebhook.md)
 - [addPackage_request](./Models/addPackage_request.md)
 - [checkout_request](./Models/checkout_request.md)
 - [checkout_request_basket](./Models/checkout_request_basket.md)
 - [createBasket_request](./Models/createBasket_request.md)
 - [updateBasket_request](./Models/updateBasket_request.md)
 - [updateRecurringPayment_request](./Models/updateRecurringPayment_request.md)
 - [updateSubscription_request](./Models/updateSubscription_request.md)
 - [updateSubscription_request_items_inner](./Models/updateSubscription_request_items_inner.md)


<a name="documentation-for-authorization"></a>
## Documentation for Authorization

<a name="tebex_checkout_auth_basic"></a>
### tebex_checkout_auth_basic

- **Type**: HTTP basic authentication

