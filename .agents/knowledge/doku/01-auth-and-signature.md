# 01. Authentication and Signature

## Overview
DOKU API uses signature-based authentication to verify request integrity.

## Authentication Methods

### 1. API Key
- Your public identifier for API requests
- Found in DOKU Merchant Dashboard

### 2. Secret Key
- Used to generate request signatures
- **NEVER expose in client-side code**

### 3. Signature (HMAC-SHA256)
- Generated from request parameters + secret key
- Verified by DOKU servers

## Signature Generation

### Algorithm
```
signature = HMAC-SHA256(secret_key, sorted_parameters)
```

### Steps
1. Sort all request parameters alphabetically
2. Concatenate key=value pairs with &
3. Generate HMAC-SHA256 using secret key
4. Add signature to request header: `X-DOKU-Signature`

## Request Headers

| Header | Description |
|--------|-------------|
| `X-DOKU-Merchant-Id` | Your merchant ID |
| `X-DOKU-Signature` | Generated signature |
| `Content-Type` | application/json |

## Example

### Request Parameters
```json
{
  "merchant_id": "YOUR_MERCHANT_ID",
  "order_id": "ORDER-12345",
  "amount": 100000
}
```

### Signature Generation (Pseudo-code)
```javascript
const sortedParams = sortObject(requestBody);
const signatureInput = Object.entries(sortedParams)
  .map(([k, v]) => `${k}=${v}`)
  .join('&');
const signature = hmacSha256(secretKey, signatureInput);
```

## Security Best Practices
- Always use HTTPS in production
- Store secret keys securely (env vars, secret manager)
- Never log signatures
- Validate signatures on webhook callbacks

---
*Last updated: {{date}}*
