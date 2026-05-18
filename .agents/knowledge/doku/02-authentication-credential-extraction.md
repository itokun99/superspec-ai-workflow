# 02. Authentication and Credential Extraction

## Overview

DOKU API uses signature-based authentication to verify request integrity. There are two main authentication environments: **Sandbox** (for testing) and **Production** (for live transactions). Each environment has distinct API credentials that must be managed separately.

---

## 1. Client ID and Secret Key Retrieval Procedures

### Step-by-Step Credential Retrieval

1. **Login to your DOKU Dashboard**
   - Navigate to the DOKU Merchant Portal at https://dashboard.doku.com/
   - Use your merchant credentials to access the dashboard

2. **Access API Keys Section**
   - Navigate to **Integrations** > **API Keys**
   - This section contains all your API authentication credentials

3. **Locate Your Credentials**
   - You will see the following credentials displayed:
     - **Client ID**: Your public identifier for API requests
     - **Secret Key**: Used to generate request signatures (keep confidential)
     - **API Keys**: Combination of Client ID and Secret Key

### Credential Location in DOKU Dashboard

The credentials are located on the **API Keys page** within the DOKU Dashboard under the "Integrations" section. This page displays both your **Client ID** and **Secret Key**, allowing you to copy them or save them in a safe location.

---

## 2. API Key Components Structure

### Key Components

| Component | Description | Visibility |
|-----------|-------------|------------|
| **Client ID** | Your public identifier for API requests | Public (Customer-Id header) |
| **Secret Key** | Used to generate request signatures | **Confidential** - never expose |
| **Merchant ID** | Additional identifier required in most API requests | Public |
| **Public Keys** | For signature verification (webhooks) | Public |

### Key Format and Structure

The API credentials typically follow this structure:

- **Client ID**: Alphanumeric identifier (e.g., `MERCHANT123`)
- **Secret Key**: Longer alphanumeric string for signature generation
- **API Keys**: Environment-specific (different for Sandbox vs Production)

**IMPORTANT**: All credentials are environment-specific - you will have different Client ID and Secret Key pairs for Sandbox and Production environments.

---

## 3. Token URL Configuration

### API Endpoints Pattern

- **Sandbox URLs**: `{{sandbox_url}}/api/v2/{service_name}` (for testing)
- **Production URLs**: `{{production_url}}/api/v2/{service_name}` (for live transactions)

### Credential Management URLs

| Environment | API Base URL Pattern |
|-------------|---------------------|
| Sandbox | `https://sandbox.doku.com/api/v2` |
| Production | Contact DOKU for production endpoint configuration |

### Signature Configuration Process

For the SNAP DIPC feature and other API calls, signatures are configured by:

1. Sort all request parameters alphabetically
2. Concatenate key=value pairs with `&`
3. Generate HMAC-SHA256 using the secret key
4. Add the signature to request header as `X-DOKU-Signature`

---

## 4. Sandbox vs Production Environment Comparison

### Environment Comparison Table

| Aspect | Sandbox | Production |
|--------|---------|------------|
| **Purpose** | Testing integration | Live transaction processing |
| **Credentials** | Dedicated test credentials | Separate live credentials |
| **Data** | Test data only | Real customer and transaction data |
| **Domain** | `sandbox.doku.com` | Merchant's production domain |
| **Transaction Limits** | May have limits | Full operational capabilities |
| **Financial Risk** | Zero financial risk | Live money involved |

### Credential Differences

| Credential Type | Sandbox | Production |
|----------------|---------|------------|
| **Client ID** | Test-specific identifier | Live production identifier |
| **Secret Key** | Test-specific key | Live production key |
| **Access Level** | Read/write for testing only | Full production access |
| **Usage Context** | Development and QA | Live customer transactions |

### Critical Security Requirements

- **NEVER use Production credentials in Sandbox environments**
- **Test with Sandbox credentials first** before going live
- **Each environment requires separate integration configuration**
- **Production credentials provide access to real monetary transactions**

---

## 5. Security Best Practices

### Storage Recommendations

