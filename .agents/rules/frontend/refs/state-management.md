# State Management — Redux + RTK Query

Documentation for state management patterns in academyhub-frontend using Redux Toolkit (RTK) and RTK Query.

---

## 1. Store Organization

Location: `redux/store.ts`

Store uses single-slice-per-module pattern with strict separation between server state and UI state.

```typescript
export const store = configureStore({
  reducer: {
    [apiSlice.reducerPath]: apiSlice.reducer,  // RTK Query cache
    auth: authReducer,
    dashboard: dashboardReducer,
    management_student: managementstudentReducer,
    management_finance: financeReducer,
    // ... 31 domain slices total
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware().concat(apiSlice.middleware),
});
```

**Struktur:**

| Layer | Purpose | Tool |
|-------|---------|------|
| `apiSlice` | Server state, HTTP caching, cache invalidation | RTK Query |
| `auth` slice | Authentication credentials + tokens | Redux slice |
| `dashboard` slice | UI state (sidebar, role, refresh) | Redux slice |
| `<module>` slices | Feature UI state, form data, selections | Redux slice |

---

## 2. Slice Naming Convention

All domain slices use **snake_case** for store keys and **kebab-case** for directory names:

| Store Key | Directory | Description |
|-----------|-----------|-------------|
| `management_student` | `redux/slices/student-management/` | Student management |
| `management_finance` | `redux/slices/finance/` | Finance |
| `management_academic` | `redux/slices/academic/` | Academic |
| `admission` | `redux/slices/new-student-admission/` | New student admission |
| `klinik_health_student` | `redux/slices/klinik-health-student/` | Health clinic |
| `dashboard` | `redux/slices/dashboard/` | UI state |
| `auth` | `redux/slices/auth/` | Authentication |

File naming in slices: `<feature>.slice.ts` (example: `student.slice.ts`, `finance.slice.ts`).

---

## 3. UI State vs Server State Separation

**Server state** (API data) is managed by RTK Query via `apiSlice.injectEndpoints`.

**UI state** is managed by Redux slices using `createSlice`.

### Contoh UI State (dashboard.slice.ts)

```typescript
interface DashboardUiState {
  isSidebarOpen: boolean;
  activeRole: string | null;
  refreshInterval: number;  // seconds
}

const initialState: DashboardUiState = {
  isSidebarOpen: true,
  activeRole: null,
  refreshInterval: 60,
};

export const dashboardSlice = createSlice({
  name: 'dashboard',
  initialState,
  reducers: {
    toggleSidebar: (state) => { state.isSidebarOpen = !state.isSidebarOpen; },
    setSidebarOpen: (state, action: PayloadAction<boolean>) => { state.isSidebarOpen = action.payload; },
    setActiveRole: (state, action: PayloadAction<string | null>) => { state.activeRole = action.payload; },
    setRefreshInterval: (state, action: PayloadAction<number>) => { state.refreshInterval = action.payload; },
  },
});
```

### Decision Matrix

| State Type | Storage | Invalidation | Example |
|------------|---------|--------------|---------|
| Server data (API responses) | RTK Query cache | Tag-based invalidation | Student list, transaction records |
| UI state (toggles, selections) | Redux slice | Manual dispatch | `isSidebarOpen`, `activeRole` |
| Form draft data | Redux slice | Manual reset | Filter values, pagination |
| Persistent auth | Redux slice + localStorage | Manual logout | Access token, user profile |

---

## 4. RTK Query Boundaries: When to Use Slices vs Queries

**Use RTK Query endpoints** for:
- Data from backend API
- Automatic cache with tag-based invalidation
- Built-in loading/error states
- Optimistic updates

**Use Redux slices** for:
- UI state not from API
- Form state before submission
- Feature flags or config
- Cross-component state (sidebar visibility, active role)

### Service Pattern (injectEndpoints)

RTK services disimpan di `services/<module>/<module>.service.ts` dan menggunakan `apiSlice.injectEndpoints`:

