# 06. Webhook Handler

## Overview
DOKU sends webhooks to notify your system of payment events.

## Webhook Events

| Event | Description |
|-------|-------------|
| `payment_notification` | Payment status update |
| `refund_notification` | Refund completed |

## Webhook Payload

### Payment Notification

```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "payment_status": "PAID",
  "payment_method": "VA_BCA",
  "amount": 250000,
  "payment_time": "2024-01-01 12:34:56",
  "reference_id": "DOKU-REF-123456",
  "signature": "HMAC_SIGNATURE_HERE"
}
```

### Refund Notification

```json
{
  "merchant_id": "MERCHANT123",
  "order_id": "ORDER-2024-001",
  "refund_amount": 250000,
  "refund_time": "2024-01-02 10:20:30",
  "reference_id": "DOKU-REF-123456",
  "signature": "HMAC_SIGNATURE_HERE"
}
```

## Signature Verification

### Algorithm
```
signature = HMAC-SHA256(secret_key, merchant_id + order_id + payment_status)
```

### Pseudo-code
```javascript
function verifyWebhook(payload) {
  const { merchant_id, order_id, payment_status, signature } = payload;
  const input = merchant_id + order_id + payment_status;
  const expectedSignature = hmacSha256(secretKey, input);
  return signature === expectedSignature;
}
```

## Response Requirements

### Success Response (HTTP 200)
```json
{
  "status": "success",
  "message": "Webhook received"
}
```

### Failed Processing (HTTP 200)
```json
{
  "status": "error",
  "message": "Processing failed"
}
```

### Retry Request (HTTP 500)
Any non-2xx response will trigger retry.

## Retry Policy

- **Initial attempt**: Immediately after event
- **Retry 1**: 5 minutes later
- **Retry 2**: 15 minutes later
- **Retry 3**: 1 hour later
- **Retry 4**: 6 hours later
- **Max retries**: 5 attempts

## Security Best Practices

1. **Verify signature** before processing
2. **Use HTTPS** endpoint
3. **Idempotency**: Handle duplicate notifications
4. **Log all webhooks** for audit
5. **Validate merchant_id** matches your records

---
*Last updated: {{date}}*
