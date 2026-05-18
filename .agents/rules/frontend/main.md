# 🌐 FRONTEND DIRECTIVES (@academyhub-frontend/)

**Last Updated**: 2026-05-01
**Version**: 1.0
**Scope**: READ-ONLY REFERENCE for mobile/backend development

---

## 🎯 SUMMARY

**READ-ONLY REFERENCE**: The `academyhub-frontend/` directory is provided as a reference for understanding UI workflows, API payload structures, and RBAC patterns shared with mobile. **AI agents are strictly forbidden from editing, creating, or deleting any files in this directory.**

This file serves as the main index for frontend architectural guidance. Each section is maintained in separate reference files for better maintainability and modularity.

---

## 🏛️ SUPREME LAW OVERRIDE (MANDATORY)

**The AcademyHub Architectural Rules ALWAYS OVERRIDE any generic advice or code patterns suggested by AI skills.** If a skill suggests patterns that conflict with established frontend conventions (App Router, Redux Toolkit, shadcn/ui), the agent MUST follow AcademyHub rules exclusively.

---

## SECTION 1: CORE DIRECTIVES

1. **READ-ONLY ENFORCEMENT**: Never modify `academyhub-frontend/` files directly. Use frontend as reference only.
2. **MOBILE-BACKEND SYNC**: When mobile shares features with web admin, reference frontend for UI workflows and RBAC patterns.
3. **API CONTRACT ALIGNMENT**: Mobile API services must align with frontend RTK Query endpoints. See `refs/api-integration.md`.
4. **RBAC CONSISTENCY**: Permission keys and access levels must be consistent between frontend middleware and mobile hooks.
5. **DTO/PAYLOAD SHARING**: When backend DTOs change, ensure frontend interfaces and mobile types reflect the same contract.

---

## SECTION 2: APP ROUTER CONVENTIONS

Reference: [refs/module-structure.md](refs/module-structure.md)

### Route Organization
- **Route Groups**: Use `(auth)/` for unauthenticated routes, `(dashboard)/` for authenticated routes
- **Naming**: All route segments use **kebab-case** (e.g., `student-management`, `finance-expenditure`)
- **Dynamic Routes**: Use bracket notation `[id]` for resource identifiers
- **Page Files**: Each route segment contains a `page.tsx` as the entry point

### Directory Structure Pattern
```
app/
├── (auth)/                 # Auth route group (no sidebar)
│   ├── login/
│   └── logout/
├── (dashboard)/           # Main app routes (with sidebar)
│   ├── student-management/
│   │   ├── [id]/
│   │   │   └── page.tsx   # Student detail
│   │   └── page.tsx       # Student list
│   └── academic/
└── layout.tsx              # Root or group layout
```

### Routing Best Practices
- Route groups `(auth)` and `(dashboard)` control middleware and layout templates
- Parallel routes use `@` syntax for split views (e.g., `@slot`)
- Intercepting routes for modals preserve navigation stack continuity

---

## SECTION 3: COMPONENT ARCHITECTURE

Reference: [refs/component-architecture.md](refs/component-architecture.md)

### shadcn/ui Component Usage
- **Standard Components**: Use 14 shadcn/ui standard components (Button, Input, Card, Dialog, etc.)
- **Custom Components**: Use 9 AcademyHub-specific components (StandardCard, StandardListItem, etc.)
- **Composition**: Compose shadcn/ui primitives with Radix UI for advanced patterns
- **Styling**: Use Tailwind CSS utility classes, never inline styles

### Component Hierarchy
```
Root Layout
└── providers/             # Context providers (Redux, Auth, i18n)
    └── (dashboard)/layout.tsx
        └── AppShell       # Sidebar + Header + Main content
            └── Feature Components
                └── shadcn/ui primitives
```

### State vs Presentation Components
- **Container Components**: Hold business logic, state management, data fetching
- **Presentational Components**: Pure UI, receive props, no direct store access
- **Feature-Specific Components**: Co-located within feature directory

---

## SECTION 4: STATE MANAGEMENT

Reference: [refs/state-management.md](refs/state-management.md)

### Redux Toolkit + RTK Query Architecture
- **Global State**: Redux Toolkit for UI state, auth state, user preferences
- **Server State**: RTK Query for all API data (caching, invalidation, prefetching)
- **Slice Organization**: 33 slices organized by feature domain
- **Tag Types**: 43 tag types for cache invalidation control

