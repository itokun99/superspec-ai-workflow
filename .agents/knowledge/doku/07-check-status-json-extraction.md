# 07. Check Status API Payloads Extraction

## Overview

This document details the Check Status API implementations for DOKU payment processing. It covers both Non-SNAP and SNAP API versions, transaction status mappings, idempotency key implementation, and cronjob fallback usage patterns.

## 1. Non-SNAP Check Status API (Standard Flow)

### API Endpoint

| Environment | URL |
|-------------|-----|
| **Sandbox** | `GET https://api-sandbox.doku.com/orders/v1/status/{{order.invoice_number OR Request-Id}}` |
| **Production** | `GET https://api.doku.com/orders/v1/status/{{order.invoice_number OR Request-Id}}` |

**Identifier**: Use `order.invoice_number` (merchant invoice number) or `Request-Id` (unique request identifier)

### Request Headers

| Parameter | Description | Example |
|-----------|-------------|---------|
| `Client-Id` | Client ID retrieved from DOKU Back Office | `MCH-0001-10791114622547` |
| `Request-Id` | Unique random string (max 128 chars) to prevent duplicate requests | `e71fe02a-bfef-4af9-a6f6-2cf1f03b00e7` |
| `Request-Timestamp` | UTC time in ISO8601 format | `2020-11-18T08:45:42Z` |
| `Signature` | HMACSHA256 signature for authentication | `HMACSHA256=vl9DBTX5KhEiXmnpOD0TSm8PYQknuHPdyHSTSc3W6Ps=` |

**Signature Generation**: For GET method, no Digest is required. Use standard signature generation formula.

### Transaction Status Mapping

| Status | Description | Final Status | Merchant Action | Applicable Channels |
|--------|-------------|--------------|-----------------|---------------------|
| `PENDING` | Waiting for customer payment | NO | Wait for webhook or call Check Status | VIRTUAL_ACCOUNT, ONLINE_TO_OFFLINE, CREDIT_CARD_AUTHORIZE, PAYLATER, EWALLET |
| `SUCCESS` | Customer completed payment | YES | - | All Channels |
| `FAILED` | Payment failed | NO | Generate new payment request | VIRTUAL_ACCOUNT, CREDIT_CARD, DIRECT_DEBIT, E_MONEY, PAYLATER |
| `EXPIRED` | Due date exceeded | YES | Generate new payment request | VIRTUAL_ACCOUNT, ONLINE_TO_OFFLINE, PAYLATER |
| `REFUNDED` | Funds refunded to merchant | YES | - | CREDIT CARD, E_MONEY, PAYLATER |
| `TIMEOUT` | Transaction timeout | NO | Call Check Status for final status | E_MONEY |
| `REDIRECT` | Waiting for acquirer verification | NO | Wait for webhook or call Check Status | CREDIT_CARD |

**Important Note**: Wait at least **60 seconds after payment completion** before calling Check Status API.

### Response Fields (Universal)

| Parameter | Type | Description |
|-----------|------|-------------|
| `service.id` | string | Service type (VIRTUAL_ACCOUNT, ONLINE_TO_OFFLINE, EMONEY, etc.) |
| `acquirer.id` | string | Acquirer name (BCA, MANDIRI, SHOPEE_PAY, etc.) |
| `channel.id` | string | Specific channel ID |
| `transaction.status` | string | Payment status (PENDING, SUCCESS, FAILED, EXPIRED, REFUNDED, TIMEOUT, REDIRECT) |
| `transaction.date` | string | Completion timestamp in ISO 8601 format |
| `transaction.original_request_id` | string | The request ID from payment initiation |
| `order.invoice_number` | string | Merchant's invoice number |
| `order.amount` | string | Payment amount |

## 2. SNAP Check Status API (Transfer VA)

### API Endpoint

| Environment | URL | Method |
|-------------|-----|--------|
| **Sandbox** | `POST https://api-sandbox.doku.com/orders/v1.0/transfer-va/status` | POST |
| **Production** | `POST https://api.doku.com/orders/v1.0/transfer-va/status` | POST |

