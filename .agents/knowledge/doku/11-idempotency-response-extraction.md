# 11. Idempotency Request and Response Code Standards Extraction

## Overview

This document extracts comprehensive Idempotency Request and Response Code standards from DOKU API Get Started section, covering Request-Id header usage, idempotency implementation rules, HTTP status code mappings, and error response structures.

**Key URLs Extracted:**
- https://developers.doku.com/get-started-with-doku-api/idempotency-request
- https://developers.doku.com/get-started-with-doku-api/response-code
- https://developers.doku.com/get-started-with-doku-api/response-code/http-status-and-case-code

---

## Idempotency Request Implementation

### What is Idempotency?

Idempotency is a concept where a request can be sent multiple times with the same result as the first request, meaning the system only performs one process for identical requests.

A request is identical if it is sent with the **same request-id**. However, the implementation may differ in other systems - for example, for processing transactions, additional parameters such as "order-no, amount" may be required to determine if a request is identical.

### How Idempotency Works

Idempotency ensures that duplicate requests (same request-id and same request body) will only be processed once, with subsequent requests returning the original response with HTTP Status Code 409 Conflict.

### Guidance for Idempotency Key

> **IDEMPOTENCY KEY IN DOKU**
>
> We make `idempotency key` in our system is `Request ID`

To implement idempotency in DOKU API, you must do below:

1. **Every API Request must send unique `request ID`**
2. **If something happens on Merchant Side and merchant can't get response, then merchant send request again with same request ID and same Request Body, DOKU system will send the same Response body with HTTP Status Code 409 Conflict**

### Key Principle

**Request-Id acts as the Idempotency-Key in DOKU API.**

When a request is received by DOKU:
- If Request-Id is NEW → Process the transaction
- If Request-Id is DUPLICATE → Return HTTP 409 Conflict with original response body
- This allows safe retries when network connections fail

### Request-Id Header Usage

**Header:**
```
Request-Id: <unique-guid-string>
```

**Characteristics:**
- Must be unique per request (UUID recommended)
- String format, max 128 characters
- Used for idempotency tracking
- Used for retry safety

**Example:**
```
Request-Id: a438194b-ed79-421a-adb6-062496b08c7b
```

### Best Practices for Request-Id Generation

1. **Use UUID/GUID format** for uniqueness guarantee
2. **Store Request-Id with transaction** for correlation
3. **Include in all retry attempts** with same request body
4. **Validate Request-Id format** before sending to DOKU

---

## Response Code Standardized Mappings

DOKU uses a structured response code system with HTTP Status Codes and Case Codes to indicate transaction outcomes.

### Response Categories

| Category | Description |
|----------|-------------|
| **Success** | Transaction completed successfully (200-series HTTP status) |
| **Pending** | Transaction awaiting completion (202-series HTTP status) |
| **Failed** | Transaction failed (400-series HTTP status) |

### HTTP Status Code Mappings

| HTTP Status | Case Code Pattern | State | Description |
|-------------|-------------------|-------|-------------|
| `200` | 00 | SUCCESS | Request processed successfully |
| `202` | 00 | PENDING | Request in progress, awaiting completion |
| `400` | 00-99 | FAILED | Bad request, validation errors |
| `401` | 00-99 | FAILED | Unauthorized access |
| `403` | 00-99 | FAILED | Transaction forbidden |
| `404` | 00-99 | FAILED | Resource not found |
| `409` | 00 | FAILED/CONFLICT | Duplicate request (idempotency) |
| `429` | 00 | FAILED | Too many requests |
| `500` | 00-01 | FAILED | Internal server error |

### Case Code Pattern

All response codes follow the pattern: **`[HTTP_STATUS][XX]`**

Where `[HTTP_STATUS]` is the first two digits (400, 401, 403, etc.) and `[XX]` is the specific case code.

---

## HTTP Status Codes by Payment Method

### 1. Virtual Account

| HTTP Status Code | Case Code | Response Message | Description |
|------------------|-----------|------------------|-------------|
| 400XX | 00 | Bad Request | General request failed error, including message parsing failed |
| 400XX | 01 | Invalid Field Format {field name} | Invalid format |
| 400XX | 02 | Invalid Mandatory Field {field name} | Missing or invalid format on mandatory field |
| 401XX | 00 | Unauthorized. [reason] | General unauthorized error |
| 401XX | 01 | Invalid Token (B2B) | Token found in request is invalid |
| 401XX | 03 | Token Not Found (B2B) | Token not found in the system |

### 2. Credit Card

#### Acquirer Response Codes (ECode)

