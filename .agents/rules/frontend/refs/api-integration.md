# RTK Query API Integration

RTK Query patterns for academyhub-frontend. For state management conventions see `state-management.md` in this directory.

---

## 1. Base Query Setup

`services/api.ts` exports `apiSlice` with a `baseQueryWithReauth` wrapper around `fetchBaseQuery`.

```typescript
// services/api.ts
const baseQueryWithReauth = async (args, api, extraOptions) => {
  let result = await realBaseQuery(args, api, extraOptions);

  if (result?.error?.status === 401) {
    // attempt token refresh
    const refresh = await realBaseQuery({
      url: API_ENDPOINTS.AUTH.REFRESH,
      method: 'POST',
      body: { refresh_token: api.getState().auth.refreshToken },
      credentials: 'include',
    }, api, extraOptions);

    if (refresh?.data) {
      const { accessToken, refreshToken, user } = extractTokens(refresh.data);
      api.dispatch(setCredentials({ user, accessToken, refreshToken }));
      result = await realBaseQuery(args, api, extraOptions); // retry once
    } else {
      api.dispatch(logout());
    }
  }
  return result;
};

export const apiSlice = createApi({
  reducerPath: "api",
  baseQuery: baseQueryWithReauth,
  tagTypes: [ /* listed in section 6 */ ],
  endpoints: () => ({}),
});
```

`realBaseQuery` uses `API_BASE_URL` from `services/config.ts` (defaults to `/api/v1` for Next.js proxy in dev).

---

## 2. Endpoint Organization

Module endpoints are registered via `apiSlice.injectEndpoints` in service files. This keeps `api.ts` unchanged as modules are added.

**File location:** `services/<module>/<module>.service.ts`

```typescript
// services/auth/auth.service.ts
export const authApi = apiSlice.injectEndpoints({
  endpoints: (builder) => ({
    signin: builder.mutation<AuthResponse, LoginRequest>({
      query: (creds) => ({
        url: API_ENDPOINTS.AUTH.SIGNIN,
        method: 'POST',
        body: creds,
        credentials: 'include',
      }),
      transformResponse: (response: any) => {
        const data = response?.data || {};
        return { user: data.user, accessToken: data.access_token, refreshToken: data.refresh_token };
      },
    }),
    getCurrentUser: builder.query<{ success: boolean; user: User }, void>({
      query: () => ({ url: API_ENDPOINTS.PROFILE.ROOT, credentials: 'include' }),
    }),
  }),
});

export const { useSigninMutation, useGetCurrentUserQuery } = authApi;
```

---

## 3. Centralized Endpoint Constants

All API paths live in `services/api-endpoints.ts`. Service files reference these constants — no hardcoded strings.

```typescript
// services/api-endpoints.ts
export const API_ENDPOINTS = {
  AUTH: { SIGNIN: '/api/v1/auth/signin', REFRESH: '/api/v1/auth/refresh', ME: '/api/v1/profile' },
  MANAGEMENT_student: {
    DATA_student: {
      ROOT: '/api/v1/student-management/data-student',
      LIST: '/api/v1/student-management/data-student',
      DETAIL: (id: string) => `/api/v1/student-management/data-student/${id}`,
      CREATE: '/api/v1/student-management/data-student/tambah',
    },
  },
  // ... all modules
} as const;
```

Pattern per module: `ROOT`, `LIST`, `DETAIL(id)`, `ADD`, `CREATE`, `UPDATE(id)`, `DELETE(id)`.

---

## 4. Auth Header Injection

`prepareHeaders` in `realBaseQuery` injects headers on every request:

| Header | Source |
|--------|--------|
| `Authorization` | Bearer token from Redux `state.auth.accessToken` |
| `X-Device-Fingerprint` | localStorage (`deviceFingerprint` key, browser-only) |
| `X-Selected-AcademyHub-ID` | Redux `state.auth.user.academyhub_id` |

```typescript
prepareHeaders: (headers, { getState }) => {
  const fp = getOrCreateDeviceFingerprint();
  if (fp) headers.set('X-Device-Fingerprint', fp);

  const state = getState() as RootState | undefined;
  const token = state?.auth?.accessToken;
  if (token) headers.set('Authorization', `Bearer ${token}`);

  const academyhubId = state?.auth?.user?.academyhub_id;
  if (academyhubId) headers.set('X-Selected-AcademyHub-ID', String(academyhubId));

  return headers;
}
```

Device fingerprint reuses a UUID stored in localStorage; generated via `crypto.randomUUID()` when available.

---

## 5. Token Refresh on 401

`baseQueryWithReauth` intercepts 401 responses:

1. POST to `/auth/refresh` with current `refreshToken`
2. On success: dispatch new credentials to Redux, retry original request
3. On failure: dispatch `logout()`

Token extraction handles nested `data` wrappers from the backend response shape.

---

## 6. Mock Mode

When `NEXT_PUBLIC_USE_MOCK=true`, auth middleware is bypassed:

```typescript
// middleware.ts
if (process.env.NEXT_PUBLIC_USE_MOCK === 'true') {
  return NextResponse.next(); // skip auth guard
}
```

Service hooks are identical between mock and real API. To switch: set `NEXT_PUBLIC_API_BASE_URL` and disable mock mode.

---

## 7. Tag-Based Cache Invalidation

### Defined Tags (43 total)

```typescript
tagTypes: [
  "auth", "berita", "biaya-operasional", "dashboard", "data-kelulusan-alumni",
  "dewan-kemakmuran-masjid", "jadwal-kunjungan", "kegiatan",
  "klinik-health-student", "communication-informasi", "kontak",
  "laporan-whistleblow", "academic", "management-donasi",
  "management-ekstrakurikuler", "management-hak-akses", "management-help-desk",
  "management-keamanan", "finance", "management-perjalanan-umroh",
  "management-school-institution", "student-management", "dormitory-management",
  "room-management", "hr-management", "management-surat-masuk-dan-Keluar",
  "management-tabungan-student", "management-tip-penteachers", "management-usaha-institution",
  "marketplace", "nilai-ujian", "new-student-admission", "profile",
  "tentang", "common",
]
```

### Usage

```typescript
// Query: marks cache
getList: builder.query({ query: () => '/list', providesTags: ['student-management'] }),
getById: builder.query({ query: (id) => `/list/${id}`, providesTags: (r, e, id) => [{ type: 'student-management', id }] }),

// Mutation: invalidates cache
createItem: builder.mutation({ query: (body) => ({ url: '/create', method: 'POST', body }), invalidatesTags: ['student-management'] }),
updateItem: builder.mutation({ query: ({ id, body }) => ({ url: `/update/${id}`, method: 'PUT', body }), invalidatesTags: (r, e, { id }) => ['student-management', { type: 'student-management', id }] }),
```

### Cross-Invalidation

Mutations can invalidate multiple related tags:

```typescript
invalidatesTags: (r, e, { id }) => [
  { type: 'student-management', id: `info-kelas-${id}` },
  'student-management', 'dormitory-management', 'room-management',
]
```

This refreshes dormitory and room occupancy when a student's class assignment changes.