### Request Headers

| Parameter | Description | Example |
|-----------|-------------|---------|
| `X-TIMESTAMP` | Client local time (YYYY-MM-DDTHH:mm:ssZD format) | `2020-12-21T14:56:11+07:00` |
| `X-SIGNATURE` | HMAC_SHA512 signature with access token | `ieNOENDdN4MnectGytx5UvmOfASZ2oGWMCJ8gVqkw3tB98ofgY9cbxSeY4IYoYeoKs+0QP4h8BTBhemlfeXp1w==` |
| `X-PARTNER-ID` | Client ID from DOKU | `82150823919040624621823174737537` |
| `X-EXTERNAL-ID` | Reference number (unique per day / Request ID) | `41807553358950093184162180797837` |
| `Authorization` | Bearer access token | `Bearer gp9HjjEj813Y9JGoqwOeOPWbnt4CUpvIJbU1mMU4a11MNDZ7Sg5u9a` |
| `Content-Type` | Application JSON | `application/json` |

**Signature Formula**: `HMAC_SHA512(clientSecret, stringToSign)` where `stringToSign = HTTPMethod + ":" + EndpointUrl + ":" + AccessToken + ":" + Lowercase(HexEncode(SHA-256(minify(RequestBody)))) + ":" + TimeStamp`

### Request Body Fields

| Parameter | Type | Mandatory | Description |
|-----------|------|-----------|-------------|
| `partnerServiceId` | string (8) | Yes | Derivative of X-PARTNER-ID, 8-digit left-padded |
| `customerNo` | string (20) | Yes | Unique number (up to 20 digits) |
| `virtualAccountNo` | string (28) | Yes | partnerServiceId + customerNo |
| `inquiryRequestId` | string (128) | Conditional | Unique identifier from Inquiry (if not sent, returns array of transactions) |
| `paymentRequestId` | string (128) | Optional | Unique identifier for payment (Mandatory if payment happened) |
| `additionalInfo` | object | Optional | Additional information |

### Response Format

```json
{
    "responseCode": "2002600",
    "responseMessage": "Successful",
    "virtualAccountData": {
        "paymentFlagReason": {
            "english": "Pending",
            "indonesia": "Belum Terbayar"
        },
        "partnerServiceId": "   12345",
        "customerNo": "70020000342",
        "virtualAccountNo": "   1234570020000342",
        "paidAmount": {
            "value": "200000.00",
            "currency": "IDR"
        },
        "billDetails": [
            {
                "billAmount": {
                    "value": "200000.00",
                    "currency": "IDR"
                }
            }
        ]
    },
    "additionalInfo": {
        "acquirer": {
            "id": "BRI"
        },
        "trxId": "Testjess12345"
    }
}
```

## 3. SNAP Check Status API (Direct Debit)

### API Endpoint

| Environment | URL | Method |
|-------------|-----|--------|
| **Sandbox** | `POST https://api-sandbox.doku.com/orders/v1.0/debit/status` | POST |
| **Production** | `POST https://api.doku.com/orders/v1.0/debit/status` | POST |

### Request Body Fields

| Parameter | Type | Mandatory | Description |
|-----------|------|-----------|-------------|
| `originalPartnerReferenceNo` | string | Optional | Original transaction ID on service consumer system |
| `originalReferenceNo` | string | Optional | Original transaction ID on service provider system |
| `originalExternalId` | string | Optional | Original External-ID from header |
| `serviceCode` | string | Yes | API type indicator: `55` for Check Status API |
| `transactionDate` | string | Optional | ISO 8601 timestamp |
| `amount` | object | Optional | {value, currency} |
| `merchantId` | string | Optional | Unique merchant identifier |
| `subMerchantId` | string | Optional | Sub merchant ID |
| `externalStoreId` | string | Optional | External store ID |
| `additionalInfo` | object | Optional | Additional information (deviceId, channel, etc.) |

### Response Format

