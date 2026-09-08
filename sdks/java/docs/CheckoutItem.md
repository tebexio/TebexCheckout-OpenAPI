

# CheckoutItem

An item added to a basket as part of the `/checkout` request.

## Properties

| Name | Type | Description | Notes |
|------------ | ------------- | ------------- | -------------|
|**_package** | [**ModelPackage**](ModelPackage.md) |  |  [optional] |
|**qty** | **Integer** | The quantity of &#x60;package&#x60; to add to the basket. This must be provided alongside &#x60;package&#x60;, not inside it - a &#x60;qty&#x60; nested within the package object is silently ignored and the item is added with a quantity of 1. |  [optional] |



