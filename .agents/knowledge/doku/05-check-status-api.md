# 05. Check Status API

## Overview
Verify payment status using the Check Status API.

## API Endpoint

### Check Payment Status
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payments/status
- **Auth**: Required

### Request

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `order_id` | string | Yes | Your unique order ID |
| `signature` | string | Yes | HMAC-SHA256 of order_id + secret_key |

#### Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "signature": "hmac_signature_here"
}
```

### Response

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `message` | string | Status message |
| `data` | object | Payment details |

#### Success Response
```json
{
  "status": "success",
  "message": "Payment found",
  "data": {
    "order_id": "ORDER-2024-001",
    "payment_status": "PAID",
    "payment_method": "VA_BCA",
    "amount": 250000,
    "customer_name": "John Doe",
    "customer_email": "john@example.com",
    "payment_time": "2024-01-01 12:34:56"
  }
}
```

#### Payment Status Values
| Value | Description |
|-------|-------------|
| `PENDING` | Payment created, awaiting customer action |
| `PAID` | Payment received |
| `EXPIRED` | Payment expired |
| `CANCELLED` | Payment cancelled |
| `FAILED` | Payment failed |

### Error Responses

#### Order Not Found
```json
{
  "status": "error",
  "message": "Order not found",
  "data": null
}
```

#### Invalid Signature
```json
{
  "status": "error",
  "message": "Invalid signature",
  "data": null
}
```

## Best Practices

1. **Check status periodically** until status changes
2. **Use webhook as primary** notification mechanism
3. **Verify signature** on webhook callbacks
4. **Handle expiration** - allow customer to retry payment

---
*Last updated: {{date}}*
