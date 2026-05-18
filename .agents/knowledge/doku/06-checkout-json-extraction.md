# 06. DOKU Checkout JSON Payload Extraction

## Overview

This document contains extracted JSON payloads and configuration options for DOKU Checkout API integration. DOKU Checkout is a payment service that allows merchants to use DOKU's payment system where DOKU's payment page pops up on the merchant's website after checkout.

## JSON Request/Response Examples

### Basic Checkout Request

```json
{
    "order": {
        "amount": 20000,
        "invoice_number": "INV-20210231-0001"
    },
    "payment": {
        "payment_due_date": 60
    }
}
```

### Complete Checkout Request

```json
{
    "order": {
        "amount": 80000,
        "invoice_number": "INV-{{$timestamp}}",
        "currency": "IDR",
        "callback_url": "http://merchantcallbackurl.domain/",
        "callback_url_cancel": "https://merchantcallbackurl-cancel.domain",
        "callback_url_result": "https://merchantcallbackurl-result.domain",
        "language": "EN",
        "auto_redirect": true,
        "disable_retry_payment": true,
        "recover_abandoned_cart": true,
        "expired_recovered_cart": 2,
        "line_items": [
            {
                "id": "001",
                "name": "Fresh flowers",
                "quantity": 1,
                "price": 40000,
                "sku": "FF01",
                "category": "gift-and-flowers",
                "url": "http://item-url.domain/",
                "image_url": "http://image-url.domain/",
                "type": "ABC"
            },
            {
                "id": "002",
                "name": "T-shirt",
                "quantity": 1,
                "price": 40000,
                "sku": "T01",
                "category": "clothing",
                "url": "http://item-url.domain/",
                "image_url": "http://image-url.domain/",
                "type": "ABC"
            }
        ]
    },
    "payment": {
        "payment_due_date": 60,
        "type": "SALE",
        "payment_method_types": [
            "VIRTUAL_ACCOUNT_BCA",
            "VIRTUAL_ACCOUNT_BANK_MANDIRI",
            "VIRTUAL_ACCOUNT_BANK_SYARIAH_MANDIRI",
            "VIRTUAL_ACCOUNT_DOKU",
            "VIRTUAL_ACCOUNT_BRI",
            "VIRTUAL_ACCOUNT_BNI",
            "VIRTUAL_ACCOUNT_BANK_PERMATA",
            "VIRTUAL_ACCOUNT_BANK_CIMB",
            "VIRTUAL_ACCOUNT_BANK_DANAMON",
            "ONLINE_TO_OFFLINE_ALFA",
            "CREDIT_CARD",
            "DIRECT_DEBIT_BRI",
            "EMONEY_SHOPEEPAY",
            "EMONEY_OVO",
            "EMONEY_DANA",
            "QRIS",
            "PEER_TO_PEER_AKULAKU",
            "PEER_TO_PEER_KREDIVO",
            "PEER_TO_PEER_INDODANA"
        ]
    },
    "customer": {
        "id": "JC-01",
        "name": "Zolanda",
        "last_name": "Anggraeni",
        "phone": "628121212121",
        "email": "zolanda@example.com",
        "address": "taman setiabudi",
        "postcode": "120129",
        "state": "Jakarta",
        "city": "Jakarta Selatan",
        "country": "ID"
    },
    "shipping_address": {
        "first_name": "Joe",
        "last_name": "Doe",
        "address": "Jalan DOKU no 15",
        "city": "Jakarta",
        "postal_code": "11923",
        "phone": "081312345678",
        "country_code": "IDN"
    },
    "billing_address": {
        "first_name": "Joe",
        "last_name": "Doe",
        "address": "Jalan DOKU no 15",
        "city": "Jakarta",
        "postal_code": "11923",
        "phone": "081312345678",
        "country_code": "IDN"
    },
    "additional_info": {
        "allow_tenor": [0, 3, 6, 12],
        "doku_wallet_notify_url": "https://dw-notification.merchantdomain",
        "override_notification_url": "https://another.example.com/payments/notifications"
    }
}
```

## Hosted Payment Page Generation Parameters

### Order Object
- `amount`: Total payment amount in IDR (mandatory)
- `invoice_number`: Invoice number from partner (max: 64 characters, mandatory)
- `currency`: Currency code, typically "IDR" (optional, defaults to IDR)
- `line_items`: Array of product line items (optional)
- `auto_redirect`: Boolean flag to enable automatic redirect after payment
- `disable_retry_payment`: Boolean to disable retry payment option
- `recover_abandoned_cart`: Boolean to enable abandoned cart recovery
- `expired_recovered_cart`: Number of days to recover expired cart

### Payment Object
- `payment_due_date`: Payment expiration time in minutes (default: 60 minutes)
- `type`: Payment type ("SALE", "INSTALLMENT", "AUTHORIZE")
- `payment_method_types`: Array of specific payment methods to display

### Customer Information
- `id`: Customer ID from merchant system
- `name`: Customer first name
- `last_name`: Customer last name
- `phone`: Customer phone number
- `email`: Customer email address
- `address`: Customer address
- `postcode`: Customer postal code
- `state`: Customer state/province
- `city`: Customer city
- `country`: Customer country code (ISO 3166-1 alpha-2)

### Address Objects
- `shipping_address`: Shipping address details
- `billing_address`: Billing address details

### Additional Info
- `allow_tenor`: Array of installment tenors to display (for credit card)
- `doku_wallet_notify_url`: Custom notification URL for DOKU Wallet
- `override_notification_url`: Custom webhook URL for payment notifications