```typescript
// services/student-management/student.service.ts
import { apiSlice } from '@/services/api';
import { API_ENDPOINTS } from '@/services/api-endpoints';

export const managementstudentApi = apiSlice.injectEndpoints({
  endpoints: (builder) => ({
    getstudentList: builder.query<Student[], ListParams>({
      query: (params) => ({ url: API_ENDPOINTS.management_student.LIST, params }),
      providesTags: (result) =>
        result
          ? [
              ...result.map(({ id }) => ({ type: 'student-management', id })),
              { type: 'student-management', id: 'LIST' },
            ]
          : [{ type: 'student-management', id: 'LIST' }],
    }),
    createstudent: builder.mutation<Student, CreatestudentDto>({
      query: (body) => ({ url: API_ENDPOINTS.management_student.CREATE, method: 'POST', body }),
      invalidatesTags: [{ type: 'student-management', id: 'LIST' }],
    }),
  }),
});
```

---

## 5. Tag Types and Cache Invalidation

Tag types are defined in `services/api.ts`:

```typescript
export const apiSlice = createApi({
  reducerPath: 'api',
  baseQuery: baseQueryWithReauth,
  tagTypes: [
    'auth',
    'berita',
    'biaya-operasional',
    'dashboard',
    'data-kelulusan-alumni',
    'dewan-kemakmuran-masjid',
    'jadwal-kunjungan',
    'kegiatan',
    'klinik-health-student',
    'communication-informasi',
    'kontak',
    'laporan-whistleblow',
    'academic',
    'management-donasi',
    'management-ekstrakurikuler',
    'management-hak-akses',
    'management-help-desk',
    'management-keamanan',
    'finance',
    'management-perjalanan-umroh',
    'management-school-institution',
    'student-management',
    'dormitory-management',
    'room-management',
    'hr-management',
    'management-surat-masuk-dan-Keluar',
    'management-tabungan-student',
    'management-tip-penteachers',
    'management-usaha-institution',
    'marketplace',
    'nilai-ujian',
    'new-student-admission',
    'profile',
    'tentang',
    'common',
  ],
  endpoints: () => ({}),
});
```

**Invalidation patterns:**

```typescript
// Query: provide tags for cached data
providesTags: (result) => [
  { type: 'student-management', id: 'LIST' },
  ...result.map(s => ({ type: 'student-management', id: s.id })),
]

// Mutation: invalidate tags after successful operation
invalidatesTags: [{ type: 'student-management', id: 'LIST' }]
```

---

## 6. Typed Hooks

Location: `redux/hooks.ts`

```typescript
import { TypedUseSelectorHook, useDispatch, useSelector } from 'react-redux';
import type { RootState, AppDispatch } from '@/redux/store';

export const useAppDispatch = () => useDispatch<AppDispatch>();
export const useAppSelector: TypedUseSelectorHook<RootState> = useSelector;
```

**Usage:**

```typescript
// In components
const dispatch = useAppDispatch();
const { user, isAuthenticated } = useAppSelector((state) => state.auth);
const isSidebarOpen = useAppSelector((state) => state.dashboard.isSidebarOpen);
```

---

## 7. LocalStorage Persistence (Auth Only)

Only the `auth` slice persists to localStorage. This includes:
- `access_token`
- `refresh_token`
- `user` (serialized JSON)

Pattern initialization dengan fallback ke localStorage:

```typescript
const loadInitial = (): AuthState => {
  try {
    const userJson = localStorage.getItem('user');
    const accessToken = localStorage.getItem('access_token');
    const refreshToken = localStorage.getItem('refresh_token');
    return {
      user: userJson ? JSON.parse(userJson) : null,
      accessToken: accessToken || null,
      refreshToken: refreshToken || null,
      isAuthenticated: Boolean(userJson || accessToken),
      isLoading: false,
    };
  } catch {
    return { user: null, accessToken: null, refreshToken: null, isAuthenticated: false, isLoading: false };
  }
};
```

Token refresh ditangani di level baseQuery dengan reauth pattern:

```typescript
const baseQueryWithReauth = async (args, api, extraOptions) => {
  let result = await realBaseQuery(args, api, extraOptions);
  if (result?.error?.status === 401) {
    // attempt refresh, retry once
  }
  return result;
};
```

---

## Related References

- Skill: `redux-toolkit` — detailed RTK patterns
- `services/README.md` — service creation guide with injectEndpoints
- `services/api-endpoints.ts` — centralized endpoint constants