```json
{
   "responseCode":"2005500",
   "responseMessage":"Request has been processed successfully",
   "originalPartnerReferenceNo":"2020102900000000000001",
   "originalReferenceNo":"2020102977770000000009",
   "approvalCode":"201039000200",
   "originalExternalId":"30443786930722726463280097920912",
   "serviceCode":"55",
   "latestTransactionStatus":"00",
   "transactionStatusDesc":"success",
   "originalResponseCode":"2005500",
   "originalResponseMessage":"Request has been processed successfully",
   "sessionId":"883737GHY8839",
   "requestID":"3763773",
   "refundHistory":[
      {
         "refundNo":"96194816941239812",
         "partnerReferenceNo":"239850918204981205970",
         "refundAmount":{
            "value":"12345678.00",
            "currency":"IDR"
         },
         "refundStatus":"00",
         "refundDate":"2020-12-23T07:44:16+07:00",
         "reason":"Customer Complain"
      }
   ],
   "transAmount":{
      "value":"112345678.00",
      "currency":"IDR"
   },
   "feeAmount":{
      "value":"112345678.00",
      "currency":"IDR"
   },
   "paidTime":"2020-12-21T14:56:11+07:00",
   "additionalInfo":{
      "deviceId":"12345679237",
      "channel":"mobilephone"
   }
}
```

### Transaction Status Codes (Direct Debit)

| Code | Description |
|------|-------------|
| `00` | Success |
| `01` | Initiated |
| `02` | Paying |
| `03` | Pending |
| `04` | Refunded |
| `05` | Canceled |
| `06` | Failed |
| `07` | Not Found |

## 4. Idempotency-Key Implementation

### How Idempotency Works

Idempotency allows the same request to be sent multiple times with the same result. The system processes only one instance of identical requests.

**Request Identity**: In DOKU's implementation, the **Idempotency Key is `Request-Id`** (same as X-EXTERNAL-ID).

### Implementation Requirements

1. **Unique Request-Id**: Every API request must send a unique Request-Id
2. **Idempotent Retry**: If the merchant doesn't receive a response, they can resend with:
   - Same Request-Id
   - Same Request Body
   - System responds with HTTP 409 Conflict and same response body

### Request-Id Header Details

| Parameter | Description | Example |
|-----------|-------------|---------|
| `Request-Id` | Unique random string (max 128 characters) generated from merchant side to protect duplicate request | `e71fe02a-bfef-4af9-a6f6-2cf1f03b00e7` |

### Idempotency Flow

```
[Merchant] --> [DOKU] with unique Request-Id
     |              |
     |              v
     |         Process Transaction
     |              |
     |              v
     |         Return Response
     |
     |--> [Connection Lost]
     |
     v
[Retry with SAME Request-Id]
     |
     v
[DOKU returns HTTP 409 with same response]
```

## 5. Cronjob Fallback for Transaction Status Monitoring

### Why Cronjob Fallback is Important

Cronjob monitoring serves as a **reliability safety net** for payment status verification when webhook notifications fail or are delayed.

### Cronjob Use Cases

1. **Webhook Retry Mechanism**: Verify transactions that didn't receive webhook notifications
2. **Orphaned Transactions**: Find transactions stuck in PENDING/FAILED status
3. **Periodic Reconciliation**: Compare local transaction records with DOKU records
4. **Customer Support**: Verify payment status when customers report issues

### Recommended Cronjob Schedule

- **Primary Check**: Every 5-15 minutes for recent transactions
- **Extended Check**: Every 1-4 hours for older transactions
- **Batch Process**: Daily reconciliation job (2:00 AM - 4:00 AM WIB off-peak)

### Cronjob Implementation Pattern

```python
# Pseudocode for DOKU Check Status Cronjob
def check_pending_transactions():
    # Query local database for PENDING transactions older than 60 seconds
    pending_txns = db.query_transactions(
        status='PENDING', 
        created_at__lt=datetime.now() - timedelta(seconds=60)
    )
    
    for txn in pending_txns:
        # Call Check Status API
        response = doku_api.check_status(
            invoice_number=txn.invoice_number,
            request_id=txn.request_id
        )
        
        if response.status == 'SUCCESS':
            # Update local transaction status
            txn.status = 'SUCCESS'
            txn.payment_date = response.transaction.date
            txn.save()
            
            # Trigger webhook handlers if needed
            trigger_payment_success_handlers(txn)
            
        elif response.status in ['EXPIRED', 'FAILED', 'TIMEOUT']:
            txn.status = response.status
            txn.save()
            
        # Log result for monitoring
        log_transaction_check(txn, response)
```

