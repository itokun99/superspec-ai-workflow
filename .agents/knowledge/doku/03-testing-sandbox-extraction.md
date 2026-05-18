# 03. Testing and Sandbox Environment Extraction

## Overview

DOKU provides comprehensive testing capabilities in its **Sandbox environment** to allow merchants to integrade and test payment flows without using real money. This document extracts testing and sandbox environment details from DOKU documentation.

---

## 1. Sandbox Environment Access

### Sandbox URLs

| Purpose | URL |
|---------|-----|
| **Sandbox Dashboard** | https://sandbox.doku.com/ |
| **Sandbox Registration** | https://sandbox.doku.com/bo/sandbox-registration |
| **Sandbox Login** | https://sandbox.doku.com/bo/login |
| **Sandbox Simulator** | https://sandbox.doku.com/integration/simulator/ |
| **API Sandbox Endpoint** | `https://api-sandbox.doku.com/api/v2/...` |
| **API Production Endpoint** | `https://api.doku.com/api/v2/...` |

### Sandbox Access Procedures

1. **Register for Sandbox Account**
   - Navigate to https://sandbox.doku.com/bo/sandbox-registration
   - Fill in all registration form
   - Click 'Register' button
   - Login and account is ready to use

2. **Retrieve Sandbox Credentials**
   - Login to Sandbox Dashboard at https://sandbox.doku.com/bo/login
   - Navigate to Integrations > API Keys
   - Copy Sandbox Client ID and Secret Key
   - **IMPORTANT**: Sandbox credentials are distinct from Production credentials

---

## 2. Payment Simulator

### Access and Purpose

The **Payment Simulator** allows merchants to test the complete payment flow without executing real transactions. It is accessible at: **https://sandbox.doku.com/integration/simulator/**

### Simulator Usage Steps

1. **Initiate Transaction**
   - Start a payment transaction from your system
   - Ensure the request hits the **Sandbox environment** (`https://api-sandbox.doku.com/...`)

2. **Access Payment Simulator**
   - Navigate to https://sandbox.doku.com/integration/simulator/
   - The simulator appears after your transaction is created

3. **Execute Payment Simulation**
   - Select payment method on the simulator page
   - Enter test payment details (see sections below)
   - Complete the simulated payment

4. **Verify Notification**
   - DOKU sends HTTP Notification to your defined `Notification URL`
   - Test that your system processes the notification correctly

5. **Check Business Logic**
   - Verify your system's business logic functions as expected
   - Confirm transaction status updates properly

---

## 3. Credit Card Testing Scenarios

### Payment Simulator Access

For credit card testing, navigate to: https://sandbox.doku.com/integration/simulator/credit-card

### Test Card Credentials

#### Mastercard Test Cards

| Scenario | Card Number | 3DS | Result |
|----------|-------------|-----|--------|
| 3DS Success | `5573381011111101` | Yes | Success |
| 3DS Rejected by DOKU | `5573381011111119` | Yes | Rejected by DOKU |
| 3DS Rejected by Bank | `5573381011111127` | Yes | Rejected by Bank |
| Non 3DS Success | `5573381011111135` | No | Success |
| Non 3DS Rejected by DOKU | `5573381011111200` | No | Rejected by DOKU |
| Non 3DS Rejected by Bank | `5573381011111226` | No | Rejected by Bank |

#### VISA Test Cards

| Scenario | Card Number | 3DS | Result |
|----------|-------------|-----|--------|
| 3DS Success | `4617006911111106` | Yes | Success |
| 3DS Rejected by DOKU | `4617006911111114` | Yes | Rejected by DOKU |
| 3DS Rejected by Bank | `4617006911111122` | Yes | Rejected by Bank |
| Non 3DS Success | `4617006911111130` | No | Success |
| Non 3DS Rejected by DOKU | `4617006911111213` | No | Rejected by DOKU |
| Non 3DS Rejected by Bank | `4617006911111221` | No | Rejected by Bank |

#### Mandiri / MTI Test Cards