| Practice | Implementation |
|----------|----------------|
| **Secure Storage** | Store Secret Keys as environment variables or secure secret managers |
| **No Frontend Exposure** | Never expose Secret Keys in frontend or client-side code |
| **Version Control** | Never commit actual credentials to version control (Git) |
| **Access Control** | Restrict access to credentials to authorized personnel only |
| **Dashboard Security** | Enable 2FA on the DOKU Merchant Dashboard |

### Transmission Security

| Practice | Implementation |
|----------|----------------|
| **HTTPS Only** | Always make API requests over secure HTTPS connections |
| **Signature Verification** | Validate signatures on webhook callbacks |
| **Proper Headers** | Use headers: `X-DOKU-Merchant-Id`, `X-DOKU-Signature`, `Content-Type: application/json` |
| **Parameter Ordering** | Sort parameters alphabetically when generating signatures |

### Handling Credentials

| Practice | Recommendation |
|----------|----------------|
| **Regular Rotation** | Periodically rotate credentials where possible |
| **Usage Monitoring** | Regularly audit API usage and access logs |
| **Confidentiality** | Keep Production credentials completely confidential |
| **CAUTION** | Production Client ID and Secret Key are your payment credentials |

### Technical Security Implementation

The authentication follows this signature generation algorithm:

```
signature = HMAC-SHA256(secret_key, sorted_parameters)
```

**Signature Generation Steps:**

1. Sort all request parameters alphabetically
2. Concatenate key=value pairs with `&`
3. Generate HMAC-SHA256 using secret key
4. Add signature to request header: `X-DOKU-Signature`

**Request Headers Required:**
- `X-DOKU-Merchant-Id`: Your merchant ID
- `X-DOKU-Signature`: Generated signature
- `Content-Type`: application/json

---

## 6. Authentication Flow Summary

### API Authentication Process

```
┌─────────────────────────────────────────────────────────────┐
│                     1. Request Preparation                   │
│  - Collect all request parameters                            │
│  - Sort parameters alphabetically                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     2. Signature Generation                  │
│  - Concatenate key=value pairs with &                        │
│  - Generate HMAC-SHA256 using Secret Key                     │
│  - Add to header: X-DOKU-Signature                           │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     3. Request Submission                    │
│  - Include: X-DOKU-Merchant-Id                               │
│  - Include: X-DOKU-Signature                                 │
│  - Include: Content-Type: application/json                  │
│  - Send to: Sandbox or Production endpoint                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     4. DOKU Verification                     │
│  - DOKU server generates signature locally                   │
│  - Compares with received signature                          │
│  - Returns success or signature error                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 7. Common Credential Errors

| Error | Cause | Solution |
|-------|-------|----------|
| **Invalid Signature** | Wrong Secret Key or unsorted parameters | Verify Secret Key and sort parameters |
| **401 Unauthorized** | Missing or invalid Client ID | Include X-DOKU-Merchant-Id header |
| **403 Forbidden** | Wrong environment credentials | Use correct Sandbox or Production keys |
| **400 Bad Request** | Incorrect signature format | Verify HMAC-SHA256 base64 encoding |

---

## 8. Quick Reference

### Credential Locations in Dashboard

1. Login to https://dashboard.doku.com/
2. Navigate to **Integrations** > **API Keys**
3. Copy **Client ID** and **Secret Key**

### Environment URLs

- **Sandbox**: `https://sandbox.doku.com/api/v2`
- **Production**: Contact DOKU for configuration

### Required Headers

| Header | Value |
|--------|-------|
| `X-DOKU-Merchant-Id` | Your Client ID |
| `X-DOKU-Signature` | HMAC-SHA256 signature |
| `Content-Type` | `application/json` |

---

*Last updated: {{date}}*

---

## Related Documentation

- **01-auth-and-signature.md**: Authentication and Signature generation details
- **06-webhook-handler.md**: Webhook notification and validation logic
- **DOKU Dashboard**: https://dashboard.doku.com/
- **API Reference**: https://developers.doku.com/
