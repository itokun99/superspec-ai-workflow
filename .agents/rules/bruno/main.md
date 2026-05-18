# 🔄 BRUNO COLLECTION DIRECTIVES (@academyhub-bruno/Mobile App/)

**Last Updated**: 2026-03-26  
**Version**: 1.0

## 🎯 SUMMARY

**Strict architectural guardrails** for @academyhub-bruno/Mobile App/ collections to ensure **perfect synchronization** with @academyhub-backend/mobile handlers and @academyhub-mobile services. **AI agents MUST follow without exception** to prevent documentation drift and integration failures.

---

## 🔥 DIRECTIVE 1: MOBILE API ENDPOINT SYNCHRONIZATION (MANDATORY)

### BASE URL STRUCTURE
**ALL Mobile App Bruno collections MUST use the exact endpoint structure from backend handlers:**

- **Base Path**: `/api/mobile/v1/`
- **Module Structure**: `[module]/[endpoint]`
- **Version**: Always `v1` for mobile endpoints

### ENDPOINT MIRRORING RULES
MUST: Bruno collections **MUST exactly mirror** backend mobile handler routes  
MUST: File names **MUST match** Swagger endpoint summaries  
MUST NOT: Create endpoints that don't exist in backend  
NEVER: Use web endpoints (`/api/v1/`) in Mobile App collections  

### CURRENT MOBILE MODULE STRUCTURE
Based on backend implementation, Mobile App collections **MUST** be organized as:

```
Mobile App/
├── Auth/                    # /api/mobile/v1/auth/*
├── Profile/                 # /api/mobile/v1/profile/*
└── Canteen/                  # /api/mobile/v1/canteen/*
    ├── Orders/              # /api/mobile/v1/canteen/orders/*
    ├── Products/            # /api/mobile/v1/canteen/products/*
    └── Categories/          # /api/mobile/v1/canteen/categories/*
```

### AUTHENTICATION ENDPOINTS (Auth/ directory)
- `Sign in.yml` → POST `/api/mobile/v1/auth/signin`
- `Register.yml` → POST `/api/mobile/v1/auth/register`  
- `Refresh.yml` → POST `/api/mobile/v1/auth/refresh`
- `Forget password.yml` → POST `/api/mobile/v1/auth/forget-password`
- `Reset password.yml` → POST `/api/mobile/v1/auth/reset-password`
- `Me.yml` → GET `/api/mobile/v1/auth/me`
- `Get permissions.yml` → GET `/api/mobile/v1/auth/permissions`

### PROFILE ENDPOINTS (Profile/ directory)
- `Get profile.yml` → GET `/api/mobile/v1/profile`
- `Update profile.yml` → PATCH `/api/mobile/v1/profile`
- `Update password.yml` → PATCH `/api/mobile/v1/profile/password`