| ECode | Description | Category | Recommended Action |
|-------|-------------|----------|-------------------|
| `00` | Approved or completed successfully | Issuer approved | - |
| `01` | Refer to card issuer, Contact card issuer | Generic response codes | Try again later |
| `02` | Refer to card issuer - Special conditions | Generic response codes | Try again later |
| `03` | Invalid merchant | Issuer cannot approve at this time | Do not try again |
| `04` | Pick up card (no fraud) | Issuer will never approve | Do not try again |
| `05` | Do not honor | Generic response codes | Try again later |
| `51` | Insufficient funds | Issuer cannot approve at this time | Try again later |
| `54` | Expired card | Issuer cannot approve based on details provided | Do not try again |
| `55` | Incorrect PIN | Issuer cannot approve based on details provided | Do not try again |
| `57` | Transaction not permitted to cardholder | Issuer will never approve | Do not try again |
| `61` | Exceeds withdrawal amount limits | Issuer cannot approve at this time | Try again later |
| `65` | Exceeds withdrawal frequency limit | Issuer cannot approve at this time | Try again later |
| `75` | Allowable PIN tries exceeded | Issuer cannot approve at this time | Try again later |
| `91` | Issuer or switch is inoperative | Issuer cannot approve at this time | Try again later |
| `96` | System malfunction | Issuer cannot approve at this time | Try again later |
| `94` | Duplicate transmission / invoice | Generic response codes | Do not try again |
| `RJ` | Decision Black List CC | Issuer cannot approve based on details provided | Do not try again |
| `DA` | Declined Authentication | Issuer cannot approve at this time | Do not try again |
| `TO` | Timeout | Issuer cannot approve at this time | Try again later |

#### DOKU Error Codes (Non-Acquirer)

| Error Code | Description |
|------------|-------------|
| `INVALID_PARAMETER` | One or more parameter may be invalid in format, length, or missing |
| `INVALID_BIN_NUMBER` | BIN Number(first 6 or 8 digit of card number) is invalid |
| `INVALID_TOKEN` | Token is Invalid |
| `MID_TID_NOT_EXIST` | DOKU cannot route the transaction to any of the MID owned by merchant |
| `PAYMENT_FAILED` | Generic Error Code |
| `THREE_D_SECURE_ENROLLMENT_FAILED` | Check 3DS failed during card enrollment process |
| `THREE_D_SECURE_AUTHENTICATION_FAILED` | Check 3DS failed during card authentication process |
| `BLOCKED_ECI` | Check 3DS Process completed but resulted in forbidden ECI (not 02 or 5) |
| `MERCHANT_INSTALLMENT_NOT_EXIST` | Merchant doesnt have installment Compatible MID to process given card |
| `FRAUD_DETECTED` | Payment Rejected because of Suspected Fraud |
| `MERCHANT_NOT_ALLOWED` | Merchant might be suspended or Inactive |
| `CARD_NUMBER_COUNTRY_IS_BLOCKED` | Card's issuer country is blocked |
| `AMOUNT_CAPTURE_EXCEED_AUTHORIZE` | Capture amount is higher than authorized amount |
| `AUTHORIZATION_FAILED` | Generic Response Code |
| `CARD_NUMBER_BRAND_IS_BLOCKED` | Card's Brand is not allowed |
| `CARD_NUMBER_BIN_IS_BLOCKED` | Card BIN number is blocked |
| `TIME_OUT` | Timeout |
| `BIN_NOT_ALLOWED_BY_MERCHANT` | BIN is blocked by merchant's bin blocking rule |
| `ACQUIRER_NOT_FOUND` | Acquirer not found (for installment transaction) |
| `SETTLEMENT_IS_ON_GOING` | Unable process the transaction due to pending settlement |

#### DOKU JS Response Code (/collect-card-data)

| HTTP Status | Condition | Error Code | Response Structure |
|-------------|-----------|------------|-------------------|
| 200 OK | 3D Secure authentication required | - | `{ "message": "<msg>", "session_id": "<id>", "requires_action": true, "action_url": "<3ds_url>", "authentication_id": "<auth_id>" }` |
| 200 OK | Non-3DS payment successful | - | `{ "message": "<success_msg>", "session_id": "<id>", "requires_action": true, "action_url": "<callback_url>" }` |
| 200 OK | Non-3DS payment failed | - | `{ "message": "<failed_msg>", "session_id": "<id>", "requires_action": false, "action_url": "<failed_url>" }` |
| 400 Bad Request | Session ID not found | `DATA_NOT_FOUND` | `{ "error": { "code": "DATA_NOT_FOUND", "message": "Invalid Session Id", "type": "Data Not Found" } }` |
| 400 Bad Request | Failed to decrypt card data | `INVALID_PARAMETER` | `{ "error": { "code": "INVALID_PARAMETER", "message": "Failed Decrypt Credit Card Data", "type": "Invalid Parameter" } }` |

