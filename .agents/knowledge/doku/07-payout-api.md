# 07. Payout API

## Overview
DOKU Payout API enables bulk and single payout transactions.

## Prerequisites

- Payout account enabled
- Required permissions in DOKU dashboard
- Separate API credentials for payout

## API Endpoint

### Create Single Payout
- **Method**: POST
- **URL**: {{sandbox_url}}/api/v2/payouts
- **Auth**: Required

### Request

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `merchant_id` | string | Yes | Your merchant ID |
| `payout_reference` | string | Yes | Your reference ID |
| `beneficiary_name` | string | Yes | Beneficiary name |
| `beneficiary_account` | string | Yes | Beneficiary account number |
| `beneficiary_bank_code` | string | Yes | Bank code (e.g., "002" for BCA) |
| `amount` | integer | Yes | Payout amount |
| `description` | string | No | Payout description |
| `email_notification` | boolean | No | Send email to beneficiary |

#### Request Example
```json
{
  "merchant_id": "MERCHANT123",
  "payout_reference": "PAYOUT-2024-001",
  "beneficiary_name": "John Doe",
  "beneficiary_account": "1234567890",
  "beneficiary_bank_code": "002",
  "amount": 500000,
  "description": "Commission payout",
  "email_notification": true
}
```

### Response

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `message` | string | Status message |
| `data` | object | Payout details |

#### Success Response
```json
{
  "status": "success",
  "message": "Payout created",
  "data": {
    "payout_reference": "PAYOUT-2024-001",
    "payout_id": "PAYOUT-123456",
    "amount": 500000,
    "status": "PENDING",
    "created_at": "2024-01-01 12:34:56"
  }
}
```

## Bulk Payout

### Request
```json
{
  "merchant_id": "MERCHANT123",
  "payouts": [
    {
      "payout_reference": "PAYOUT-2024-001",
      "beneficiary_name": "John Doe",
      "beneficiary_account": "1234567890",
      "beneficiary_bank_code": "002",
      "amount": 500000
    },
    {
      "payout_reference": "PAYOUT-2024-002",
      "beneficiary_name": "Jane Smith",
      "beneficiary_account": "0987654321",
      "beneficiary_bank_code": "011",
      "amount": 750000
    }
  ]
}
```

## Payout Status

Use the Check Status API to verify payout status.

## Bank Codes

| Bank | Code |
|------|------|
| BCA | 002 |
| BRI | 009 |
| BNI | 009 |
| Mandiri | 008 |
| Permata | 046 |

---
*Last updated: {{date}}*