### Fallback Requirements

1. **60-Second Delay**: Always wait 60 seconds after payment before checking
2. **Rate Limiting**: Respect DOKU's rate limits (1 request per second)
3. **Idempotency**: Use same Request-Id for retries within same session
4. **Logging**: Record all check operations for audit trail
5. **Alerting**: Alert on consecutive failures for same transaction

## 6. Channel-Specific Response Examples

### Virtual Account (BCA)

```json
{
    "service": {
        "id": "VIRTUAL_ACCOUNT"
    },
    "acquirer": {
        "id": "BCA"
    },
    "channel": {
        "id": "VIRTUAL_ACCOUNT_BCA"
    },
    "transaction": {
        "status": "SUCCESS",
        "date": "2021-01-27T03:24:23Z",
        "original_request_id": "15022aab-444f-4b04-afa8-ddfce89432ec"
    },
    "order": {
        "invoice_number": "INV-20210124-0001",
        "amount": 150000
    },
    "virtual_account_info": {
        "virtual_account_number": "1900600000000046"
    },
    "virtual_account_payment": {
        "identifer": [
            {
                "name": "REQUEST_ID",
                "value": "7892931"
            },
            {
                "name": "REFERENCE",
                "value": "6769200"
            },
            {
                "name": "CHANNEL_TYPE",
                "value": "6010"
            }
        ]
    }
}
```

### Virtual Account (Mandiri)

```json
{
    "service": {
        "id": "VIRTUAL_ACCOUNT"
    },
    "acquirer": {
        "id": "BANK_MANDIRI"
    },
    "channel": {
        "id": "VIRTUAL_ACCOUNT_BANK_MANDIRI"
    },
    "transaction": {
        "status": "SUCCESS",
        "date": "2021-01-27T07:24:50Z",
        "original_request_id": "cc682442-6c22-493e-8121-b9ef6b3fa728"
    },
    "order": {
        "invoice_number": "INV-20210124-0001",
        "amount": 150000
    },
    "virtual_account_info": {
        "virtual_account_number": "8889940000000213"
    },
    "virtual_account_payment": {
        "identifier": [
            {
                "name": "TRANSACTION_ID",
                "value": "8341422"
            },
            {
                "name": "CHANNEL_ID",
                "value": "001"
            }
        ]
    }
}
```

### E-Wallet (DANA)

```json
{
    "order": {
        "invoice_number": "INV-1724393502",
        "amount": 1.00
    },
    "transaction": {
        "status": "SUCCESS",
        "type": "SALE",
        "date": "2024-08-23T06:11:52Z",
        "original_request_id": "3348ca8d-f82b-41ce-aeb1-5d7efe8cf309",
        "service_code": "54"
    },
    "acquirer": {
        "id": "DANA",
        "name": "DANA Snap Direct Debit"
    },
    "channel": {
        "id": "EMONEY_DANA"
    },
    "additional_info": {
        "supportDeepLinkCheckoutUrl": "false",
        "origin": {
            "product": "CHECKOUT",
            "source": "direct",
            "system": "mid-jokul-checkout-system",
            "apiFormat": "JOKUL"
        },
        "line_items": [
            {
                "name": "Very Long Name Which Is Very Loooooong",
                "price": "1",
                "quantity": 1.0
            }
        ],
        "orderTitle": "INV-1724393502",
        "account": {
            "accountNo": "http://doku.com/",
            "accountName": "http://doku.com/"
        },
        "channelId": "http://doku.com/"
    },
    "emoney_payment": {
        "status": "PENDING",
        "date": "20240823131152",
        "approval_code": "v6GZT6pvyHh1basLKudYvkQbpVSs6dvvtbFijLdinbyBSgGdEpCsWmMdgsuYVoT7",
        "response_code": "2005400",
        "response_message": "Success"
    },
    "emoney_configuration": {
        "sub_merchant_id": "test"
    }
}
```

