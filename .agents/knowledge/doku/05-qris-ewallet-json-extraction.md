# 05. QRIS & E-Wallet JSON Payload Extraction

## Overview

This document contains extracted JSON payloads for DOKU QRIS and E-Wallet Direct API integration across all supported payment methods.

## Supported Payment Methods

### QRIS
- Standard QRIS payments with dynamic QR generation

### E-Wallet Providers
- **OVO** - Supports Tokenization & Recurring payments
- **ShopeePay** - One Time Payment type
- **DANA** - One Time Payment type

## Common Request Parameters

### Order Object Structure
```json
{
  "order": {
    "invoice_number": "INV-0001",
    "amount": 100000,
    "line_items": [
      {
        "name": "Product Name",
        "price": 50000,
        "quantity": 2
      }
    ],
    "callback_url": "https://merchant.com/success-url",
    "failed_url": "https://merchant.com/failed-url",
    "auto_redirect": false
  }
}
```

### Core Order Fields
- `invoice_number` - Invoice number from partner (max: 64 characters, mandatory)
- `amount` - Total payment amount in IDR (mandatory)
- `line_items` - Array of product line items (optional)
- `callback_url` - Success redirect URL (replaces success_url in DOKU implementation)
- `failed_url` - Failure redirect URL  
- `auto_redirect` - Boolean flag to enable automatic redirect after payment

### URL Configuration Parameters
- `callback_url` - Success redirect URL (replaces success_url in DOKU implementation)
- `failed_url` - Failure redirect URL  
- `auto_redirect` - Boolean flag to enable automatic redirect after payment
- `override_notification_url` - Custom webhook URL for payment notifications

### Amount Object Structure
```json
{
  "value": "10000.00",
  "currency": "IDR"
}
```

## QRIS JSON Examples

### QRIS Create Payment Response
```json
{
  "responseCode": "2004700",
  "responseMessage": "Request has been processed successfully",
  "referenceNo": "INV-Test02102025",
  "partnerReferenceNo": "INV-Test02102025",
  "qrContent": "00020101021226540012COM.DOKU.WWW01189360089900000474350205474350303UMI51440014ID.CO.QRIS.WWW0215ID10243163058860303UMI52045812530336054071000.005802ID5911Tea Dynamic6008SEMARANG61051219062270703A015016INV-Test0210202563049E2E",
  "terminalId": "A01",
  "additionalInfo": {
    "validityPeriod": "2025-11-30T19:27:15+07:00"
  }
}
```

### QRIS Check Status Response
```json
{
  "responseCode": "2005100",
  "responseMessage": "Request has been processed successfully",
  "originalReferenceNo": "INV-Test02102025",
  "originalPartnerReferenceNo": "INV-Test02102025",
  "serviceCode": "47",
  "latestTransactionStatus": "00",
  "transactionStatusDesc": "Success",
  "paidTime": "2025-10-02T17:44:19+07:00",
  "amount": {
    "value": 1000,
    "currency": "IDR"
  },
  "additionalInfo": {
    "issuerId": "93600501",
    "approvalCode": "1hk9vlw79634",
    "convenienceFee": "C00000000",
    "issuerName": "BCAD",
    "terminalId": "A01             ",
    "customerName": "YURI PRAMANA                  "
  }
}
```

### QRIS Refund Response
```json
{
  "responseCode": "2007800",
  "responseMessage": "Request has been processed successfully",
  "originalPartnerReferenceNo": "INV-Test02102025",
  "originalReferenceNo": "INV-Test02102025",
  "refundNo": "R_74463aa1-6627-4064-a09a-e8c5cd06c1cd",
  "partnerRefundNo": "INV-Test022022026",
  "refundAmount": {
    "value": 1000,
    "currency": "IDR"
  },
  "refundTime": "2025-10-02T05:51:05+07:00"
}
```

### QRIS Inquiry Response
```json
{
  "responseCode": "2004800",
  "responseMessage": "Request has been processed successfully",
  "referenceNo": "INV-qris02102025",
  "partnerReferenceNo": "INV-qris02102025",
  "merchantName": "KZaV9TOvsR",
  "merchantCategory": "5661",
  "merchantLocation": "JAKARTA SELATAN",
  "postalCode": "12190",
  "mid": "14582",
  "transactionAmount": {
    "value": "10000.00",
    "currency": "IDR"
  },
  "additionalInfo": {
    "pointOfInitiationMethod": "12",
    "pointOfInitiationMethodDescription": "DYNAMIC",
    "feeTypeDescription": "NO_TIPS"
  },
  "merchantInfos": [
    {
      "merchantPAN": "936008990000014582",
      "acquirerName": "DOKU"
    }
  ]
}
```

## E-Wallet JSON Examples

### OVO Payment Response
```json
{
  "responseCode": "2000500",
  "responseMessage": "Successful",
  "webRedirectUrl": "https://app-uat.doku.com/link/283702597342040",
  "partnerReferenceNo": "INV-0001"
}
```

