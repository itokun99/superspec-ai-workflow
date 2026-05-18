# 00. DOKU Overview and Testing

## Overview

DOKU is an Indonesian payment gateway that enables merchants to accept various payment methods including Virtual Accounts (VA), Credit Cards, E-Wallets, QRIS, Convenience Stores (AlfaMart/Indomaret), and Direct Debit. This document provides a comprehensive overview of DOKU integration, environment setup, and testing procedures.

---

## Key Concepts

### What is DOKU?

DOKU provides payment processing services for businesses in Indonesia. It acts as an intermediary between merchants and various payment providers, offering a unified API to handle multiple payment methods with consistent integration patterns.

### Supported Payment Methods

| Payment Method | Description | Integration Type |
|----------------|-------------|------------------|
| **Virtual Account (VA)** | Bank transfer via generated virtual account numbers | Direct API / Checkout |
| **Credit Card** | Visa, Mastercard, JCB, and local cards | Direct API / Checkout |
| **QRIS** | QR code payments (Gopay, OVO, DANA, etc.) | Direct API |
| **E-Wallet** | Digital wallets (ShopeePay, OVO, etc.) | Direct API |
| **Convenience Store** | OTC payments at AlfaMart/Indomaret | Direct API |
| **Direct Debit** | Direct bank account debiting | Direct API |
| **Paylater** | Buy now, pay later options | Direct API |

### Integration Methods

1. **Direct API**: Full control over payment flow, requires signature generation
2. **DOKU Checkout API**: Simplified integration with pre-built checkout page
3. **Webhooks**: Real-time payment status notifications to merchant systems

---

## Base URLs

### Environment URLs

| Environment | Base URL | Purpose |
|-------------|----------|---------|
| **Sandbox** | `https://api-sandbox.doku.com` | Testing and development |
| **Production** | `https://api.doku.com` | Live transactions |

### Dashboard URLs

| Environment | URL | Purpose |
|-------------|-----|---------|
| **Sandbox Dashboard** | `https://sandbox.doku.com/bo/login` | Manage sandbox account |
| **Production Dashboard** | `https://dashboard.doku.com/bo/login` | Manage live account |
| **Sandbox Registration** | `https://sandbox.doku.com/bo/sandbox-registration` | Create sandbox account |
| **Payment Simulator** | `https://sandbox.doku.com/integration/simulator/` | Test payment flows |

### API Endpoint Patterns

All DOKU API endpoints follow this pattern:

```
{base_url}/api/v2/{service_endpoint}
```

**Examples:**
- Sandbox VA Creation: `https://api-sandbox.doku.com/api/v2/merchants/payment/va`
- Production Checkout: `https://api.doku.com/api/v2/merchants/payment/checkout`

### Golang Configuration Example

```go
package config

import (
    "fmt"
    "os"
)

// DOKUEnvironment represents the DOKU environment type
type DOKUEnvironment string

const (
    Sandbox    DOKUEnvironment = "sandbox"
    Production DOKUEnvironment = "production"
)

// DOKUConfig holds all DOKU-related configuration
type DOKUConfig struct {
    Environment    DOKUEnvironment
    BaseURL        string
    DashboardURL   string
    SimulatorURL   string
    ClientID       string
    SecretKey      string
    MerchantID     string
}

// GetBaseURL returns the appropriate base URL for the environment
func (c *DOKUConfig) GetBaseURL() string {
    switch c.Environment {
    case Sandbox:
        return "https://api-sandbox.doku.com"
    case Production:
        return "https://api.doku.com"
    default:
        return "https://api-sandbox.doku.com"
    }
}

// GetDashboardURL returns the appropriate dashboard URL
func (c *DOKUConfig) GetDashboardURL() string {
    switch c.Environment {
    case Sandbox:
        return "https://sandbox.doku.com/bo"
    case Production:
        return "https://dashboard.doku.com/bo"
    default:
        return "https://sandbox.doku.com/bo"
    }
}

// GetSimulatorURL returns the payment simulator URL (sandbox only)
func (c *DOKUConfig) GetSimulatorURL() string {
    if c.Environment == Sandbox {
        return "https://sandbox.doku.com/integration/simulator"
    }
    return ""
}

// LoadDOKUConfig loads configuration from environment variables
func LoadDOKUConfig() *DOKUConfig {
    env := os.Getenv("DOKU_ENVIRONMENT")
    if env == "" {
        env = "sandbox"
    }
    
    config := &DOKUConfig{
        Environment: DOKUEnvironment(env),
        ClientID:    os.Getenv("DOKU_CLIENT_ID"),
        SecretKey:   os.Getenv("DOKU_SECRET_KEY"),
        MerchantID:  os.Getenv("DOKU_MERCHANT_ID"),
    }
    
    // Set derived URLs
    config.BaseURL = config.GetBaseURL()
    config.DashboardURL = config.GetDashboardURL()
    config.SimulatorURL = config.GetSimulatorURL()
    
    return config
}

// Validate ensures all required configuration is present
func (c *DOKUConfig) Validate() error {
    if c.ClientID == "" {
        return fmt.Errorf("DOKU_CLIENT_ID is required")
    }
    if c.SecretKey == "" {
        return fmt.Errorf("DOKU_SECRET_KEY is required")
    }
    if c.MerchantID == "" {
        return fmt.Errorf("DOKU_MERCHANT_ID is required")
    }
    return nil
}
```

