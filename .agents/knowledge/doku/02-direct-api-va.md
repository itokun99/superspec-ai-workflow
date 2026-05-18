# 02. Direct API - Virtual Account

## Overview
Create virtual account payments through direct API integration.

## API Endpoint

### Create Virtual Account Payment
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payments/virtual-account
- **Auth**: Required (API Key + Signature)

### Request

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `order_id` | string | Yes | Your unique order ID |
| `amount` | integer | Yes | Payment amount in rupiah |
| `customer_name` | string | Yes | Customer name |
| `customer_email` | string | Yes | Customer email |
| `customer_phone` | string | Yes | Customer phone number |
| `virtual_account_type` | string | Yes | VA type (e.g., "BCA", "BRI", "BNI") |
| `virtual_account_number` | string | No | Specific VA number (if required) |
| `description` | string | No | Payment description |
| `callback_url` | string | Yes | Your callback URL |
| `redirect_url` | string | Yes | Redirect URL after payment |

#### Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "amount": 150000,
  "customer_name": "John Doe",
  "customer_email": "john@example.com",
  "customer_phone": "081234567890",
  "virtual_account_type": "BCA",
  "description": "Payment for order #001",
  "callback_url": "https://yoursite.com/callback",
  "redirect_url": "https://yoursite.com/thanks"
}
```

### Response

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `message` | string | Status message |
| `data` | object | Payment details |

#### Response Example (Success)
```json
{
  "status": "success",
  "message": "Virtual account created",
  "data": {
    "order_id": "ORDER-2024-001",
    "virtual_account_number": "081234567890",
    "virtual_account_name": "BCA",
    "amount": 150000,
    "payment_url": "https://pay.doku.com/xxx"
  }
}
```

#### Response Example (Error)
```json
{
  "status": "error",
  "message": "Invalid signature",
  "data": null
}
```

## Payment Status Check

Use the Check Status API to verify payment completion.

## Webhook Notification
DOKU sends webhook when payment is completed.

---
*Last updated: {{date}}*