### OVO Refund Response
```json
{
  "responseCode": "2000700",
  "responseMessage": "Successful",
  "refundAmount": {
    "value": "10000.00",
    "currency": "IDR"
  },
  "originalPartnerReferenceNo": "Ra7o1bLJAh2oV9eb33129stQc5xFm5s7",
  "originalReferenceNo": "Ra7o1bLJAh2oV9eb33129stQc5xFm5s7",
  "refundNo": "Ra7o1bLJAh2oV9eb33129stQc5xFm5s7",
  "partnerRefundNo": "Ra7o1bLJAh2oV9eb33129stQc5xFm5s7",
  "refundTime": "2024-01-01T09:09:00.123"
}
```

### OVO Account Balance Response
```json
{
  "responseCode": 2001100,
  "responseMessage": "Successful",
  "accountInfos": [
    {
      "balanceType": "CASH",
      "amount": {
        "value": "10000.00",
        "currency": "IDR"
      },
      "flatAmount": {
        "value": "10000.00",
        "currency": "IDR"
      },
      "holdAmount": {
        "value": "10000.00",
        "currency": "IDR"
      }
    }
  ]
}
```

### ShopeePay Payment Response
```json
{
  "responseCode": "2000500",
  "responseMessage": "Successful",
  "webRedirectUrl": "https://app-uat.doku.com/link/283702597342040",
  "partnerReferenceNo": "INV-0001"
}
```

### ShopeePay Refund Response
```json
{
  "responseCode": "2000700",
  "responseMessage": "Successful",
  "refundAmount": {
    "value": "10000.00",
    "currency": "IDR"
  },
  "refundTime": "2024-01-01T09:09:00.123",
  "additionalInfo": {
    "transactionType": 15,
    "latestTransactionStatus": "00",
    "createTime": "2024-01-01T09:09:00.123"
  }
}
```

### DANA Payment Response
```json
{
  "responseCode": "2000500",
  "responseMessage": "Successful",
  "webRedirectUrl": "https://app-uat.doku.com/link/283702597342040",
  "partnerReferenceNo": "INV-0001"
}
```

### DANA Refund Response
```json
{
  "responseCode": "2000700",
  "responseMessage": "Successful",
  "refundAmount": {
    "value": "10000.00",
    "currency": "IDR"
  },
  "refundTime": "2024-01-01T09:09:00.123"
}
```

## URL Configuration Parameters

### Redirect URLs
- **Success/Callback URL**: `callback_url` parameter
  - Example: `"callback_url": "https://merchant.com/success-url"`
- **Failure URL**: `failed_url` parameter  
  - Example: `"failed_url": "https://merchant.com/failed-url"`

### Auto Redirect
- **Auto Redirect Flag**: `auto_redirect` boolean parameter
  - When `true`: Automatically redirects customer after payment completion
  - When `false`: Shows payment result page with manual redirect button
  - Example: `"auto_redirect": false`

### Notification/Webhook URLs
- **Override Notification URL**: `override_notification_url` parameter
  - Overrides the default notification URL configured in DOKU dashboard
  - Used for receiving payment status webhooks
  - Example: `"override_notification_url": "https://google.com"`

## Header Parameters (Common Across All APIs)

### Required Headers
- `X-TIMESTAMP`: Client's current local time in yyyy-MM-ddTHH:mm:ssTZD format
  - Example: `2020-12-21T07:56:11.000Z`
- `X-SIGNATURE`: HMAC_SHA512 signature using clientSecret
  - Example: `85be817c55b2c135157c7e89f52499bf0c25ad6eeebe04a986e8c862561b19a5`
- `X-PARTNER-ID`: Unique partner ID (DOKU Client ID)
  - Example: `821508239190`
- `X-EXTERNAL-ID`: Unique request reference number
  - Example: `418075533589`
- `Authorization`: Bearer token from Get Token API
  - Example: `Bearer <access_token>`

### Optional Headers
- `X-DEVICE-ID`: Customer device identification
  - Example: `95221`
- `X-IP-ADDRESS`: Customer IP address (IPv4 format)
  - Example: `192.168.1.1`

## Response Code Structure

Response codes follow the format: `HTTP status code + service code + case code`

### Common Response Codes
- `2000500`: Successful payment creation
- `2000700`: Successful refund processing  
- `2001100`: Successful account balance inquiry
- `2004700`: Successful QRIS payment creation
- `2004800`: Successful QRIS inquiry
- `2005100`: Successful QRIS status check
- `2007800`: Successful QRIS refund

## Integration Notes

1. **Partner Reference Number**: Must be unique per transaction and max 64 characters
2. **Currency**: Always `"IDR"` for Indonesian Rupiah
3. **Amount Format**: Use 2 decimal places (e.g., `"10000.00"`)
4. **Expiration**: Maximum validity period is 24 hours for payment URLs
5. **Notification Handling**: Implement webhook endpoint to receive payment status updates
6. **Refund Eligibility**: 
   - Only successful transactions can be refunded
   - Maximum refund period is 365 days from original payment date
   - Total refunded amount cannot exceed original transaction amount

---
*Extracted from DOKU Developer Documentation - March 2026*