## Callback URL Configuration

### Redirect URLs
- **Success/Callback URL**: `callback_url` parameter
  - Example: `"callback_url": "https://merchant.com/success-url"`
  - Redirects customer after successful payment
- **Cancel URL**: `callback_url_cancel` parameter  
  - Example: `"callback_url_cancel": "https://merchant.com/cancel-url"`
  - Redirects customer when they cancel the payment
- **Result URL**: `callback_url_result` parameter
  - Example: `"callback_url_result": "https://merchant.com/result-url"`
  - Redirects customer to show payment result

### Auto Redirect
- **Auto Redirect Flag**: `auto_redirect` boolean parameter
  - When `true`: Automatically redirects customer after payment completion
  - When `false`: Shows payment result page with manual redirect button
  - Example: `"auto_redirect": false`

### Notification/Webhook URLs
- **Override Notification URL**: `override_notification_url` parameter
  - Overrides the default notification URL configured in DOKU dashboard
  - Used for receiving payment status webhooks
  - Example: `"override_notification_url": "https://another.example.com/payments/notifications"`

## Theme Customization Options

Theme customization for DOKU Checkout is primarily configured through the DOKU Dashboard rather than API parameters:

### Language
- Set default language via DOKU Dashboard: Setting > Checkout Page > Interface Settings
- Language can also be specified per request using the `language` parameter in the order object
- Supported values: "EN" for English, "ID" for Indonesian

### Colors and Branding
- Adjust checkout interface colors via DOKU Dashboard: Setting > Checkout Page > Interface Settings
- Upload company logo via DOKU Dashboard: Setting > Checkout Page > Interface Settings
- Color customization affects both desktop and mobile views

### API-Level Language Control
- The `language` parameter in the order object can override the default language setting
- Example: `"language": "EN"` or `"language": "ID"`

## Promo Configuration

### Promo Setup
- Promos must be configured and activated in the DOKU system first
- Reference: https://docs.doku.com/enhancements/promo-engine/set-up-a-promo

### Customer Promo Application Flow
1. Customer clicks "See Promo" button on the checkout page
2. Available promos are displayed to the customer
3. Customer clicks "Apply" to apply the selected promo
4. Discount amount is shown and applied to the order
5. Customer proceeds with payment using the discounted amount

### Promo Limitations
- Promo functionality is managed through DOKU Dashboard
- No direct API parameters for promo configuration in the checkout request
- Promos are applied at the customer's discretion during checkout

## BIN Filtering Options

### Current Documentation Status
- BIN filtering capabilities are not explicitly documented in the public DOKU Checkout API documentation
- The term "bin" appears in the documentation but specific BIN filtering parameters are not detailed
- BIN filtering may be configured through the DOKU Dashboard or as part of advanced merchant features

### Potential Implementation
- BIN filtering is likely managed through the DOKU Dashboard under payment method settings
- May require special merchant configuration or approval from DOKU
- Not available as standard API parameters in the checkout request

### Recommendation
- Contact DOKU support for specific BIN filtering requirements
- Check DOKU Dashboard for BIN-related configuration options under payment method settings

## Payment Method Types

### Virtual Account
- `VIRTUAL_ACCOUNT_BCA`
- `VIRTUAL_ACCOUNT_BANK_MANDIRI`
- `VIRTUAL_ACCOUNT_BANK_SYARIAH_MANDIRI`
- `VIRTUAL_ACCOUNT_DOKU`
- `VIRTUAL_ACCOUNT_BRI`
- `VIRTUAL_ACCOUNT_BNI`
- `VIRTUAL_ACCOUNT_BANK_PERMATA`
- `VIRTUAL_ACCOUNT_BANK_CIMB`
- `VIRTUAL_ACCOUNT_BANK_DANAMON`
- `VIRTUAL_ACCOUNT_BTN`
- `VIRTUAL_ACCOUNT_BNC`

### Credit Card
- `CREDIT_CARD`

### Convenience Store
- `ONLINE_TO_OFFLINE_ALFA`
- `ONLINE_TO_OFFLINE_INDOMARET`

### QRIS Payment
- `QRIS`

### E-wallet
- `EMONEY_SHOPEEPAY`
- `EMONEY_OVO`
- `EMONEY_DANA`
- `EMONEY_DOKU`
- `EMONEY_LINKAJA`

### Paylater
- `PEER_TO_PEER_AKULAKU`
- `PEER_TO_PEER_KREDIVO`
- `PEER_TO_PEER_INDODANA`

### Direct Debit
- `DIRECT_DEBIT_BRI`

### Digital Banking
- `JENIUS_PAY`

### Kartu Kredit Indonesia
- `KARTU_KREDIT_INDONESIA`

## Integration Notes

1. **Partner Reference Number**: Must be unique per transaction and max 64 characters
2. **Currency**: Always `"IDR"` for Indonesian Rupiah
3. **Amount Format**: Integer value representing IDR amount (no decimal places needed)
4. **Expiration**: Default payment validity period is 60 minutes if not specified
5. **Payment Method Priority**: Payment methods specified in API request take precedence over dashboard settings
6. **Single Payment Method**: If only one payment method is specified, customer is redirected directly to that method
7. **Credit Card Installment**: Requires MID registration with acquirer for full functionality
8. **Notification Handling**: Implement webhook endpoint to receive payment status updates

---
*Extracted from DOKU Developer Documentation - March 2026*