| Scenario | VISA | Mastercard |
|----------|------|------------|
| 3DS Success | `4617006959746656` | `5573381072196900` |
| Non 3DS Success | `4617001741942101` | `5573381999825417` |
| Rejected | `4617008560831760` | `5573384043224447` |

#### Bank-Specific Test Cards

**BNI:**
- VISA 3DS Success: `4105058689481467`
- Mastercard 3DS Success: `5264221038874659`
- VISA Rejected: `4105054148541363`
- Mastercard Rejected: `5264223530131711`

**CIMB:**
- VISA 3DS Success: `4599207887122414`
- Mastercard 3DS Success: `5481169818832479`
- VISA Rejected: `4599206009733090`
- Mastercard Rejected: `5481169191782739`

**BCA:**
- VISA 3DS Success: `4773776057051650`
- Mastercard 3DS Success: `5229903136853172`
- VISA Rejected: `4773775202011809`
- Mastercard Rejected: `5229903405423830`

**BRI:**
- Check simulator for current BRI test cards

### General Test Card Information

For general testing scenarios:
- **Card Number**: Any valid test card number from tables above
- **CVV**: Any three-digit number (e.g., `123`)
- **Expiry Date**: Any valid future date (e.g., `12/31`, `02/30`)

---

## 4. Webhook and Notification Testing

### Notification URL Configuration

**Purpose**: Configure where DOKU sends payment status notifications.

**Access**: DOKU Dashboard > Settings > Payment Settings > [Payment Method] > Configure

### Configurable Payment Methods

| Payment Method | Configuration Path |
|----------------|-------------------|
| Virtual Account SNAP | Settings > Payment Settings > Virtual Account SNAP |
| Virtual Account Non-SNAP | Settings > Payment Settings > Virtual Account |
| Credit Cards | Settings > Payment Settings > Cards > Payment Configuration |
| Convenience Store | Settings > Payment Settings > Convenience Store |
| e-Wallet | Settings > Payment Settings > e-Wallet |
| Direct Debit | Settings > Payment Settings > Direct Debit |
| Paylater | Settings > Payment Settings > Paylater |

### Notification URL Requirements

**Mandatory Requirements:**
- Must use `https://` protocol (security requirement)
- Must be publicly accessible from the internet
- Must be able to receive HTTP POST requests

**Prohibited URLs:**
- ❌ **ngrok domains** (no longer supported for security reasons)
- ❌ localhost URLs
- ❌ URLs behind authentication
- ❌ URLs behind VPN
- ❌ URLs with unusual ports

**Recommended for Development:**
- Use **Localhost.run** or similar tunneling services
- Example: `https://your-subdomain.localhost.run`

### Notification Triggers

DOKU sends HTTP Notifications for the following events:

1. **Virtual Account Payment** completion
2. **Convenience Store Payment** completion
3. **Credit Card Payment** completion
4. **E-Money Payment** completion
5. **Direct Debit Payment** completion
6. **Paylater Payment** completion
7. **QR Payment** completion
8. **Internet Banking Payment** completion

### Sandbox Webhook Testing

**Procedure:**
1. Set up your Notification URL endpoint to receive JSON payloads
2. Configure the URL in DOKU Dashboard for your payment method
3. Initiate a test transaction to Sandbox API
4. Open Payment Simulator and complete the payment
5. Verify your endpoint receives the notification
6. Validate notification signature using HMAC verification

**Note**: Sandbox notifications use the same format as Production but with test data.

---

## 5. Testing vs Production Environment Comparison

### Environment Differences

| Aspect | Sandbox | Production |
|--------|---------|------------|
| **Purpose** | Integration testing and development | Live customer transactions |
| **API Base URL** | `https://api-sandbox.doku.com/api/v2/...` | `https://api.doku.com/api/v2/...` |
| **Dashboard URL** | https://sandbox.doku.com/bo/ | https://dashboard.doku.com/bo/ |
| **Credentials** | Sandbox Client ID / Secret Key | Production Client ID / Secret Key |
| **Data** | Test data only | Real customer and transaction data |
| **Financial Risk** | Zero financial risk | Live money involved |
| **Payment Simulator** | Available | Not available |
| **Webhook URL** | Any accessible endpoint | Must be production-ready HTTPS |
| **Card Testing** | Test card numbers available | Real payment cards only |

