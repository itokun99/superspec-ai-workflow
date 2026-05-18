---
name: bruno-api-testing
description: Create and maintain Bruno API collections for AcademyHub mobile app. Enforces .yml file format, mobile endpoint structure (/api/mobile/v1/), automatic JWT token assignment, and environment variable management.
origin: ECC
---

# Bruno API Testing

Create and maintain Bruno API collections for the AcademyHub mobile application. Bruno collections serve as the source of truth for API documentation and testing, kept in perfect synchronization with backend mobile handlers.

## When to Activate

- Creating new API endpoints for mobile consumption
- Updating existing endpoint documentation
- Adding authentication flows with automatic token assignment
- Setting up environment configurations
- Synchronizing collections with backend changes
- Documenting request/response examples

## Core Principles

1. **YML format only** — never use .bru files or Postman collections
2. **Mobile endpoints only** — always use `/api/mobile/v1/` base path
3. **Automatic token assignment** — login endpoints must set accessToken and refreshToken via runtime scripts
4. **Synchronization mandatory** — collections must mirror backend mobile handlers exactly
5. **Environment-driven** — all values (baseUrl, tokens) use environment variables

## File Format Requirements

### Extension and Format

- **MUST**: Use `.yml` extension (NOT `.bru`)
- **MUST**: Follow YAML format with proper indentation (2 spaces)
- **MUST NOT**: Use JSON format or other extensions
- **NEVER**: Mix `.bru` and `.yml` files in the same collection

### Naming Conventions

- **MUST**: Use Title Case with spaces: `Sign in.yml`, `Get profile.yml`
- **MUST**: Match exact Swagger summary text from backend handlers
- **MUST NOT**: Use camelCase, snake_case, or kebab-case
- **NEVER**: Use abbreviated names like `signin.yml` or `getProfile.yml`

## Mobile Endpoint Structure

### Base URL Pattern

ALL mobile endpoints **MUST** use this exact structure:

```yaml
url: "{{baseUrl}}/api/mobile/v1/[module]/[endpoint]"
```

| Component | Value | Example |
|-----------|-------|---------|
| Base | `{{baseUrl}}` | `http://localhost:8080` |
| Mobile Path | `/api/mobile/v1/` | Fixed prefix |
| Module | `auth`, `profile`, `canteen` | Functional area |
| Endpoint | `signin`, `orders`, `products` | Specific operation |

### Module Organization

Collections **MUST** be organized by backend module structure:

```
Mobile App/
├── Auth/                    # /api/mobile/v1/auth/*
│   ├── Sign in.yml
│   ├── Register.yml
│   ├── Refresh.yml
│   ├── Me.yml
│   └── Get permissions.yml
├── Profile/                 # /api/mobile/v1/profile/*
│   ├── Get user profile.yml
│   ├── Update user profile.yml
│   └── Update user password.yml
└── Canteen/                  # /api/mobile/v1/canteen/*
    ├── Orders/
    ├── Products/
    └── Categories/
```

### Required Folder Files

Every folder **MUST** have a `folder.yml`:

```yaml
info:
  name: Auth
  type: folder
  seq: 1
```

## Endpoint YAML Structure

### Complete Endpoint Template

```yaml
info:
  name: User sign-in (Mobile)
  type: http
  seq: 1

http:
  method: POST
  url: "{{baseUrl}}/api/mobile/v1/auth/signin"
  headers:
    - name: X-Device-Fingerprint
      value: "{{deviceFingerprint}}"
    - name: Content-Type
      value: application/json
  body:
    type: json
    data: |-
      {
        "email": "user@example.com",
        "password": "securepassword123"
      }
  auth:
    type: bearer
    token: "{{accessToken}}"

runtime:
  scripts:
    - type: after-response
      code: |-
        // Post-response script for token extraction

tests:
  - name: Status code is 200
    condition: res.status eq 200

settings:
  encodeUrl: true
  timeout: 10000
  followRedirects: true
  maxRedirects: 5

examples:
  - name: 200 OK - Success
    request:
      url: "{{baseUrl}}/api/mobile/v1/auth/signin"
      method: POST
    response:
      statusText: OK
      body:
        type: json
        data: |-
          {
            "status": 200,
            "message": "successfully sign-in",
            "code": "LOGIN_SUCCESS",
            "data": { ... }
          }
```

## Automatic JWT Token Assignment

### Login Endpoint Script (REQUIRED)

Every sign-in endpoint **MUST** include this runtime script to automatically capture tokens:

```yaml
runtime:
  scripts:
    - type: after-response
      code: |-
        try {
          const apiRes = res.getBody();
          
          // Handle both success (with data wrapper) and direct response formats
          let data = apiRes;
          if (apiRes && typeof apiRes === 'object' && apiRes.data) {
            data = apiRes.data;
          }
          
          const accessToken = data?.access_token;
          const refreshToken = data?.refresh_token;

          if (accessToken) {
            bru.setEnvVar("accessToken", accessToken);
          }
          
          if (refreshToken) {
            bru.setEnvVar("refreshToken", refreshToken);
          }
        } catch (error) {
          console.log("Error setting auth tokens:", error);
        }
```