### E-Wallet (ShopeePay)

```json
{
    "order": {
        "invoice_number": "INV-testCheckStatusShopeepay",
        "amount": 80003
    },
    "transaction": {
        "status": "SUCCESS",
        "date": "2024-08-23T04:34:58Z",
        "original_request_id": "e9dacd5d-3a63-4776-ac4a-fec9eb4b71a6"
    },
    "acquirer": {
        "id": "SHOPEE_PAY",
        "name": "Shopee Pay"
    },
    "channel": {
        "id": "EMONEY_SHOPEE_PAY"
    },
    "additional_info": {
        "origin": {
            "source": "direct",
            "system": "mid-jokul-checkout-system",
            "product": "CHECKOUT",
            "apiFormat": "JOKUL"
        },
        "line_items": [
            {
                "sku": "FF01",
                "url": "http://item-url.domain/",
                "name": "Fresh flowers",
                "type": "ABC",
                "price": "40003",
                "category": "others",
                "quantity": 1.0,
                "image_url": "http://image-url.domain/"
            }
        ],
        "allow_tenor": [0.0, 3.0, 6.0, 12.0],
        "doku_wallet_notify_url": "https://dw-notification.merchantdomain"
    },
    "shopeepay_payment": {
        "status": "SUCCESS",
        "date": "20240823113458",
        "identifier": [
            {
                "name": "PAYMENT_REFERENCE_ID",
                "value": "INV-testCheckStatusDANA"
            },
            {
                "name": "TRANSACTION_SN",
                "value": "7803086338142291260544613762532053068807260727842944261355953953"
            },
            {
                "name": "USER_ID_HASH",
                "value": "0272317754971626181110118654850459524546253866569833098069226095"
            }
        ]
    },
    "shopeepay_configuration": {
        "merchant_ext_id": "BRN-0234-1681288290275",
        "payment_return_url": "https://dashboard.doku.com/docs",
        "store_ext_id": "BRN-0234-1681288290275"
    }
}
```

### Convenience Store (Alfa)

```json
{
    "order": {
        "invoice_number": "INV-67220100000",
        "amount": 120000
    },
    "transaction": {
        "status": "SUCCESS",
        "date": "2021-12-29T02:37:35Z",
        "original_request_id": "INV-67220100000"
    },
    "service": {
        "id": "ONLINE_TO_OFFLINE"
    },
    "acquirer": {
        "id": "ALFA"
    },
    "channel": {
        "id": "ONLINE_TO_OFFLINE_ALFA"
    },
    "online_to_offline_info": {
        "created_date": "20211229093735",
        "expired_date": "20211229100732",
        "reusable_status": "false"
    },
    "online_to_offline_payment": {
        "identifier": [
            {
                "name": "AGENT_ID",
                "value": "ALFAMART"
            },
            {
                "name": "AGENT_STORE_ID",
                "value": "store"
            },
            {
                "name": "AGENT_TRX_ID",
                "value": "505045001763766906"
            }
        ]
    }
}
```

## 7. Key Reference Data

### Service ID Mapping

| Service | ID Value |
|---------|----------|
| Virtual Account | `VIRTUAL_ACCOUNT` |
| Online to Offline | `ONLINE_TO_OFFLINE` |
| E-Wallet | `EMONEY` |
| Credit Card | `CREDIT_CARD` |
| Direct Debit | `DEBIT` |

### Acquirer ID Mapping

| Acquirer | ID Value |
|----------|----------|
| BCA | `BCA` |
| Mandiri | `BANK_MANDIRI` |
| BNI | `BNI` |
| BRI | `BRI` |
| BSI | `BANK_SYARIAH_MANDIRI` |
| CIMB | `BANK_CIMB` |
| Permata | `BANK_PERMATA` |
| Doku VA | `DOKU` |
| Alfa | `ALFA` |
| Indomaret | `INDOMARET` |
| OVO | `OVO` |
| DANA | `DANA` |
| ShopeePay | `SHOPEE_PAY` |