### Environment-Specific Differences

| Aspect | Sandbox | Production |
|--------|---------|------------|
| **Financial Risk** | Zero - test data only | Real money involved |
| **Credentials** | Separate sandbox credentials | Separate production credentials |
| **Payment Simulator** | Available | Not available |
| **Card Testing** | Test card numbers provided | Real payment cards only |
| **Data** | Simulated/fake data | Real customer and transaction data |
| **Transaction Limits** | Testing limits may apply | Full operational limits |
| **Notification URLs** | Can use development endpoints | Must use production-ready HTTPS |

---

## Credential Retrieval Procedures

### Prerequisites

Before retrieving credentials, ensure you have:
- A registered DOKU merchant account
- Access to the appropriate environment dashboard
- Administrative permissions for the account

### Step-by-Step Retrieval

#### 1. Login to DOKU Dashboard

**Sandbox:**
1. Navigate to https://sandbox.doku.com/bo/login
2. Enter your sandbox account credentials
3. Complete any 2FA if enabled

**Production:**
1. Navigate to https://dashboard.doku.com/bo/login
2. Enter your production account credentials
3. Complete any 2FA if enabled

#### 2. Access API Keys Section

1. In the dashboard, locate the navigation menu
2. Navigate to **Integrations** > **API Keys**
3. This page displays all your API authentication credentials

#### 3. Locate Credentials

On the API Keys page, you will find:

| Credential | Description | Security Level |
|------------|-------------|----------------|
| **Client ID** | Public identifier for API requests | Public |
| **Secret Key** | Used to generate request signatures | **Confidential** |
| **Merchant ID** | Required in most API request bodies | Public |
| **Public Keys** | For webhook signature verification | Public |

#### 4. Copy and Store Securely

1. Click the copy button next to each credential
2. Store in your secure environment variables or secret manager
3. **Never** commit credentials to version control

### Golang Credential Configuration Example

```go
package config

import (
    "fmt"
    "os"
)

// CredentialStore defines the interface for credential retrieval
type CredentialStore interface {
    GetClientID() string
    GetSecretKey() string
    GetMerchantID() string
}

// EnvCredentialStore retrieves credentials from environment variables
type EnvCredentialStore struct {
    clientID   string
    secretKey  string
    merchantID string
}

// NewEnvCredentialStore creates a new credential store from environment
func NewEnvCredentialStore() *EnvCredentialStore {
    return &EnvCredentialStore{
        clientID:   os.Getenv("DOKU_CLIENT_ID"),
        secretKey:  os.Getenv("DOKU_SECRET_KEY"),
        merchantID: os.Getenv("DOKU_MERCHANT_ID"),
    }
}

func (e *EnvCredentialStore) GetClientID() string   { return e.clientID }
func (e *EnvCredentialStore) GetSecretKey() string  { return e.secretKey }
func (e *EnvCredentialStore) GetMerchantID() string { return e.merchantID }

// ValidateCredentials ensures all required credentials are present
func ValidateCredentials(store CredentialStore) error {
    if store.GetClientID() == "" {
        return fmt.Errorf("DOKU_CLIENT_ID is not set")
    }
    if store.GetSecretKey() == "" {
        return fmt.Errorf("DOKU_SECRET_KEY is not set")
    }
    if store.GetMerchantID() == "" {
        return fmt.Errorf("DOKU_MERCHANT_ID is not set")
    }
    return nil
}
```

### Critical Security Notes

1. **Environment Separation**: Sandbox and Production credentials are completely separate
2. **Secret Key Confidentiality**: Never expose Secret Key in client-side code
3. **Secure Storage**: Use environment variables or secret managers
4. **No Version Control**: Never commit actual credentials to Git
5. **Access Control**: Restrict dashboard access to authorized personnel only

---

## Payment Simulator Setup and Usage

### Overview

The DOKU Payment Simulator allows merchants to test complete payment flows without using real money. It simulates customer payment actions and triggers webhooks to your notification endpoint.

### Access URL

```
https://sandbox.doku.com/integration/simulator/
```

### Prerequisites for Using Simulator

