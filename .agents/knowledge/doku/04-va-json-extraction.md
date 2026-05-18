# 04. Virtual Account JSON Payload Extraction

## Overview

This document contains extracted JSON payloads for DOKU Virtual Account Direct API integration across all supported banks.

## Supported Banks

- **BCA** (Bank Central Asia)
- **Mandiri** (Bank Mandiri)
- **BRI** (Bank Rakyat Indonesia)
- **BNI** (Bank Negara Indonesia)
- **BSI** (Bank Syariah Indonesia)
- **Permata**
- **CIMB**
- **Danamon**
- **DOKU**
- **Maybank**
- **BTN** (Bank Tabungan Negara)
- **BNC** (Bank Neo Commerce)
- **BSS** (Bank Sahabat Sampoerna)

## Billing Types

| Billing Type | Description | Supported Banks |
|-------------|-------------|-----------------|
| `FIX_BILL` | Customer can only pay the bill with the amount stated in the bill (Closed Amount / Full Payment) | All banks |
| `NO_BILL` | Customer can pay with their amount and Virtual Account can accept payments for any nominal value | All banks |
| `BILL_VARIABLE_AMOUNT` | Customer can pay according to the amount they want or randomly in a predetermined range | BCA, BNI, CIMB, Danamon, BNC, BSS |
| `PARTIAL_AMOUNT` | Customer can pay according to the amount they want in a predetermined amount stated in the bill | BNI, CIMB, Danamon, BNC, BSS |

## Common JSON Structures

### Order Object Structure

```json
{
  "partnerServiceId": "   19008",
  "customerNo": "1234567890",
  "virtualAccountNo": "190081234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA",
    "virtualAccountConfig": {
      "reusableStatus": false,
      "minAmount": "0.00",
      "maxAmount": "0.00"
    }
  }
}
```

### Customer Object Structure

```json
{
  "virtualAccountName": "John Doe",
  "virtualAccountEmail": "john@example.com",
  "virtualAccountPhone": "6281234567890"
}
```

### Virtual Account Info Structure

```json
{
  "partnerServiceId": "   19008",
  "customerNo": "1234567890",
  "virtualAccountNo": "190081234567890",
  "virtualAccountName": "John Doe",
  "virtualAccountEmail": "john@example.com",
  "virtualAccountPhone": "6281234567890",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "expiredDate": "2024-03-10T23:59:59+07:00",
  "inquiryStatus": "00",
  "inquiryRequestId": "INQ-2024-001",
  "freeText": [
    {
      "english": "Payment for order #001",
      "indonesia": "Pembayaran untuk pesanan #001"
    }
  ],
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA",
    "trxId": "ORDER-2024-001",
    "virtualAccountConfig": {
      "reusableStatus": false,
      "minAmount": "0.00",
      "maxAmount": "0.00"
    }
  }
}
```

## Bank-Specific JSON Examples

### BCA Virtual Account

#### Create VA Request (DGPC)
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA"
  }
}
```

#### Open Amount Example
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "0",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "O",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA"
  }
}
```

#### Bill Variable Amount Example
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "1000000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "V",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA"
  }
}
```

#### Limit Amount Example
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "0",
    "currency": "IDR"
  },
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA",
    "virtualAccountConfig": {
      "minAmount": "10000.00",
      "maxAmount": "5000000.00"
    }
  },
  "virtualAccountTrxType": "O"
}
```

### Mandiri Virtual Account

#### Create VA Request (DGPC)
```json
{
  "partnerServiceId": "   70002",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BANK_MANDIRI"
  }
}
```

#### Note: Mandiri uses different channel enum: `VIRTUAL_ACCOUNT_BANK_MANDIRI`

### BRI Virtual Account

#### Create VA Request (DGPC)
```json
{
  "partnerServiceId": "   12362",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BRI"
  }
}
```

### BSI Virtual Account

#### Create VA Request (DGPC)
```json
{
  "partnerServiceId": "    6059",
  "customerNo": "12345678901234567890",
  "trxId": "ORDER-2024-001",
  "totalAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountTrxType": "C",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BSI"
  }
}
```

## Response JSON Structures

### Success Response
```json
{
  "responseCode": "2002700",
  "responseMessage": "Success",
  "virtualAccountData": {
    "partnerServiceId": "   19008",
    "customerNo": "12345678901234567890",
    "virtualAccountNo": "1900812345678901234567890",
    "virtualAccountName": "John Doe",
    "virtualAccountEmail": "john@example.com",
    "virtualAccountPhone": "6281234567890",
    "totalAmount": {
      "value": "150000.00",
      "currency": "IDR"
    },
    "virtualAccountTrxType": "C",
    "expiredDate": "2024-03-10T23:59:59+07:00",
    "inquiryRequestId": "INQ-2024-001",
    "additionalInfo": {
      "channel": "VIRTUAL_ACCOUNT_BCA",
      "trxId": "ORDER-2024-001",
      "howToPayPage": "https://pay.doku.com/instruction/bca/1900812345678901234567890",
      "howToPayApi": "https://api.doku.com/payment-instruction/va/bca/1900812345678901234567890"
    }
  }
}
```

