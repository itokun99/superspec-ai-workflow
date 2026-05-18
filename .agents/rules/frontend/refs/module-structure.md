# Module Structure Conventions — academyhub-frontend

## Overview

The frontend uses Next.js App Router with a flat module structure. Each module corresponds to a sidebar menu item and maps to a URL path under `/app/`.

---

## Standard Module Structure

A module is a directory under `app/` containing:

```
app/
└── student-management/          # Module directory (kebab-case)
    ├── page.tsx                # Module index (SubmenuDashboard)
    ├── data-student/            # Sub-feature
    │   ├── page.tsx            # List page
    │   ├── [id]/               # Detail/Edit route
    │   │   ├── page.tsx        # Detail page
    │   │   ├── tambah/         # Create related entity
    │   │   └── academic/       # Nested sub-feature
    │   │       ├── page.tsx
    │   │       ├── [academicId]/page.tsx
    │   │       └── tambah/page.tsx
    │   └── tambah/             # Create page
    ├── class-management/
    ├── dormitory-management/
    └── ...
```

### Module Index (`page.tsx`)

The module root `page.tsx` renders `SubmenuDashboard` inside `AppLayout`:

```tsx
import { AppLayout } from '@/components/layout/app-layout';
import SubmenuDashboard from '@/components/SubmenuDashboard';

export default function StudentManagementPage() {
  return (
    <AppLayout>
      <SubmenuDashboard />
    </AppLayout>
  );
}
```

---

## CRUD Page Patterns

### 1. List Page (`/sub-feature/page.tsx`)

Displays a data table with search, filter, and action buttons.

```tsx
import { Suspense } from 'react';
import DatastudentClient from './client';
import { Loading } from '@/components/ui';

function DatastudentLoading() {
  return <div className="p-4"><Loading/></div>;
}

export default function Page() {
  return (
    <Suspense fallback={<DatastudentLoading />}>
      <DatastudentClient />
    </Suspense>
  );
}
```

Client component (`client.tsx` in same directory) contains the actual list UI using `ManagementTable`.

### 2. Detail/Edit Page (`/sub-feature/[id]/page.tsx`)

Shows entity details in edit mode. Uses `AppLayout` with `pageLoading` prop for loading state.

```tsx
"use client";
import { AppLayout } from "@/components/layout/app-layout";
import studentFormClient from '@/components/student/studentFormClient';
import { useParams } from 'next/navigation';

export default function studentDetailPage() {
  const params = useParams();
  const id = (params?.id as string) || '';

  return (
    <AppLayout pageLoading={isLoading}>
      <div className="space-y-6">
        <studentFormClient initialstudent={data} mode="edit" id={id} />
      </div>
    </AppLayout>
  );
}
```

### 3. Create Page (`/sub-feature/tambah/page.tsx`)

Form for creating new entities.

```tsx
export default function TambahPage() {
  return (
    <AppLayout>
      <EntityFormClient mode="create" />
    </AppLayout>
  );
}
```

### 4. Sub-Feature List (`/sub-feature/[id]/sub-sub-feature/page.tsx`)

Nested list within a detail context (e.g., `/data-student/[id]/academic/`).

```tsx
export default function AcademicPage() {
  return (
    <AppLayout>
      <AcademicListClient />
    </AppLayout>
  );
}
```

### 5. Sub-Feature Detail (`/sub-feature/[id]/sub-sub-feature/[subId]/page.tsx`)

Deep nested detail page for related entities.

---

## Naming Conventions

### Directory Names

- Use **kebab-case** for all module and sub-feature directories
- Do not use uppercase letters or spaces

```
✅ student-management
✅ data-student
✅ jadwal-pelajaran
❌ Managementstudent
❌ datastudent
❌ jadwal Pelajaran
```

### Page Files

- Always use `page.tsx` for route segments
- Use `[id]` for dynamic route parameters (detail/edit pages)
- Use `tambah` for create pages

### URL Structure

```
/student-management                    → Module index (SubmenuDashboard)
/student-management/data-student         → List
/student-management/data-student/tambah   → Create
/student-management/data-student/[id]     → Detail/Edit
```

---

## Sub-Feature Organization

A module contains multiple sub-features that share the module context. Sub-features are independent functional areas within the module.

### Example: student-management

```
student-management/
├── page.tsx                    # Module index
├── data-student/                 # Sub-feature: student data
├── data-makan-student/          # Sub-feature: meal tracking
├── student-violation-data/    # Sub-feature: violations
├── class-management/            # Sub-feature: class management
├── dormitory-management/           # Sub-feature: dormitory
├── room-management/            # Sub-feature: room management
└── violation-management/      # Sub-feature: violation management
```

### Example: academic

```
academic/
├── page.tsx                    # Module index
├── jadwal-pelajaran/           # Sub-feature: class schedule
├── mata-pelajaran/             # Sub-feature: subjects
├── rekapitulasi-nilai/         # Sub-feature: grade recap
├── attendance-recap/       # Sub-feature: attendance recap
├── data-setoran-hafalan/       # Sub-feature: memorization
└── raport-digital-student/      # Sub-feature: digital report
```

---

## AppLayout with Sidebar

`AppLayout` wraps all authenticated pages and provides:

- **Sidebar navigation** — Loaded from `data/sidebar.json`
- **Header** — Breadcrumb + page title
- **Role-based visibility** — Submenus filtered by user role

### Basic Usage

```tsx
import { AppLayout } from '@/components/layout/app-layout';

export default function MyPage() {
  return (
    <AppLayout>
      {/* Page content */}
    </AppLayout>
  );
}
```

### With Loading State

```tsx
<AppLayout pageLoading={isLoading}>
  <Content />
</AppLayout>
```

### Without AppLayout

Auth pages under `(auth)/` do not use `AppLayout` since they have no sidebar.

---

## Shared Components

### ManagementTable

Reusable data table component for list pages.

```
components/Table/
├── index.tsx       # Main table component
├── pagination.tsx  # Pagination controls
└── filter.tsx      # Filter controls
```

### Related Components

| Component | Purpose |
|-----------|---------|
| `ManagementHeader` | Breadcrumb + toolbar |
| `ManagementList` | Table wrapper |
| `ManagementModal` | Reusable dialog |
| `ManagementTabs` | Tab navigation |

---

## Client Component Pattern

List pages use a client/server split:

```
data-student/
├── page.tsx       # Server component (Suspense wrapper)
└── client.tsx     # Client component (actual UI)
```

The `client.tsx` contains all interactive elements (forms, tables, buttons) while `page.tsx` handles streaming and loading states.

---

## File Organization Summary

```
app/
└── [module]/                    # Module root
    ├── page.tsx                 # SubmenuDashboard wrapper
    └── [sub-feature]/           # Sub-feature
        ├── page.tsx             # List
        ├── [id]/                # Dynamic route
        │   ├── page.tsx         # Detail/Edit
        │   └── [sub-feature]/   # Nested
        │       ├── page.tsx
        │       ├── [nestedId]/
        │       └── tambah/
        └── tambah/              # Create
```

---

## Rules

1. Every module directory must have a `page.tsx` at its root
2. Sub-features use kebab-case naming
3. Use `[id]` for dynamic routes, `tambah` for create
4. Wrap authenticated pages in `AppLayout`
5. List pages use Suspense + client component pattern
6. Do not put business logic in `page.tsx` — delegate to client components