### Store Structure
```typescript
// store/index.ts
export const store = configureStore({
  reducer: {
    // Global UI state
    ui: uiReducer,
    auth: authReducer,
    // Feature slices
    [studentApi.reducerPath]: studentApi.reducer,
    [financeApi.reducerPath]: financeApi.reducer,
  },
  middleware: (getDefault) => getDefault()
    .concat(studentApi.middleware)
    .concat(financeApi.middleware),
});
```

### RTK Query Patterns
- **Endpoints**: Define API endpoints with base URL, endpoints, and tag types
- **Cache Invalidation**: Use tag-based invalidation for real-time sync
- **Prefetching**: Prefetch on hover/cursor for snappy UX
- **Optimistic Updates**: Use `util.updateQueryData` for mutations

---

## SECTION 5: API INTEGRATION

Reference: [refs/api-integration.md](refs/api-integration.md)

### RTK Query API Structure
```typescript
// lib/api/studentApi.ts
export const studentApi = createApi({
  baseQuery: fetchBaseQuery({ baseUrl: process.env.NEXT_PUBLIC_API_URL }),
  endpoints: (builder) => ({
    getStudents: builder.query<Student[], PaginationParams>({
      query: ({ page, limit }) => `/api/v1/student?page=${page}&limit=${limit}`,
      providesTags: (result) => result?.map(({ id }) => ({ type: 'Student', id })) ?? [],
    }),
    createStudent: builder.mutation<Student, CreateStudentRequest>({
      query: (body) => ({ url: '/api/v1/student', method: 'POST', body }),
      invalidatesTags: [{ type: 'Student', id: 'LIST' }],
    }),
  }),
});
```

### Authentication Flow
- JWT tokens stored in httpOnly cookies (web) or secure storage (mobile)
- Middleware validates tokens on each request
- Refresh token flow maintains session continuity
- Mock bypass available for development mode

---

## SECTION 6: FORM & VALIDATION

Reference: [refs/form-validation.md](refs/form-validation.md)

### React Hook Form + Zod Integration
- **Schema Validation**: Zod schemas define all form validation rules
- **Indonesian Errors**: Error messages use Indonesian localization
- **Type Inference**: Zod inference provides TypeScript types from schemas
- **Field Arrays**: Use `useFieldArray` for dynamic form sections

### Validation Pattern
```typescript
// lib/validations/student.schema.ts
export const createStudentSchema = z.object({
  nama: z.string().min(2, 'Nama minimal 2 karakter'),
  email: z.string().email('Email tidak valid'),
  tanggal_lahir: z.date({ required_error: 'Tanggal lahir wajib diisi' }),
  alamat: z.string().optional(),
});

export type CreateStudentInput = z.infer<typeof createStudentSchema>;
```

### Form Component Structure
```typescript
// components/forms/CreateStudentForm.tsx
export const CreateStudentForm = () => {
  const { register, handleSubmit, formState: { errors } } = useForm<CreateStudentInput>({
    resolver: zodResolver(createStudentSchema),
  });

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <Input {...register('nama')} />
      <span className="text-destructive">{errors.nama?.message}</span>
    </form>
  );
};
```

---

## SECTION 7: AUTHENTICATION & RBAC

Reference: [refs/rbac-middleware.md](refs/rbac-middleware.md)

### JWT Middleware Authentication
- Middleware intercepts all `(dashboard)/` routes
- Token validation extracts user claims (userId, role, academyhubId)
- Redirect to `/login` when token is invalid or expired
- Role-based route protection via middleware config

### RBAC Permission Structure
- **Permission Format**: `module.feature_name` (e.g., `student.data_student`)
- **Access Levels**: F (Full), V (View), R (Restricted), - (None)
- **6 User Roles**: Admin, Teacher, Guardian, Student, Partner, Doctor
- **Permission Check**: Frontend middleware + API validation for defense-in-depth

### Frontend RBAC Pattern
```typescript
// middleware.ts
export function withAuth(handler: NextHandler) {
  return async (req: NextRequest) => {
    const token = req.cookies.get('token')?.value;
    if (!token) return NextResponse.redirect('/login');

    const claims = verifyJWT(token);
    if (!claims) return NextResponse.redirect('/login');

    req.headers.set('x-user-id', claims.userId);
    req.headers.set('x-user-role', claims.role);
    return handler(req);
  };
}
```

---