### 3. E-Wallet (ShopeePay, DANA, OVO)

#### Common E-Wallet Response Codes

| HTTP Status Code | Case Code | Error Message | Meaning |
|------------------|-----------|---------------|---------|
| 200XX | 00 | Successful | Request processed successfully |
| 202XX | 00 | Request In Progress | Transaction pending completion |
| 400XX | 00 | Bad Request | General validation error |
| 400XX | 01 | Invalid Field Format {param} | Invalid field format |
| 400XX | 02 | Invalid Mandatory Field {param} | Missing mandatory field |
| 401XX | 00 | Unauthorized {param} | Authentication failed |
| 401XX | 01 | Invalid Token B2B | B2B Token invalid |
| 401XX | 02 | Invalid Customer Token | Customer token invalid |
| 401XX | 03 | Token not found B2B | B2B Token not found |
| 401XX | 04 | Customer token not found | Customer token not found |
| 403XX | 00 | Transacction Expired | Transaction expired |
| 403XX | 01 | Feature Not Allowed | Feature disabled |
| 403XX | 02 | Exceeds Transaction Amount Limit | Amount exceeds limit |
| 403XX | 05 | Do Not Honor | Card issuer declined |
| 403XX | 14 | Insufficient Funds | Insufficient balance |
| 404XX | 00 | Invalid Transaction Status | Transaction status invalid |
| 404XX | 01 | Transaction Not Found | Transaction not found |
| 404XX | 08 | Invalid Merchant | Merchant not found |
| 409XX | 00 | Conflict | Duplicate request |
| 409XX | 01 | Duplicate partnerReferenceNo | Duplicate reference number |
| 429XX | 00 | Too Many Requests | Rate limit exceeded |
| 500XX | 00 | General Error | Internal error |
| 500XX | 01 | Internal Server Error | Server error |
| 504XX | 00 | Timeout | Request timeout |

### 4. Direct Debit

| HTTP Status Code | Case Code | Error Message | Meaning |
|------------------|-----------|---------------|---------|
| 200XX | 00 | Successful | Request processed successfully |
| 400XX | 00 | Bad Request | Validation error |
| 400XX | 01 | Invalid Field Format {field name} | Invalid format |
| 400XX | 02 | Invalid Mandatory Field {field name} | Missing field |
| 401XX | 00 | Unauthorized. [reason] | Authentication failed |
| 401XX | 01 | Invalid Token (B2B) | B2B Token invalid |
| 401XX | 02 | Invalid Customer Token | Customer token invalid |
| 401XX | 04 | Customer Token Not Found | Customer token not found |
| 403XX | 02 | Exceeds Transaction Amount Limit | Amount too high |
| 403XX | 05 | Do Not Honor | Issuer declined |
| 403XX | 14 | Insufficient Funds | Insufficient balance |
| 403XX | 15 | Transaction Not Permitted. [reason] | Not allowed |
| 404XX | 00 | Invalid Transaction Status | Invalid status |
| 404XX | 01 | Transaction Not Found | Not found |
| 404XX | 08 | Invalid Merchant | Invalid merchant |
| 404XX | 18 | Inconsistent Request | Inconsistent data |
| 429XX | 00 | Too Many Requests | Rate limit |
| 500XX | 00 | General Error | Internal error |
| 500XX | 01 | Internal Server Error | Server error |

### 5. QRIS

#### Generate QR Response Codes

| HTTP Status Code | Case Code | Error Messages |
|------------------|-----------|----------------|
| 200XX | 00 | Request has been processed successfully |
| 400XX | 01 | Invalid Field Format (name_field) |
| 400XX | 02 | Invalid Mandatory Field (name_field) |
| 401XX | 00 | Unauthorized . Signature Not Match |
| 401XX | 00 | Unauthorized . Unknown Client |
| 401XX | 01 | Access Token Invalid (B2B) |
| 404XX | 08 | Invalid Merchant |
| 404XX | 18 | Inconsistent Request |
| 409XX | 00 | Conflict |

#### Decode QR Response Codes

| HTTP Status Code | Case Code | Error Messages |
|------------------|-----------|----------------|
| 200XX | 00 | Request has been processed successfully |
| 400XX | 00 | Parsing Error |
| 400XX | 01 | Invalid Field Format (name_field) |
| 400XX | 02 | Invalid Mandatory Field (name_field) |
| 401XX | 00 | Unauthorized . Signature Not Match |
| 401XX | 00 | Unauthorized . Unknown Client |
| 401XX | 01 | Access Token Invalid (B2B) |
| 409XX | 00 | Conflict |