### Error Response
```json
{
  "responseCode": "4002701",
  "responseMessage": "Invalid partner service ID",
  "virtualAccountData": null
}
```

## Payment Notification Structure

### Incoming Notification from DOKU
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "virtualAccountNo": "1900812345678901234567890",
  "virtualAccountName": "John Doe",
  "virtualAccountEmail": "john@example.com",
  "trxId": "ORDER-2024-001",
  "paymentRequestId": "PAY-2024-001",
  "paidAmount": {
    "value": "150000.00",
    "currency": "IDR"
  },
  "virtualAccountPhone": "6281234567890",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA"
  },
  "trxDateTime": "2024-03-10T14:30:00+07:00",
  "virtualAccountTrxType": "C"
}
```

## Direct Inquiry Structure

### Inquiry Request from DOKU
```json
{
  "partnerServiceId": "   19008",
  "customerNo": "12345678901234567890",
  "virtualAccountNo": "1900812345678901234567890",
  "trxDateInit": "2024-03-10",
  "inquiryRequestId": "INQ-2024-001",
  "additionalInfo": {
    "channel": "VIRTUAL_ACCOUNT_BCA"
  }
}
```

### Inquiry Response to DOKU
```json
{
  "responseCode": "2002400",
  "responseMessage": "Success",
  "virtualAccountData": {
    "partnerServiceId": "   19008",
    "customerNo": "12345678901234567890",
    "virtualAccountNo": "1900812345678901234567890",
    "virtualAccountName": "John Doe",
    "virtualAccountEmail": "john@example.com",
    "virtualAccountPhone": "6281234567890",
    "totalAmount": {
      "value": "150000.00",
      "currency": "IDR"
    },
    "virtualAccountTrxType": "C",
    "expiredDate": "2024-03-10T23:59:59+07:00",
    "inquiryStatus": "00",
    "inquiryReason": {
      "english": "Payment for order",
      "indonesia": "Pembayaran pesanan"
    },
    "inquiryRequestId": "INQ-2024-001",
    "freeText": [
      {
        "english": "Payment for order #001",
        "indonesia": "Pembayaran untuk pesanan #001"
      }
    ],
    "additionalInfo": {
      "channel": "VIRTUAL_ACCOUNT_BCA",
      "trxId": "ORDER-2024-001",
      "virtualAccountConfig": {
        "reusableStatus": false,
        "minAmount": "0.00",
        "maxAmount": "0.00"
      }
    }
  }
}
```

## Key Parameters Explanation

### virtualAccountTrxType Values
- `"C"` = Closed Amount (FIX_BILL)
- `"O"` = Open Amount (NO_BILL)  
- `"V"` = Bill Variable Amount (BILL_VARIABLE_AMOUNT)

### Channel Enum Values by Bank
- BCA: `VIRTUAL_ACCOUNT_BCA`
- Mandiri: `VIRTUAL_ACCOUNT_BANK_MANDIRI`
- BRI: `VIRTUAL_ACCOUNT_BRI`
- BNI: `VIRTUAL_ACCOUNT_BNI`
- BSI: `VIRTUAL_ACCOUNT_BSI`
- Permata: `VIRTUAL_ACCOUNT_PERMATA`
- CIMB: `VIRTUAL_ACCOUNT_CIMB`
- Danamon: `VIRTUAL_ACCOUNT_DANAMON`
- BTN: `VIRTUAL_ACCOUNT_BTN`
- BNC: `VIRTUAL_ACCOUNT_BNC`
- BSS: `VIRTUAL_ACCOUNT_BSS`

### Partner Service ID (BIN) Format
- Always 8 characters, left-padded with spaces
- Examples: `"   19008"`, `"   70002"`, `"   12362"`, `"    6059"`

## Integration Notes

1. **Total Amount Format**: Always use 2 decimal places (e.g., `"150000.00"`)
2. **Currency**: Always `"IDR"` for Indonesian Rupiah
3. **Phone Format**: Must start with country code `"62"` (e.g., `"6281234567890"`)
4. **Virtual Account Number**: Generated as `partnerServiceId + customerNo`
5. **Reusable Status**: Default is `false` if not specified
6. **Min/Max Amount**: Only applicable when `virtualAccountTrxType` is `"O"` or `"V"`

---
*Extracted from DOKU Developer Documentation - March 2026*