### Payment Method Channel IDs

| Channel | ID Pattern | Service |
|---------|-----------|---------|
| BCA VA | `VIRTUAL_ACCOUNT_BCA` | VIRTUAL_ACCOUNT |
| Mandiri VA | `VIRTUAL_ACCOUNT_BANK_MANDIRI` | VIRTUAL_ACCOUNT |
| BNI VA | `VIRTUAL_ACCOUNT_BNI` | VIRTUAL_ACCOUNT |
| BRI VA | `VIRTUAL_ACCOUNT_BRI` | VIRTUAL_ACCOUNT |
| BSI VA | `VIRTUAL_ACCOUNT_BANK_SYARIAH_MANDIRI` | VIRTUAL_ACCOUNT |
| Doku VA | `VIRTUAL_ACCOUNT_DOKU` | VIRTUAL_ACCOUNT |
| Alfa | `ONLINE_TO_OFFLINE_ALFA` | ONLINE_TO_OFFLINE |
| Indomaret | `ONLINE_TO_OFFLINE_INDOMARET` | ONLINE_TO_OFFLINE |
| DANA | `EMONEY_DANA` | EMONEY |
| OVO | `EMONEY_OVO` | EMONEY |
| ShopeePay | `EMONEY_SHOPEE_PAY` | EMONEY |
| CREDIT_CARD | `CREDIT_CARD_[BRAND]` | CREDIT_CARD |

## 8. Common Response Codes

### Non-SNAP Response Codes

| Code | Description |
|------|-------------|
| `2000500` | Successful payment creation |
| `2000700` | Successful refund processing |
| `2004700` | Successful QRIS payment creation |
| `2005100` | Successful QRIS status check |
| `2007800` | Successful QRIS refund |

### SNAP VA Response Codes

| Code | Description |
|------|-------------|
| `2002600` | Successful Check Status (Virtual Account) |
| `2005500` | Successful Check Status (Direct Debit) |

### SNAP Direct Debit Status Codes

| Code | Description |
|------|-------------|
| `00` | Success |
| `01` | Initiated |
| `02` | Paying |
| `03` | Pending |
| `04` | Refunded |
| `05` | Canceled |
| `06` | Failed |
| `07` | Not Found |

## 9. Implementation Checklist

### Check Status API Integration

- [ ] Implement GET endpoint for Non-SNAP (Standard Flow)
- [ ] Implement POST endpoint for SNAP Transfer VA
- [ ] Implement POST endpoint for SNAP Direct Debit
- [ ] Add 60-second delay before first Check Status call
- [ ] Implement retry logic with exponential backoff (max 3 retries)
- [ ] Log all Check Status API calls for audit trail
- [ ] Handle HTTP 409 Conflict for idempotent requests

### Cronjob Monitoring

- [ ] Set up recurring job for PENDING transactions
- [ ] Query transactions older than 60 seconds
- [ ] Log check results with request/response data
- [ ] Alert on consecutive failures for same transaction
- [ ] Reconcile local records with DOKU daily

### Idempotency Implementation

- [ ] Generate unique Request-Id for each API call
- [ ] Store Request-Id with transaction record
- [ ] Retry with same Request-Id if connection lost
- [ ] Handle HTTP 409 response for duplicate requests
- [ ] Log idempotency key usage

### Production Readiness

- [ ] Replace Sandbox credentials with Production credentials
- [ ] Update endpoints from `api-sandbox.doku.com` to `api.doku.com`
- [ ] Set up error monitoring and alerting
- [ ] Document cronjob schedule with operations team
- [ ] Test webhook fallback scenarios

---

**Last Updated**: 2026-03-10  
**Extracted From**: DOKU Developer Documentation  
**Source URLs**:  
- https://developers.doku.com/get-started-with-doku-api/check-status-api  
- https://developers.doku.com/get-started-with-doku-api/idempotency-request