#### Payment QR Response Codes

| HTTP Status Code | Case Code | Error Messages |
|------------------|-----------|----------------|
| 200XX | 00 | Request has been processed successfully |
| 400XX | 00 | Parsing Error |
| 400XX | 01 | Invalid Field Format (name_field) |
| 400XX | 01 | Amount not match |
| 400XX | 01 | feeAmount not match |
| 401XX | 00 | Unauthorized . Signature Not Match |
| 401XX | 00 | Unauthorized . Unknown Client |
| 401XX | 01 | Access Token Invalid (B2B) |
| 409XX | 00 | Conflict |

### 6. Kirim DOKU Payout

| HTTP Code | Response Code | Response Message | Description | Status |
|-----------|---------------| ----------------|-------------|--------|
| 200 | 2004200 | Successful | Successful | Success |
| 400 | 4004200 | Bad Request | General request failed error | Failed |
| 400 | 4004211 | Quantity is not valid | Invalid quantity | Failed |
| 400 | 4004212 | Email format is not valid | Invalid email | Failed |
| 400 | 4004213 | Numeric format type is not valid | Invalid numeric | Failed |
| 400 | 4004214 | Field length exceed | Field too long | Failed |
| 400 | 4004215 | Value is required | Missing required field | Failed |
| 400 | 4004216 | Email address is already registered | Duplicate email | Failed |
| 400 | 4004217 | Invalid email verification code | Invalid code | Failed |
| 401 | 4014200 | Unauthorized | Authentication failed | Failed |
| 404 | 4044200 | Data not found | Resource not found | Failed |
| 404 | 4044201 | Currency is not supported | Unsupported currency | Failed |
| 404 | 4044202 | Bank code is not found | Invalid bank code | Failed |
| 409 | 4094200 | There is a conflict | Duplicate request | Failed |
| 429 | 4294200 | Too many requests | Rate limited | Failed |
| 500 | 5004200 | Internal Server Error | Server error | Failed |
| 500 | 5004211 | Service unavailable | Service unavailable | Failed |

---

## Error Response JSON Structure

### Standard Error Response Format

```json
{
  "error": {
    "code": "<ERROR_CODE>",
    "message": "<Detailed error message>",
    "type": "<Error type category>"
  }
}
```

### Example Error Responses

#### 400 Bad Request (Invalid Parameter)
```json
{
  "error": {
    "code": "INVALID_PARAMETER",
    "message": "Field 'invoice_number' is required",
    "type": "Invalid Parameter"
  }
}
```

#### 400 Bad Request (Data Not Found)
```json
{
  "error": {
    "code": "DATA_NOT_FOUND",
    "message": "Transaction not found",
    "type": "Data Not Found"
  }
}
```

#### 409 Conflict (Duplicate Request)
```json
{
  "error": {
    "code": "CONFLICT",
    "message": "Duplicate request",
    "type": "Conflict"
  }
}
```

### DOKU JS Error Response Format

#### Error Response Structure
```json
{
  "error": {
    "code": "<ERROR_CODE>",
    "message": "<Error description>",
    "type": "<Error type>"
  }
}
```

#### Example (Session Not Found)
```json
{
  "error": {
    "code": "DATA_NOT_FOUND",
    "message": "Invalid Session Id",
    "type": "Data Not Found"
  }
}
```

#### Example (Card BIN Blocked)
```json
{
  "error": {
    "code": "CARD_NUMBER_BIN_IS_BLOCKED",
    "message": "Card Number Bin Is Blocked",
    "type": "Card Number Bin Is Blocked"
  }
}
```

---

## Category Guide for Credit Card Decline Codes

TheCredit Card response codes are grouped by category to guide appropriate merchant actions:

### 1. Issuer Will Never Approve

Indicates there is no circumstance in which the issuer will approve.

**Recommended action: DO NOT try again.**

Codes include:
- Pick up card (lost/stolen)
- Invalid merchant
- Invalid card number
- Closed account
- Transaction not permitted
- Stop Payment Order

### 2. Issuer Cannot Approve at This Time

Indicates the issuer may approve, but cannot do so at that time.

**Recommended action: Try again later.**

Codes include:
- Insufficient funds
- Expiry date issues
- Exceeds amount limits
- System malfunction
- Host unavailable

### 3. Issuer Cannot Approve Based on Details Provided

Indicates the issuer cannot approve based on the details provided.

**Recommended action: Provide updated or additional information.**