1. Active sandbox account with credentials
2. Configured Notification URL in dashboard
3. Transaction initiated via Sandbox API
4. HTTPS endpoint accessible from the internet

### Configuration Steps

#### 1. Configure Notification URL

1. Login to Sandbox Dashboard
2. Navigate to **Settings** > **Payment Settings**
3. Select the payment method you want to configure
4. Set the **Notification URL** to your endpoint
5. **Requirement**: Must use HTTPS protocol
6. **Restriction**: Cannot use ngrok domains (use localhost.run or similar instead)

#### 2. Initiate Test Transaction

Make an API call to the Sandbox environment to create a transaction:

```go
// Example: Creating a VA transaction in Sandbox
func CreateTestTransaction(config *DOKUConfig) error {
    // Ensure we're using sandbox
    if config.Environment != Sandbox {
        return fmt.Errorf("simulator only works with sandbox environment")
    }
    
    // Create transaction using sandbox endpoint
    // This will generate a transaction that appears in the simulator
    // ... implementation details
}
```

#### 3. Access Simulator

1. Open https://sandbox.doku.com/integration/simulator/ in your browser
2. Login with your sandbox credentials if prompted
3. Your pending transactions will appear in the simulator interface

#### 4. Execute Simulated Payment

1. Select your transaction from the list
2. Choose the payment method to simulate
3. Enter test data (see test card tables below for credit cards)
4. Complete the simulated payment
5. Verify webhook notification is received by your endpoint

### Test Card Credentials

#### Mastercard Test Cards

| Scenario | Card Number | 3DS | Expected Result |
|----------|-------------|-----|-----------------|
| 3DS Success | `5573381011111101` | Yes | Success |
| 3DS Rejected by DOKU | `5573381011111119` | Yes | Rejected by DOKU |
| 3DS Rejected by Bank | `5573381011111127` | Yes | Rejected by Bank |
| Non 3DS Success | `5573381011111135` | No | Success |
| Non 3DS Rejected by DOKU | `5573381011111200` | No | Rejected by DOKU |
| Non 3DS Rejected by Bank | `5573381011111226` | No | Rejected by Bank |

#### VISA Test Cards

| Scenario | Card Number | 3DS | Expected Result |
|----------|-------------|-----|-----------------|
| 3DS Success | `4617006911111106` | Yes | Success |
| 3DS Rejected by DOKU | `4617006911111114` | Yes | Rejected by DOKU |
| 3DS Rejected by Bank | `4617006911111122` | Yes | Rejected by Bank |
| Non 3DS Success | `4617006911111130` | No | Success |
| Non 3DS Rejected by DOKU | `4617006911111213` | No | Rejected by DOKU |
| Non 3DS Rejected by Bank | `4617006911111221` | No | Rejected by Bank |

#### General Test Data

For all card types:
- **CVV**: Any 3-digit number (e.g., `123`)
- **Expiry Date**: Any valid future date (e.g., `12/31`, `02/30`)
- **Name**: Any name

### Simulator Workflow

```
┌─────────────────────────────────────────────────────────────┐
│           1. Configure Notification URL                     │
│  - Set HTTPS endpoint in DOKU Dashboard                     │
│  - Verify endpoint is accessible from internet              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           2. Initiate Transaction                           │
│  - Call Sandbox API to create transaction                   │
│  - Transaction appears in simulator                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           3. Access Simulator                               │
│  - Open https://sandbox.doku.com/integration/simulator/     │
│  - Select your transaction                                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           4. Complete Simulated Payment                     │
│  - Enter test card/details                                  │
│  - Submit payment                                           │
│  - Transaction status updates to SUCCESS/FAILED             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           5. Verify Webhook                                 │
│  - DOKU sends HTTP notification to your URL                 │
│  - Validate signature on received notification              │
│  - Update order status in your system                       │
└─────────────────────────────────────────────────────────────┘
```

---

## Testing Best Practices

### Pre-Implementation Checklist

Before starting integration:

- [ ] Register sandbox account at https://sandbox.doku.com/bo/sandbox-registration
- [ ] Retrieve and securely store sandbox credentials
- [ ] Set up development environment with HTTPS endpoint
- [ ] Configure notification URL in sandbox dashboard
- [ ] Review signature generation requirements
- [ ] Understand webhook payload structure

### Testing Workflow

#### Phase 1: Environment Setup

```go
// Example: Environment validation
type TestEnvironment struct {
    Config *DOKUConfig
    Client *http.Client
}

func SetupTestEnvironment() (*TestEnvironment, error) {
    config := LoadDOKUConfig()
    
    // Force sandbox for testing
    config.Environment = Sandbox
    config.BaseURL = config.GetBaseURL()
    
    if err := config.Validate(); err != nil {
        return nil, fmt.Errorf("configuration error: %w", err)
    }
    
    return &TestEnvironment{
        Config: config,
        Client: &http.Client{Timeout: 30 * time.Second},
    }, nil
}
```