## SECTION 8: MODULE STRUCTURE

Reference: [refs/module-structure.md](refs/module-structure.md)

### Feature Module Organization
```
app/(dashboard)/student-management/
├── _components/           # Feature-specific components
│   ├── StudentTable.tsx
│   └── StudentFilters.tsx
├── page.tsx              # Main list page
└── [id]/
    ├── page.tsx          # Detail page
    └── edit/
        └── page.tsx     # Edit page
```

### CRUD Page Pattern
Each resource follows a consistent page structure:
1. **List Page**: `page.tsx` with table, filters, pagination
2. **Detail Page**: `[id]/page.tsx` with full resource view
3. **Create Page**: `[id]/create/page.tsx` or `new/page.tsx`
4. **Edit Page**: `[id]/edit/page.tsx` with pre-filled form

### Shared Components
- **Global**: Placed in `components/` root (StandardCard, StandardTable)
- **Feature**: Placed in feature `_components/` directory
- **UI**: shadcn/ui primitives in `components/ui/`

---

## SECTION 9: PERFORMANCE GUIDELINES

Reference: [refs/performance.md](refs/performance.md)

### Server/Client Component Boundaries
- **Server Components**: Default for pages and layouts (no interactivity)
- **Client Components**: Add `'use client'` only when needed (hooks, event handlers)
- **Data Fetching**: Use Server Components for initial data, RTK Query for client updates
- **Bundle Optimization**: Dynamic imports for heavy components (charts, editors)

### Performance Patterns
```typescript
// Server Component - initial data fetch
async function StudentListPage() {
  const students = await getStudents(); // Server-side fetch
  return <StudentList data={students} />;
}

// Client Component - interactive features
'use client';
export function StudentFilters() {
  const [filter, setFilter] = useState('');
  return <Input value={filter} onChangeText={setFilter} />;
}
```

### Optimization Strategies
- **Route-Based Code Splitting**: Next.js automatic code splitting per route
- **Image Optimization**: Use `next/image` for automatic optimization
- **Font Optimization**: Use `next/font` for self-hosted fonts
- **Prefetching**: `<Link prefetch>` for instant navigation

---

## SECTION 10: AI SKILL INTEGRATION

### Frontend Skills Integration

**REDUX & NEXT.JS SKILLS**
- `redux-toolkit` & `vercel-react-best-practices`: Yield to established Redux patterns (slices, hooks, middleware)
- `refactor`: Preserve component hierarchy and state management patterns

**ACADEMYHUB-SPECIFIC SKILLS**
- `academyhub-crud`: Generate frontend CRUD pages aligned with backend DTOs
- `academyhub-component`: Ensure shadcn/ui compliance and design token usage

**SKILL CONFLICT RESOLUTION**
- **Rules > Skills**: AcademyHub frontend rules always override skill suggestions
- **Established Patterns > Generic Advice**: Next.js App Router conventions supersede general React patterns

---

## 📋 DIRECTIVES INDEX

| Section | Reference File | Purpose |
|---------|---------------|---------|
| 1. Core Directives | (this file) | Supreme law, read-only enforcement |
| 2. App Router | [refs/module-structure.md](refs/module-structure.md) | Route groups, kebab-case, dynamic routes |
| 3. Components | [refs/component-architecture.md](refs/component-architecture.md) | shadcn/ui patterns, hierarchy |
| 4. State | [refs/state-management.md](refs/state-management.md) | Redux Toolkit + RTK Query |
| 5. API | [refs/api-integration.md](refs/api-integration.md) | RTK Query endpoints, auth flow |
| 6. Forms | [refs/form-validation.md](refs/form-validation.md) | React Hook Form + Zod + Indonesian errors |
| 7. Auth/RBAC | [refs/rbac-middleware.md](refs/rbac-middleware.md) | JWT middleware, permission structure |
| 8. Modules | [refs/module-structure.md](refs/module-structure.md) | CRUD page patterns, shared components |
| 9. Performance | [refs/performance.md](refs/performance.md) | Server/client boundaries, optimizations |

---

## 🔗 EXTERNAL REFERENCES

- **Frontend README**: `academyhub-frontend/README.md`
- **RBAC Reference**: `notes/docs/rbac-reference.md`
- **API Contract**: `academyhub-bruno/` collection for endpoint documentation
- **Backend Directives**: `.agents/rules/backend/main.md`

---

**END OF FRONTEND DIRECTIVES**