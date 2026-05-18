# 03. Direct API - QRIS & E-Wallet

## Overview
Process QRIS and e-wallet payments through direct API.

## API Endpoints

### Create QRIS Payment
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payments/qris
- **Auth**: Required

### Create E-Wallet Payment
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payments/ewallet
- **Auth**: Required

### Request - QRIS

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `order_id` | string | Yes | Your unique order ID |
| `amount` | integer | Yes | Payment amount |
| `customer_name` | string | Yes | Customer name |
| `customer_email` | string | Yes | Customer email |
| `customer_phone` | string | Yes | Customer phone |
| `description` | string | No | Payment description |
| `callback_url` | string | Yes | Your callback URL |
| `redirect_url` | string | Yes | Redirect URL |

#### QRIS Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "amount": 75000,
  "customer_name": "Jane Doe",
  "customer_email": "jane@example.com",
  "customer_phone": "081234567890",
  "description": "Payment for order #001",
  "callback_url": "https://yoursite.com/callback",
  "redirect_url": "https://yoursite.com/thanks"
}
```

### Request - E-Wallet

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `order_id` | string | Yes | Your unique order ID |
| `amount` | integer | Yes | Payment amount |
| `customer_name` | string | Yes | Customer name |
| `customer_email` | string | Yes | Customer email |
| `customer_phone` | string | Yes | Customer phone |
| `ewallet_type` | string | Yes | E-wallet type (e.g., "ovo", "dana", "gopay") |
| `description` | string | No | Payment description |
| `callback_url` | string | Yes | Your callback URL |
| `redirect_url` | string | Yes | Redirect URL |

#### E-Wallet Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "amount": 100000,
  "customer_name": "Bob Smith",
  "customer_email": "bob@example.com",
  "customer_phone": "081234567890",
  "ewallet_type": "dana",
  "description": "Payment for order #001",
  "callback_url": "https://yoursite.com/callback",
  "redirect_url": "https://yoursite.com/thanks"
}
```

### Response - QRIS/E-Wallet

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `message` | string | Status message |
| `data` | object | Payment details |

#### Success Response
```json
{
  "status": "success",
  "message": "Payment created",
  "data": {
    "order_id": "ORDER-2024-001",
    "payment_code": "20240101123456",
    "payment_url": "https://pay.doku.com/xxx",
    " qr_code_image": "data:image/png;base64,..."
  }
}
```

## E-Wallet Types Supported
- ovo
- dana
- gopay
- LinkAja
- ShopeePay
- BCA VA

---
*Last updated: {{date}}*
