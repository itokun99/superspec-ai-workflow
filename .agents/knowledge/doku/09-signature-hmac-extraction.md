# 09. Signature Component and HMAC-SHA256 Extraction

## Overview

This document extracts detailed signature component and HMAC-SHA256 algorithm documentation from DOKU API Get Started section, covering both SNAP and Non-SNAP implementations.

---

## Signature Component Structure

### Common Component Structure

The signature is generated using components that are combined with escape characters (`\n`) between each line. The format is:

```
Component-Name:Component-Value\n
```

**Components per request direction:**
- **When merchant hits DOKU endpoints**: Merchant generates signature for request header
- **When DOKU hits merchant endpoints** (HTTP Notification / Inquiry Request): Merchant validates signature from DOKU's request header

---

## Non-SNAP Implementation

### Component Order and Structure

**Required components for Non-SNAP signature generation:**
1. `Client-Id`
2. `Request-Id`
3. `Request-Timestamp`
4. `Request-Target`
5. `Digest` (for POST method only)

### Component Details

| Component | Description | Source |
|-----------|-------------|--------|
| `Client-Id` | Retrieved from request header | Request header |
| `Request-Id` | Retrieved from request header | Request header |
| `Request-Timestamp` | Retrieved from request header | Request header |
| `Request-Target` | Path of the endpoint being hit (e.g., `/doku-virtual-account/v2/payment-code`) | URL path |
| `Digest` | Base64-encoded SHA-256 hash of JSON body | Request body |

### Digest Calculation (POST Method)

**For POST requests:**
1. Calculate SHA256 hash of JSON body (minified/normalized)
2. Encode result as Base64
3. This becomes the Digest value

**Example:**
```
JSON Body → SHA256 → Base64 = Digest
```

**For GET requests:**
- Digest is NOT included in signature components

### Signature Generation Process

**Step 1: Prepare components**
- Set `Client-Id`, `Request-Id`, `Request-Timestamp` from request header
- Set `Request-Target` based on endpoint path
- For POST: Generate `Digest` from JSON body

**Step 2: Arrange signature components**
```
Client-Id:MCH-0001-10791114622547\n
Request-Id:cc682442-6c22-493e-8121-b9ef6b3fa728\n
Request-Timestamp:2020-08-11T08:45:42Z\n
Request-Target:/doku-virtual-account/v2/payment-code\n
Digest:5WIYK2TJg6iiZ0d5v4IXSR0EkYEkYOezJIma3Ufli5s=
```

**Step 3: Generate HMAC-SHA256**
- Use Secret Key from DOKU Back Office
- Calculate HMAC-SHA256 of the combined components

**Step 4: Format signature header**
```
X-Signature: HMACSHA256=OvIRJs/jH8BIcGsktr4d8nnYtxY6E0Uzdm9d1GVgv5s=
```

### Signature Header Format

```
X-Signature: HMACSHA256=<base64-encoded-hmac-sha256>
```

---

## SNAP Implementation

### Two Signature Types

#### 1. Symmetric Signature

**When to use:**
- Create VA
- Account Binding
- OTP Verification
- Check Balance Inquiry
- Payment
- Refund
- Account Unbinding
- Transfer Bank

**Components required:**
- `clientSecret` - From DOKU Dashboard (API Keys > Secret Key)
- `HTTPMethod` - HTTP method of the request
- `endpointURL` - Request target path (e.g., `/bi-snap-va/v1/transfer-va/create-va`)
- `AccessToken` - Result of B2B token request (without "Bearer" prefix)
- `Timestamp` - Same as X-TIMESTAMP

**StringToSign Formula:**
```
HTTPMethod + ":" + EndpointUrl + ":" + AccessToken + ":" + Lowercase(HexEncode(SHA256(minify(RequestBody)))) + ":" + Timestamp
```

**Example Structure:**
```
POST:/bi-snap-va/v1/transfer-va/create-va:eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.xxxxx:3274fab8dac896837b106a16da2a974e7e65142dcecb4b768ef0294102838977:2024-03-26T16:01:41+07:00
```

**Signature Generation:**
```
HMAC-SHA512(clientSecret, stringToSign)
```

**Header Format:**
```
X-Signature: <base64-encoded-hmac-sha512>
```

**Request Body Minification Example:**
```json
// Before
{
   "partnerServiceId":"  088899",
   "customerNo":"12345678901234567890",
   "virtualAccountNo":"  08889912345678901234567890"
}

// After (minified)
{"partnerServiceId":"  088899","customerNo":"12345678901234567890","virtualAccountNo":"  08889912345678901234567890"}
```

#### 2. Asymmetric Signature

**When to use:**
- Get Token B2B
- Get Token B2B2C

**Components required:**
- `privateKey` - Merchant's RSA private key
- `HTTPMethod` - HTTP method of the request
- `endpointURL` - Request target path
- `Timestamp` - Same as X-TIMESTAMP

**StringToSign Formula:**
```
HTTPMethod + ":" + EndpointUrl + ":" + Lowercase(HexEncode(SHA256(minify(RequestBody)))) + ":" + Timestamp
```

**Note:** No AccessToken required for Asymmetric signature.

**Signature Generation:**
```
SHA256withRSA(privateKey, stringToSign)
```

**Header Format:**
```
X-Signature: <base64-encoded-rsa-signature>
```