#### Phase 2: Unit Testing

Test individual components in isolation:

- [ ] Signature generation functions
- [ ] Request/response DTOs (un)marshaling
- [ ] Configuration loading
- [ ] Error handling paths

#### Phase 3: Integration Testing

Test complete payment flows:

- [ ] VA creation and expiration handling
- [ ] Credit card payment (3DS and non-3DS)
- [ ] QRIS generation and status checking
- [ ] E-wallet payment flow
- [ ] Webhook notification processing

#### Phase 4: End-to-End Testing

Test with Payment Simulator:

```
1. Create transaction via API
2. Complete via Payment Simulator
3. Verify webhook received
4. Validate order status updated
5. Test refund/cancel flows
```

### Environment Variables Template

Create a `.env.example` file for your team:

```bash
# DOKU Configuration
DOKU_ENVIRONMENT=sandbox
DOKU_CLIENT_ID=your_client_id_here
DOKU_SECRET_KEY=your_secret_key_here
DOKU_MERCHANT_ID=your_merchant_id_here

# Notification endpoint (must be HTTPS)
DOKU_NOTIFICATION_URL=https://your-domain.com/webhook/doku
```

### Testing Scenarios Matrix

| Payment Method | Create | Simulate | Webhook | Status Check | Refund |
|----------------|--------|----------|---------|--------------|--------|
| Virtual Account | ✓ | ✓ | ✓ | ✓ | ✗ |
| Credit Card (3DS) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Credit Card (Non-3DS) | ✓ | ✓ | ✓ | ✓ | ✓ |
| QRIS | ✓ | ✗ | ✓ | ✓ | ✗ |
| E-Wallet | ✓ | ✗ | ✓ | ✓ | ✗ |
| Convenience Store | ✓ | ✗ | ✓ | ✓ | ✗ |

### Common Testing Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Invalid Signature | Wrong secret key or parameter order | Verify secret key and sort parameters alphabetically |
| Webhook not received | URL not accessible or not HTTPS | Use publicly accessible HTTPS endpoint |
| 401 Unauthorized | Missing or invalid Client ID | Include Client ID in request headers |
| Transaction not in simulator | Using production endpoint | Verify using sandbox API endpoint |
| ngrok not working | DOKU blocks ngrok domains | Use localhost.run or deploy to staging server |

### Security Testing

- [ ] Verify signature validation on webhooks
- [ ] Test with tampered webhook payloads
- [ ] Ensure Secret Key is never logged
- [ ] Validate HTTPS-only enforcement
- [ ] Test idempotency on duplicate requests

### Migration to Production Checklist

Before going live:

- [ ] Switch to Production API endpoints
- [ ] Replace with Production credentials
- [ ] Update notification URLs to production endpoints
- [ ] Remove any test-specific code
- [ ] Enable production logging and monitoring
- [ ] Test with small transaction amounts first
- [ ] Monitor webhook delivery and response times

---

## Quick Reference

### Environment URLs

| Resource | Sandbox | Production |
|----------|---------|------------|
| API Base | `https://api-sandbox.doku.com` | `https://api.doku.com` |
| Dashboard | `https://sandbox.doku.com/bo/login` | `https://dashboard.doku.com/bo/login` |
| Simulator | `https://sandbox.doku.com/integration/simulator/` | N/A |
| Registration | `https://sandbox.doku.com/bo/sandbox-registration` | Contact DOKU |

### Required Headers

| Header | Description | Example |
|--------|-------------|---------|
| `Client-Id` | Your Client ID | `BRN-1234567890` |
| `Request-Id` | Unique request identifier | UUID v4 |
| `Request-Timestamp` | ISO 8601 timestamp | `2024-01-15T10:30:00Z` |
| `Signature` | HMAC-SHA256 signature | Base64 encoded |
| `Content-Type` | Always JSON | `application/json` |

### Golang Base URL Selection

```go
// Quick function to get the right base URL
func GetDOKUBaseURL(isProduction bool) string {
    if isProduction {
        return "https://api.doku.com"
    }
    return "https://api-sandbox.doku.com"
}
```

---

## Related Documentation

- **01-auth-and-signature.md**: Detailed authentication and signature generation
- **02-direct-api-va.md**: Virtual Account integration
- **03-direct-api-qris-ewallet.md**: QRIS and E-Wallet integration
- **04-doku-checkout-api.md**: Checkout API integration
- **05-check-status-api.md**: Transaction status checking
- **06-webhook-handler.md**: Webhook notification handling
- **07-payout-api.md**: Payout/withdrawal operations

---

*Last updated: 2026-03-11*
