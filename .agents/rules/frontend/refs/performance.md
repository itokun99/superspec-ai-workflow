# Performance Guidelines

Documentation for performance guidelines for academyhub-frontend with Next.js App Router and RTK Query.

---

## 1. Server vs Client Component Boundaries

**Decision Tree:**

```
Does the component need:
├── Interactivity (onClick, onChange)?
├── React hooks (useState, useEffect)?
├── Browser APIs (window, localStorage)?
├── Form handling (react-hook-form)?
└── NO → Server Component (default, no directive)
```

Answer **YES** to any → Add `'use client'`.

**Default Rule:** Always use Server Components. Add directive only when truly necessary.

---

## 2. When to Add 'use client'

| Use Case | Reason |
|----------|--------|
| Event handlers | onClick, onChange, onSubmit |
| React hooks | useState, useEffect, useCallback |
| Browser APIs | window, document, localStorage |
| Forms | react-hook-form + zodResolver |
| Real-time | socket.io-client |

**Pattern:**

```typescript
// Server Component (default)
async function StudentListPage() {
  const students = await fetchStudents();
  return <StudentTable data={students} />;
}

// Client Component - interactive
'use client';
export function StudentFilters() {
  const [search, setSearch] = useState('');
  return <Input value={search} onChangeText={setSearch} />;
}
```

---

## 3. Data Fetching: Server vs Client

### Server-Side Fetch (API Routes)

Untuk external APIs atau data sensitif (contoh: `app/api/regional/provinces/route.ts`):

```typescript
export async function GET() {
  const res = await fetch('https://www.emsifa.com/api-wilayah-indonesia/api/provinces.json');
  const data = await res.json();
  return NextResponse.json(data);
}
```

**Use when:**
- External third-party APIs (regional data)
- API keys must not be exposed to client
- Data can be cached and reused across users
- Initial page data for SEO

### RTK Query Client-Side

Untuk internal API calls:

```typescript
export const SantiApi = apiSlice.injectEndpoints({
  endpoints: (builder) => ({
    getstudent: builder.query({
      query: (params) => ({ url: '/student', params }),
      providesTags: (result) =>
        result?.data?.map(({ id }) => ({ type: 'student-management', id })) ?? [],
    }),
    createstudent: builder.mutation({
      query: (body) => ({ url: '/student', method: 'POST', body }),
      invalidatesTags: [{ type: 'student-management', id: 'LIST' }],
    }),
  }),
});
```

---

## 4. Middleware Execution Order

```
Request
  ↓
1. Static files (_next, images, favicon) → NextResponse.next()
2. Public routes → allow
3. API routes (/api/*) → skip (backend handles auth)
4. Auth token validation → redirect if missing
5. Role-based access check → redirect if unauthorized
```

**Mock Bypass:** `NEXT_PUBLIC_USE_MOCK === 'true'` skips all auth checks.

---

## 5. RTK Query Caching with Tags

43 tag types for cache invalidation. Example:

```typescript
// services/api.ts
tagTypes: ["auth", "student-management", "finance", ...]
```

**Cache Invalidation Patterns:**

| Pattern | Code |
|---------|------|
| Query providesTags | `providesTags: ['student-management']` |
| List query (dynamic) | `providesTags: (result) => result?.data?.map(...)` |
| Mutation invalidatesTags | `invalidatesTags: [{ type: 'student-management', id: 'LIST' }]` |
| Selective item | `invalidatesTags: (result, error, { id }) => [{ type: 'student-management', id: String(id) }]` |

---

## 6. Optimization Strategies

| Strategy | Implementation |
|----------|----------------|
| Code splitting | Next.js automatic per route |
| Dynamic imports | `dynamic(() => import('./Heavy'), { ssr: false })` |
| Image optimization | `<Image src={...} width={200} height={200} />` |
| Font optimization | `next/font` with display: 'swap' |
| Link prefetch | `<Link href={...} prefetch>` |
| Bundle target | < 150KB initial JS gzipped |

---

**END OF PERFORMANCE GUIDELINES**