### Migration Checklist (Going Live)

When transitioning from Sandbox to Production:

1. **Update API Endpoints**
   - Change from: `https://api-sandbox.doku.com/...`
   - Change to: `https://api.doku.com/...`

2. **Update Credentials**
   - Replace Sandbox Client ID with Production Client ID
   - Replace Sandbox Secret Key with Production Secret Key

3. **Test Payment Simulator**
   - Complete test payment using Payment Simulator
   - Verify all business logic functions correctly

4. **Update Notification URLs**
   - Ensure HTTPS requirement is met
   - Remove any ngrok or development URLs
   - Use production-capable endpoints

5. **Verify Integration**
   - Test with Sandbox one final time
   - Confirm all payment methods work
   - Validate webhook notification handling

---

## 6. Testing Procedures

### Complete Testing Workflow

```
┌─────────────────────────────────────────────────────────────┐
│           1. Sandbox Account Setup                          │
│  - Register at sandbox.doku.com                             │
│  - Retrieve Sandbox credentials                             │
│  - Configure Notification URLs                              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           2. Integration Implementation                     │
│  - Use Sandbox API endpoints                                │
│  - Implement signature generation                           │
│  - Set up notification endpoint                             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           3. Payment Simulation Test                        │
│  - Initiate transaction from your system                    │
│  - Open Payment Simulator                                   │
│  - Complete simulated payment                               │
│  - Verify webhook received                                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           4. Business Logic Verification                    │
│  - Check notification processing                            │
│  - Verify order status updates                              │
│  - Test refund workflows                                    │
│  - Validate reporting functions                             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           5. Go Live Preparation                            │
│  - Switch to Production API endpoints                       │
│  - Replace with Production credentials                      │
│  - Update Notification URLs                                 │
│  - Monitor first live transactions                          │
└─────────────────────────────────────────────────────────────┘
```

### Credit Card Testing Matrix

| Card Brand | Test Scenario | Card Number | Expected Result |
|------------|---------------|-------------|-----------------|
| Mastercard | 3DS Success | `5573381011111101` | Payment succeeds with 3DS |
| Mastercard | 3DS Rejected by DOKU | `5573381011111119` | Payment rejected by DOKU |
| Mastercard | Non 3DS Success | `5573381011111135` | Payment succeeds without 3DS |
| VISA | 3DS Success | `4617006911111106` | Payment succeeds with 3DS |
| VISA | Non 3DS Success | `4617006911111130` | Payment succeeds without 3DS |
| Mandiri | 3DS Success | `4617006959746656` | Payment succeeds with 3DS |
| BCA | Rejected | `4773775202011809` | Payment fails |

---

## 7. Key References

### Testing Documentation URLs

- **Payment Testing**: https://dashboard.doku.com/docs/docs/technical-references/payment-testing/
- **Simulate Payment**: https://developers.doku.com/accept-payments/doku-checkout/integration-guide/simulate-payment-and-notification
- **Explore Sandbox**: https://dashboard.doku.com/docs/docs/getting-started/explore-sandbox/
- **Going Live**: https://dashboard.doku.com/docs/docs/going-live/going-live-overview/

### Important Notes

1. **Sandbox is for testing only** - No real money is processed
2. **Credentials are environment-specific** - Never mix Sandbox and Production credentials
3. **Payment Simulator required** - Must complete testing via simulator before going live
4. **HTTPS required** - Notification URLs must use secure HTTPS protocol
5. **ngrok prohibited** - Development tunneling services using ngrok are not supported

---

*Last updated: 2026-03-10*

---

## Related Documentation

- **00-doku-overview-and-testing.md**: General DOKU overview and testing concepts
- **01-auth-and-signature.md**: Authentication and signature generation
- **02-authentication-credential-extraction.md**: Sandbox vs Production credentials
- **06-webhook-handler.md**: Webhook notification handling and validation