Codes include:
- Incorrect PIN
- Card blocked for usage
- Fraud detection
- Invalid CVV

### 4. Generic Response Codes

Other decline codes not listed, many of which are not explained by the issuers.

**Recommended action: Try again later**

Codes include:
- Timeout
- Duplicate transmission
- Format errors

---

## Idempotency Request Implementation Checklist

For merchants implementing idempotency:

- [ ] Generate unique Request-Id for each API request (UUID format recommended)
- [ ] Store Request-Id with transaction record for correlation
- [ ] Include Request-Id header in all requests to DOKU API
- [ ] Use same Request-Id for retry requests with identical body
- [ ] Handle HTTP 409 Conflict response (duplicate request detected)
- [ ] Log all Request-Id values for audit trail
- [ ] Validate Request-Id format before sending to DOKU
- [ ] Do NOT reuse Request-Id for different transactions
- [ ] Implement exponential backoff for retries (max 3 retries)
- [ ] Parse HTTP 409 response and extract original response body

---

## Request-Id vs Idempotency-Key Terminology

**Important:** DOKU uses the term **Request-Id** as the idempotency key mechanism.

| Concept | DOKU Implementation |
|---------|---------------------|
| Idempotency Key | `Request-Id` header |
| Purpose | Prevent duplicate transaction processing |
| Format | String (UUID recommended) |
| Max Length | 128 characters |
| Uniqueness | Must be unique per request |
| Retry Behavior | Same Request-Id + Same Body = HTTP 409 |

---

## Summary of Key Response Codes by State

### Success States

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 200 | 00 | All | Request processed successfully |
| 200 | 00 | Virtual Account | Payment successful |
| 200 | 00 | QRIS | QR request processed successfully |
| 200 | 2004200 | Kirim DOKU | Payout successful |

### Pending States

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 202 | 00 | E-Wallet | Request in progress |
| 202 | 00 | Direct Debit | Transaction pending |

### Failed States (Validation)

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 400 | 00 | All | Bad request / validation error |
| 400 | 01 | All | Invalid field format |
| 400 | 02 | All | Invalid mandatory field |
| 400 | 4004200 | Kirim DOKU | Bad request |

### Failed States (Unauthorized)

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 401 | 00 | All | Unauthorized |
| 401 | 01 | All | Invalid token (B2B) |
| 401 | 02 | E-Wallet | Invalid customer token |
| 401 | 03 | Virtual Account | Token not found |

### Failed States (Conflict/Duplicate)

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 409 | 00 | All | Conflict (idempotency duplicate) |
| 409 | 00 | QRIS | Conflict |
| 409 | 00 | Kirim DOKU | Duplicate request |

### Failed States (Rate Limiting)

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 429 | 00 | All | Too many requests |
| 429 | 00 | E-Wallet | Rate limit exceeded |

### Failed States (Server Errors)

| HTTP Status | Case Code | Payment Method | Description |
|-------------|-----------|----------------|-------------|
| 500 | 00 | All | General error |
| 500 | 01 | All | Internal server error |
| 500 | 00 | Kirim DOKU | Internal server error |

---

## Implementation Notes

### Sending Request-Id Header

**HTTP Header:**
```
Request-Id: a438194b-ed79-421a-adb6-062496b08c7b
```

**Example cURL:**
```bash
curl -X POST https://api-sandbox.doku.com/orders/v1.0/transfer-va/create \
  -H "Client-Id: MCH-0001-10791114622547" \
  -H "Request-Id: a438194b-ed79-421a-adb6-062496b08c7b" \
  -H "Request-Timestamp: 2026-03-10T12:00:00Z" \
  -H "Signature: HMACSHA256=<signature>" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 150000,
    "order": {
      "invoice_number": "INV-20260310-0001"
    }
  }'
```

### Handling Duplicate Request Response

When DOKU returns HTTP 409 Conflict:

1. **Extract original response body** from the 409 response
2. **Extract Request-Id** from original request
3. **Do NOT retry** with same Request-Id
4. **Update transaction status** with response from 409 body
5. **Log duplicate detection** for auditing

**HTTP 409 Response Example:**
```
HTTP/1.1 409 Conflict
Request-Id: a438194b-ed79-421a-adb6-062496b08c7b
Content-Type: application/json

{
  "order": {
    "invoice_number": "INV-20260310-0001",
    "amount": 150000
  },
  "transaction": {
    "status": "SUCCESS",
    "date": "2026-03-10T12:00:05Z"
  },
  "response_code": "2002600",
  "response_message": "Successful"
}
```

---

*Last updated: 2026-03-10*