### Token Refresh Script (REQUIRED)

Every token refresh endpoint **MUST** update both tokens:

```yaml
runtime:
  scripts:
    - type: after-response
      code: |-
        try {
          const apiRes = res.getBody();
          let data = apiRes;
          if (apiRes && typeof apiRes === 'object' && apiRes.data) {
            data = apiRes.data;
          }
          
          const accessToken = data?.access_token;
          const refreshToken = data?.refresh_token;

          if (accessToken) {
            bru.setEnvVar("accessToken", accessToken);
          }
          
          if (refreshToken) {
            bru.setEnvVar("refreshToken", refreshToken);
          }
        } catch (error) {
          console.log("Error updating tokens:", error);
        }
```

### How It Works

1. **User executes sign-in**: Sends credentials to `/api/mobile/v1/auth/signin`
2. **Script runs after response**: Extracts `access_token` and `refresh_token` from response
3. **Environment variables updated**: `bru.setEnvVar()` persists tokens to current environment
4. **Subsequent requests authenticated**: Protected endpoints use `"{{accessToken}}"` automatically

## Environment Variable Management

### Environment File Structure

Create environment files in `environments/` directory:

```yaml
# environments/Local.yml
name: Local
variables:
  - name: baseUrl
    value: http://localhost:8080
  - name: accessToken
    value: ""
  - name: refreshToken
    value: ""
  - name: deviceFingerprint
    value: "test-device-id-123"
```

```yaml
# environments/Development.yml
name: Development
variables:
  - name: baseUrl
    value: https://staging-api.academyhub.id
  - name: accessToken
    value: ""
  - name: refreshToken
    value: ""
  - name: deviceFingerprint
    value: "staging-device-456"
```

### Standard Variables

| Variable | Purpose | Set By |
|----------|---------|--------|
| `baseUrl` | API base URL | Manual config |
| `accessToken` | JWT access token | Sign-in script |
| `refreshToken` | JWT refresh token | Sign-in script |
| `deviceFingerprint` | Device identification | Manual config |

### Path Parameters

Use descriptive variable names for path parameters:

```yaml
http:
  url: "{{baseUrl}}/api/mobile/v1/canteen/products/{{product_id}}"
```

Common patterns:
- `{{user_id}}` - User identifier
- `{{student_id}}` - Student identifier
- `{{order_id}}` - Order identifier
- `{{product_id}}` - Product identifier
- `{{category_id}}` - Category identifier

### Query Parameters

Include query parameters directly in URL:

```yaml
http:
  url: "{{baseUrl}}/api/mobile/v1/canteen/products-by-category?category_id={{category_id}}"
```

## Authentication Patterns

### Public Endpoints (No Auth)

Sign-in, register, forget-password, reset-password:

```yaml
http:
  method: POST
  url: "{{baseUrl}}/api/mobile/v1/auth/signin"
  # No auth section for public endpoints
```

### Protected Endpoints (Bearer Token)

All other endpoints require bearer token:

```yaml
http:
  method: GET
  url: "{{baseUrl}}/api/mobile/v1/auth/me"
  auth:
    type: bearer
    token: "{{accessToken}}"
```

### Required Headers

Include standard headers on all requests:

```yaml
http:
  headers:
    - name: Content-Type
      value: application/json
    - name: X-Device-Fingerprint
      value: "{{deviceFingerprint}}"
```

## Response Examples

### Success Example (200/201)

```yaml
examples:
  - name: 200 OK - Success
    request:
      url: "{{baseUrl}}/api/mobile/v1/auth/signin"
      method: POST
    response:
      statusText: OK
      headers:
        - name: content-type
          value: application/json; charset=utf-8
      body:
        type: json
        data: |-
          {
            "status": 200,
            "message": "successfully sign-in",
            "code": "LOGIN_SUCCESS",
            "data": {
              "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
              "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
              "user": { ... }
            }
          }
```

### Error Example (4xx/5xx)

```yaml
examples:
  - name: 422 Unprocessable Entity - Invalid Credentials
    request:
      url: "{{baseUrl}}/api/mobile/v1/auth/signin"
      method: POST
    response:
      statusText: Unprocessable Entity
      body:
        type: json
        data: |-
          {
            "status": 422,
            "message": "Invalid credentials",
            "code": "LOGIN_FAILED",
            "data": null
          }
```

### Common Error Codes

Document these standard error codes:

| Code | Status | Meaning |
|------|--------|---------|
| `VALIDATION_ERROR` | 422 | Request validation failed |
| `LOGIN_FAILED` | 422 | Authentication failed |
| `UNAUTHORIZED` | 401 | Missing or invalid token |
| `FORBIDDEN` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `CONFLICT` | 409 | Resource conflict |
| `INTERNAL_SERVER_ERROR` | 500 | Server error |

## Synchronization Requirements

### Pre-Commit Checklist

Before committing Bruno collection changes:

