---
title: Mobile-Specific API Endpoints
impact: HIGH
impactDescription: Enforces /api/mobile/v1/ endpoints for mobile apps
tags: mobile, api, endpoints, backend, api-v1
---

# Mobile-Specific API Endpoints

**Impact: HIGH**

**Mobile applications MUST use mobile-specific API endpoints** located at `/api/mobile/v1/` instead of the standard `/api/v1/` endpoints.

This ensures proper API versioning, mobile-specific response formatting, and separation between web and mobile concerns.

## Why Separate Mobile Endpoints?

- **Versioning**: Mobile apps may need different API versions than web
- **Response Optimization**: Mobile endpoints can return optimized payloads
- **Security**: Different authentication flows for mobile vs web
- **Feature Parity**: Mobile may have features not available on web and vice versa

## Endpoint Structure

| Feature | Mobile Endpoint | Web Endpoint |
|---------|----------------|---------------|
| Auth | `/api/mobile/v1/auth/*` | `/api/v1/auth/*` |
| Profile | `/api/mobile/v1/profile/*` | `/api/v1/profile/*` |
| Canteen | `/api/mobile/v1/canteen/*` | `/api/v1/canteen/*` |

## Correct Pattern: Mobile Service

```typescript
// ✅ CORRECT - Using mobile-specific endpoint
import { apiClient } from '@core/services/client';

export const authService = {
  login: async (credentials: LoginCredentials): Promise<AuthResponse> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.post<AuthResponse>(
      '/api/mobile/v1/auth/login',
      credentials
    );
    return response.data;
  },
  
  logout: async (): Promise<void> => {
    // ✅ Uses mobile-specific endpoint
    await apiClient.post('/api/mobile/v1/auth/logout');
  },
  
  refreshToken: async (refreshToken: string): Promise<TokenResponse> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.post<TokenResponse>(
      '/api/mobile/v1/auth/refresh',
      { refreshToken }
    );
    return response.data;
  }
};
```

## Correct Pattern: Profile Service

```typescript
// ✅ CORRECT - Profile uses mobile endpoint
export const profileService = {
  getProfile: async (): Promise<UserProfile> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.get<UserProfile>('/api/mobile/v1/profile');
    return response.data;
  },
  
  updateProfile: async (data: Partial<UserProfile>): Promise<UserProfile> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.patch<UserProfile>(
      '/api/mobile/v1/profile',
      data
    );
    return response.data;
  }
};
```

## Correct Pattern: Canteen Service

```typescript
// ✅ CORRECT - Canteen uses mobile endpoint
export const canteenService = {
  getMenu: async (params?: MenuParams): Promise<MenuResponse> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.get<MenuResponse>(
      '/api/mobile/v1/canteen/menu',
      { params }
    );
    return response.data;
  },
  
  createOrder: async (order: CreateOrderRequest): Promise<OrderResponse> => {
    // ✅ Uses mobile-specific endpoint
    const response = await apiClient.post<OrderResponse>(
      '/api/mobile/v1/canteen/orders',
      order
    );
    return response.data;
  }
};
```

## Incorrect Patterns (NEVER DO THIS)

```typescript
// ❌ WRONG - Using web endpoint for mobile
export const badAuthService = {
  login: async (credentials: LoginCredentials): Promise<AuthResponse> {
    // ❌ Using /api/v1/auth instead of /api/mobile/v1/auth
    const response = await apiClient.post<AuthResponse>(
      '/api/v1/auth/login', // ❌ WRONG
      credentials
    );
    return response.data;
  }
};
```

```typescript
// ❌ WRONG - Mixing mobile and web endpoints
export const badService = {
  getData: async () => {
    // ❌ Web endpoint for one call
    await apiClient.get('/api/v1/users');
    
    // ❌ Mobile endpoint for another - inconsistent
    await apiClient.get('/api/mobile/v1/profile');
  }
};
```

## Mobile Handler Location

**Backend handlers for mobile endpoints are located at:**
- `@academyhub-backend/internal/handler/mobile/`

**Mobile handler registration:**
- In `@academyhub-backend/cmd/server/main.go` under `mobileApiGroup`

## Requirements Summary

| Requirement | Details |
|-------------|---------|
| **MUST** | Mobile services call `/api/mobile/v1/` endpoints |
| **MUST NOT** | Mobile services call `/api/v1/` endpoints for auth, profile, or canteen |
| **NEVER** | Mix mobile and web endpoints in the same service |

## Verification

To check if your service uses correct endpoints:

```bash
# Should NOT find these patterns in mobile services:
grep -r "/api/v1/auth" academyhub-mobile/src/services  # ❌ Wrong
grep -r "/api/v1/profile" academyhub-mobile/src/services  # ❌ Wrong
grep -r "/api/v1/canteen" academyhub-mobile/src/services  # ❌ Wrong

# Should find these patterns in mobile services:
grep -r "/api/mobile/v1/auth" academyhub-mobile/src/services  # ✅ Correct
grep -r "/api/mobile/v1/profile" academyhub-mobile/src/services  # ✅ Correct
grep -r "/api/mobile/v1/canteen" academyhub-mobile/src/services  # ✅ Correct
```