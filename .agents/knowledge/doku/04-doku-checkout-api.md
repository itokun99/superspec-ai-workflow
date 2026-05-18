# 04. DOKU Checkout API

## Overview
DOKU Checkout provides a hosted payment page with multiple payment methods.

## Integration Methods

### 1. Redirect Checkout (Simple)
Redirect customer to DOKU checkout page.

### 2. Inline Checkout (Embedded)
Embed DOKU checkout in your page.

### 3. Popup Checkout
Open checkout in popup window.

## API Endpoint

### Create Checkout Payment
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payments/checkout
- **Auth**: Required

### Request

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `order_id` | string | Yes | Your unique order ID |
| `amount` | integer | Yes | Payment amount |
| `customer_name` | string | Yes | Customer name |
| `customer_email` | string | Yes | Customer email |
| `customer_phone` | string | Yes | Customer phone |
| `checkout_type` | string | No | "redirect", "inline", "popup" |
| `payment_methods` | array | No | Allowed payment methods |
| `callback_url` | string | Yes | Your callback URL |
| `redirect_url` | string | Yes | Redirect URL after payment |
| `return_url` | string | Yes | Return URL after payment |
| `description` | string | No | Payment description |

#### Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "amount": 250000,
  "customer_name": "Alice Brown",
  "customer_email": "alice@example.com",
  "customer_phone": "081234567890",
  "checkout_type": "redirect",
  "redirect_url": "https://yoursite.com/thanks",
  "return_url": "https://yoursite.com/return",
  "callback_url": "https://yoursite.com/callback",
  "description": "Payment for order #001"
}
```

### Response

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `message` | string | Status message |
| `data` | object | Checkout details |

#### Success Response
```json
{
  "status": "success",
  "message": "Checkout created",
  "data": {
    "order_id": "ORDER-2024-001",
    "checkout_url": "https://checkout.doku.com/xxx",
    "payment_code": "20240101123456"
  }
}
```

## Payment Methods Configuration

### Allow All Methods
Omit `payment_methods` field or leave empty.

### Restrict to Specific Methods
```json
{
  "payment_methods": ["credit_card", "bank_transfer", "qris"]
}
```

## Checkout/types Details

### Redirect Checkout
Customer is redirected to DOKU checkout page.

### Inline Checkout
Embed checkout in your page using iframe.

### Popup Checkout
Open checkout in popup window.

---
*Last updated: {{date}}*