- [ ] All endpoints exist in backend mobile handlers
- [ ] URLs exactly match backend route registration
- [ ] HTTP methods match backend handler methods
- [ ] Request bodies match DTO validation requirements
- [ ] Response examples match actual backend responses
- [ ] Folder structure mirrors backend module organization
- [ ] File names match Swagger documentation summaries

### Synchronization Triggers

Update Bruno collections when:

1. **New mobile handler created** → Create corresponding folder and endpoints
2. **Endpoint modified in backend** → Update request/response examples
3. **Route path changed** → Update URL in all affected .yml files
4. **DTO validation updated** → Update request body examples
5. **Authentication flow changed** → Update auth configuration

### Drift Prevention

- Bruno collections are **source of truth** for mobile team API consumption
- Backend changes **must be reflected** in Bruno before mobile implementation
- Never implement mobile features against undocumented endpoints
- Never allow Bruno collections to become outdated

## Complete Example: Sign In Endpoint

```yaml
info:
  name: User sign-in (Mobile)
  type: http
  seq: 1

http:
  method: POST
  url: "{{baseUrl}}/api/mobile/v1/auth/signin"
  headers:
    - name: X-Device-Fingerprint
      value: "{{deviceFingerprint}}"
    - name: Content-Type
      value: application/json
  body:
    type: json
    data: |-
      {
        "email": "canteen1.alikhlas@example.com",
        "password": "Admin123!"
      }

runtime:
  scripts:
    - type: after-response
      code: |-
        try {
          const apiRes = res.getBody();
          let data = apiRes;
          if (apiRes && typeof apiRes === 'object' && apiRes.data) {
            data = apiRes.data;
          }
          
          const accessToken = data?.access_token;
          const refreshToken = data?.refresh_token;

          if (accessToken) {
            bru.setEnvVar("accessToken", accessToken);
          }
          
          if (refreshToken) {
            bru.setEnvVar("refreshToken", refreshToken);
          }
        } catch (error) {
          console.log("Error setting auth tokens:", error);
        }

settings:
  encodeUrl: true
  timeout: 10000
  followRedirects: true
  maxRedirects: 5

examples:
  - name: 200 OK - Success
    request:
      url: "{{baseUrl}}/api/mobile/v1/auth/signin"
      method: POST
    response:
      statusText: OK
      body:
        type: json
        data: |-
          {
            "status": 200,
            "message": "successfully sign-in",
            "code": "LOGIN_SUCCESS",
            "data": {
              "access_token": "eyJhbGciOiJIUzI1NiIs...",
              "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
              "user": {
                "id": 1,
                "email": "user@example.com",
                "name": "User Name"
              }
            }
          }

  - name: 422 Unprocessable Entity - Invalid Credentials
    request:
      url: "{{baseUrl}}/api/mobile/v1/auth/signin"
      method: POST
    response:
      statusText: Unprocessable Entity
      body:
        type: json
        data: |-
          {
            "status": 422,
            "message": "Invalid credentials",
            "code": "LOGIN_FAILED",
            "data": null
          }
```

## Complete Example: Protected Endpoint

```yaml
info:
  name: Get user profile
  type: http
  seq: 1

http:
  method: GET
  url: "{{baseUrl}}/api/mobile/v1/profile"
  headers:
    - name: X-Device-Fingerprint
      value: "{{deviceFingerprint}}"
    - name: Content-Type
      value: application/json
  auth:
    type: bearer
    token: "{{accessToken}}"

settings:
  encodeUrl: true
  timeout: 10000
  followRedirects: true
  maxRedirects: 5

examples:
  - name: 200 OK - Success
    request:
      url: "{{baseUrl}}/api/mobile/v1/profile"
      method: GET
    response:
      statusText: OK
      body:
        type: json
        data: |-
          {
            "status": 200,
            "message": "success",
            "code": "SUCCESS",
            "data": {
              "id": 1,
              "email": "user@example.com",
              "name": "User Name",
              "phone": "081234567890"
            }
          }

  - name: 401 Unauthorized - Invalid Token
    request:
      url: "{{baseUrl}}/api/mobile/v1/profile"
      method: GET
    response:
      statusText: Unauthorized
      body:
        type: json
        data: |-
          {
            "status": 401,
            "message": "Invalid or expired token",
            "code": "UNAUTHORIZED",
            "data": null
          }
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correct Approach |
|--------------|--------------|------------------|
| Using `.bru` files | Inconsistent format, harder to review | Use `.yml` exclusively |
| Hardcoded tokens | Tokens expire, security risk | Use `"{{accessToken}}"` variable |
| Web endpoints `/api/v1/` | Mobile uses different routes | Use `/api/mobile/v1/` only |
| Missing runtime scripts | Manual token copying | Auto-assign via after-response script |
| No error examples | Incomplete documentation | Include 4xx/5xx examples |
| camelCase filenames | Inconsistent with Swagger | Use Title Case with spaces |
| Static base URLs | Environment-specific values | Use `"{{baseUrl}}"` variable |
| No folder.yml files | Broken folder structure | Include folder.yml in every directory |