**RSA Key Generation:**
```bash
# Generate private key
openssl genrsa -out private.key 2048

# Set passphrase
openssl pkcs8 -topk8 -inform PEM -outform PEM -in private.key -out pkcs8.key -v1 PBE-SHA1-3DES

# Generate public key
openssl rsa -in private.key -outform PEM -pubout -out public.pem
```

---

## HTTP Method Differences

### GET Method (Non-SNAP)

For API using GET method (e.g., Check Status API):

**Signature components:**
```
Client-Id:MCH-0001-10791114622547\n
Request-Id:d895fb53-479c-4f77-a76a-ab81b40d77cb\n
Request-Timestamp:2020-08-11T08:45:42Z\n
Request-Target:/orders/v1/status/INV-123123-12313
```

**Key difference:**
- NO Digest component included
- Only 4 components instead of 5

### POST Method (Non-SNAP)

For API using POST method:

**Signature components:**
```
Client-Id:MCH-0001-10791114622547\n
Request-Id:cc682442-6c22-493e-8121-b9ef6b3fa728\n
Request-Timestamp:2020-08-11T08:45:42Z\n
Request-Target:/doku-virtual-account/v2/payment-code\n
Digest:5WIYK2TJg6iiZ0d5v4IXSR0EkYEkYOezJIma3Ufli5s=
```

**Key difference:**
- Includes Digest component (SHA-256 of JSON body)

---

## Request-Target Path Logic

The `Request-Target` value depends on who is sending the request:

### When Merchant Hits DOKU Endpoints
- `Request-Target` = Path of the DOKU API being hit
- **Example:** `https://api.doku.com/doku-virtual-account/v2/payment-code`
- **Request-Target value:** `/doku-virtual-account/v2/payment-code`

### When DOKU Hits Merchant Endpoints (HTTP Notification / Inquiry Request)
- `Request-Target` = Path of merchant's Notification URL or Inquiry URL
- **Example:** `https://yourdomain.com/payments/notifications`
- **Request-Target value:** `/payments/notifications`

---

## Complete Example Flow

### Non-SNAP POST Request Example

**Request Details:**
```
Method: POST
URL: https://api-sandbox.doku.com/doku-virtual-account/v2/payment-code
Client-Id: MCH-0001-10791114622547
Request-Id: cc682442-6c22-493e-8121-b9ef6b3fa728
Request-Timestamp: 2020-08-11T08:45:42Z
Secret Key: YOUR_SECRET_KEY
```

**JSON Body:**
```json
{
  "partnerServiceId": "088899",
  "customerNo": "12345678901234567890",
  "virtualAccountNo": "08889912345678901234567890"
}
```

**Step-by-step signature generation:**
1. Minify JSON body: `{"partnerServiceId":"088899","customerNo":"12345678901234567890","virtualAccountNo":"08889912345678901234567890"}`
2. Calculate SHA256: `3274fab8dac896837b106a16da2a974e7e65142dcecb4b768ef0294102838977`
3. Convert to Base64: `5WIYK2TJg6iiZ0d5v4IXSR0EkYEkYOezJIma3Ufli5s=` → This is the Digest
4. Create string to sign:
```
Client-Id:MCH-0001-10791114622547\n
Request-Id:cc682442-6c22-493e-8121-b9ef6b3fa728\n
Request-Timestamp:2020-08-11T08:45:42Z\n
Request-Target:/doku-virtual-account/v2/payment-code\n
Digest:5WIYK2TJg6iiZ0d5v4IXSR0EkYEkYOezJIma3Ufli5s=
```
5. Generate HMAC-SHA256 using Secret Key
6. Result: `OvIRJs/jH8BIcGsktr4d8nnYtxY6E0Uzdm9d1GVgv5s=`
7. Final header: `X-Signature: HMACSHA256=OvIRJs/jH8BIcGsktr4d8nnYtxY6E0Uzdm9d1GVgv5s=`

---

## Key Algorithms Summary

| Implementation | Algorithm | Key | Input | Output Format |
|----------------|-----------|-----|-------|---------------|
| **Non-SNAP** | HMAC-SHA256 | Secret Key | Components + Digest | Base64 + `HMACSHA256=` prefix |
| **SNAP Symmetric** | HMAC-SHA512 | clientSecret | stringToSign | Base64 |
| **SNAP Asymmetric** | SHA256withRSA | privateKey | stringToSign | Base64 |

---

## Important Notes

1. **Escape Character**: Use `\n` (newline escape) between components, NOT actual newlines in the calculation string

2. **No Trailing Character**: Don't add `\n` at the end of the signature string

3. **JSON Minification**: Remove all whitespace from JSON before hashing (essential for consistent hash)

4. **Lowercase Hex**: For SNAP implementations, hex-encoded SHA256 must be lowercase

5. **Request-Target**: Always use the URL path only, NOT the full URL

6. **Digest**: Only for POST method with JSON body. Not for GET requests.

7. **Timestamp Format**: UTC format, typically ISO 8601 (e.g., `2020-08-11T08:45:42Z`)

---

## Related Documentation

-_NON-SNAP Signature Component from Request Header_
- SNAP Symmetric Signature
- SNAP Asymmetric Signature
- Signature from API Get Method

---

*Last updated: 2026-03-10*
*Extracted from: https://developers.doku.com/get-started-with-doku-api/signature-component*