### canteen ENDPOINTS (Canteen/ subdirectories)
**Orders/**
- `Create order.yml` → POST `/api/mobile/v1/canteen/orders`
- `Get order.yml` → GET `/api/mobile/v1/canteen/orders/{{order_id}}`
- `Get orders by student.yml` → GET `/api/mobile/v1/canteen/orders-by-student/{{student_id}}`

**Products/**
- `Get products.yml` → GET `/api/mobile/v1/canteen/products`
- `Create product.yml` → POST `/api/mobile/v1/canteen/products`
- `Get product.yml` → GET `/api/mobile/v1/canteen/products/{{product_id}}`
- `Update product.yml` → PUT `/api/mobile/v1/canteen/products/{{product_id}}`
- `Delete product.yml` → DELETE `/api/mobile/v1/canteen/products/{{product_id}}`
- `Get products by category.yml` → GET `/api/mobile/v1/canteen/products-by-category?category_id={{category_id}}`
- `Upload product image.yml` → POST `/api/mobile/v1/canteen/products/upload-image`

**Categories/**
- `Get categories.yml` → GET `/api/mobile/v1/canteen/categories`
- `Create category.yml` → POST `/api/mobile/v1/canteen/categories`
- `Get category.yml` → GET `/api/mobile/v1/canteen/categories/{{category_id}}`
- `Update category.yml` → PUT `/api/mobile/v1/canteen/categories/{{category_id}}`
- `Delete category.yml` → DELETE `/api/mobile/v1/canteen/categories/{{category_id}}`

---

## 🔥 DIRECTIVE 2: BRUNO FILE STRUCTURE & NAMING (ZERO TOLERANCE)

### FILE EXTENSION & FORMAT
MUST: Use `.yml` extension (NOT `.bru`)  
MUST: Follow YAML format with proper indentation  
MUST NOT: Use JSON format or other extensions  
NEVER: Mix `.bru` and `.yml` files in the same collection

### FILE NAMING CONVENTIONS
MUST: Use **Title Case** with spaces: `Sign in.yml`, `Get profile.yml`  
MUST: Match **exact Swagger summary text** from backend handlers  
MUST NOT: Use camelCase, snake_case, or kebab-case  
NEVER: Use abbreviated names like `signin.yml` or `getProfile.yml`

### FOLDER STRUCTURE REQUIREMENTS
MUST: Each module **MUST have** `folder.yml` at root level  
MUST: Subdirectories **MUST have** their own `folder.yml`  
MUST: Follow **exact functional grouping** from backend handlers  
MUST NOT: Create flat structure - **always nest by functionality**

### FOLDER.YML STRUCTURE
```yaml
info:
  name: [Folder Name]
  type: folder
seq: [sequence_number]
```

**Example - Auth/folder.yml:**
```yaml
info:
  name: Auth
  type: folder
seq: 1
```

**Example - Canteen/Products/folder.yml:**
```yaml
info:
  name: Products
  type: folder
seq: 3
```

---

## 🔥 DIRECTIVE 3: ENDPOINT YAML STRUCTURE (MANDATORY)

### REQUIRED SECTIONS
**EVERY .yml endpoint file MUST contain these sections in order:**

1. `info:` section
2. `http:` section  
3. `runtime:` section (if needed)
4. `settings:` section
5. `examples:` section

### INFO SECTION (MANDATORY)
```yaml
info:
  name: [Exact endpoint name from Swagger]
  type: http
  seq: [sequential number within folder]
```

### HTTP SECTION (MANDATORY)
#### URL FORMAT
MUST: Use `{{baseUrl}}/api/mobile/v1/[module]/[endpoint]`  
MUST: Include path parameters as `{{parameter_name}}`  
MUST: Include query parameters in URL with proper encoding

#### AUTHENTICATION
MUST: Public auth endpoints (signin, register, etc.) → **NO auth section**  
MUST: Protected endpoints → Include bearer token auth:
```yaml
auth:
  mode: bearer
  bearer:
    token: "{{accessToken}}"
```

#### HEADERS
MUST: Include standard headers:
```yaml
headers:
  - key: Content-Type
    value: application/json
    enabled: true
  - key: X-Device-Fingerprint  
    value: "{{deviceFingerprint}}"
    enabled: true
```

#### REQUEST BODY
MUST: Only include `body` section for POST/PUT/PATCH requests  
MUST: Use JSON format with proper indentation  
MUST: Include all required fields from DTO validation

**Example body structure:**
```yaml
body:
  mode: json
  json: |
    {
      "email": "user@example.com",
      "password": "securepassword123"
    }
```

### SETTINGS SECTION (MANDATORY)
```yaml
settings:
  encodeUrl: true
  timeout: 10000
  followRedirects: true
  maxRedirects: 5
```

### EXAMPLES SECTION (MANDATORY)
MUST: Include **at least two examples**: success (200/201) and error (4xx/5xx)  
MUST: Match **exact response format** from backend `utils.HandleResponse`  
MUST: Include proper status codes and response structures

**Success Example:**
```yaml
examples:
  - name: "200 OK - Success"
    status: 200
    body: |
      {
        "success": true,
        "message": "successfully sign-in",
        "code": "LOGIN_SUCCESS",
        "data": {
          "access_token": "jwt_token_here",
          "refresh_token": "refresh_token_here",
          "user": {
            "id": 1,
            "email": "user@example.com",
            "name": "John Doe"
          }
        }
      }
```

**Error Example:**
```yaml
  - name: "422 Unprocessable Entity - Invalid Credentials"
    status: 422
    body: |
      {
        "success": false,
        "message": "Invalid credentials",
        "code": "LOGIN_FAILED",
        "error": null
      }
```

---

## 🔥 DIRECTIVE 4: ENVIRONMENT & VARIABLE MANAGEMENT

### BASE URL CONFIGURATION
MUST: Use `{{baseUrl}}` variable for all endpoints  
MUST: Define baseUrl in environment files:
- `environments/Development.yml` → `baseUrl: http://localhost:8080`
- `environments/Staging.yml` → `baseUrl: https://staging-api.example.com`  
- `environments/Production.yml` → `baseUrl: https://api.example.com`

### AUTHENTICATION VARIABLES
MUST: Use these standard variables for protected endpoints:
- `{{accessToken}}` - JWT access token
- `{{deviceFingerprint}}` - Device fingerprint header

### PATH PARAMETER VARIABLES  
MUST: Use descriptive variable names:
- `{{user_id}}`, `{{student_id}}`, `{{order_id}}`, `{{product_id}}`, `{{category_id}}`

### QUERY PARAMETER HANDLING
MUST: Include query parameters directly in URL:
```yaml
url: "{{baseUrl}}/api/mobile/v1/canteen/products-by-category?category_id={{category_id}}"
```

---

## 🔥 DIRECTIVE 5: VALIDATION & SYNCHRONIZATION PROTOCOLS

### PRE-COMMIT VALIDATION CHECKLIST
Before committing any Bruno collection changes, **MUST verify**:

- [ ] All endpoints **exist in backend mobile handlers**
- [ ] URLs **exactly match** backend route registration
- [ ] HTTP methods **match** backend handler methods  
- [ ] Request bodies **match** DTO validation requirements
- [ ] Response examples **match** actual backend responses
- [ ] Folder structure **mirrors** backend module organization
- [ ] File names **match** Swagger documentation summaries

### SYNCHRONIZATION TRIGGERS
MUST update Bruno collections when:

1. **New mobile handler created** → Create corresponding folder and endpoints
2. **Endpoint modified in backend** → Update request/response examples
3. **Route path changed** → Update URL in all affected .yml files
4. **DTO validation updated** → Update request body examples
5. **Authentication flow changed** → Update auth configuration

### DRIFT PREVENTION RULES
MUST: Bruno collections are **source of truth** for mobile team API consumption  
MUST: Backend changes **MUST be reflected** in Bruno before mobile implementation  
MUST NOT: Implement mobile features against undocumented endpoints  
NEVER: Allow Bruno collections to become outdated

---

## 🔥 DIRECTIVE 6: ERROR HANDLING & RESPONSE DOCUMENTATION

### STANDARD ERROR RESPONSE FORMAT
All mobile API errors follow this pattern:
```json
{
  "success": false,
  "message": "[human readable message]",
  "code": "[ERROR_CODE]",
  "error": [null or error details]
}
```

### COMMON ERROR CODES TO DOCUMENT
- `VALIDATION_ERROR` - Request validation failed
- `LOGIN_FAILED` - Authentication failed  
- `UNAUTHORIZED` - Missing or invalid token
- `FORBIDDEN` - Insufficient permissions
- `NOT_FOUND` - Resource not found
- `CONFLICT` - Resource conflict (duplicate, etc.)
- `INTERNAL_SERVER_ERROR` - Server error

### SUCCESS RESPONSE FORMAT
All mobile API successes follow this pattern:
```json
{
  "success": true,
  "message": "[success message]", 
  "code": "[SUCCESS_CODE]",
  "data": [response data]
}
```

### EXAMPLE DOCUMENTATION REQUIREMENTS
MUST: Document **all possible status codes** for each endpoint  
MUST: Include **realistic error scenarios** in examples  
MUST: Show **actual field names** and data types in responses  
MUST NOT: Use placeholder text like "example data"  
NEVER: Skip error response documentation

---