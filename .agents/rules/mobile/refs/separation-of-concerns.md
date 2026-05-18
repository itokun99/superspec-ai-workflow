## 🔥 DIRECTIVE 1: STRICT SEPARATION OF CONCERNS (FAT SCREEN PREVENTION)

**FILE SIZE LIMITS ARE ABSOLUTE AND NON-NEGOTIABLE**:
- **Screens**: MUST be <300 lines of code
- **Feature Hooks**: MUST be <300 lines of code
- **Components**: MUST be <300 lines of code
- **Containers**: MUST be <300 lines of code
- **ANY FILE**: MUST be <300 lines of code
- **Violations**: Files exceeding limits MUST be refactored immediately - NO EXCEPTIONS

### ABSOLUTE 300-LINE CODE SPLITTING RULE (CRITICAL)

**This is an absolute hard limit with ZERO exceptions. No single file in the mobile codebase is allowed to exceed 300 lines of code.**

#### LOGIC SEPARATION REQUIREMENTS:
- **DO NOT** mix complex state/logic and UI in the same file
- **IF** a Screen or Component has complex hooks, **MUST** extract the logic into a completely separate physical file
- **CONVENTION**: UI goes in `MyComponent.tsx`, and its logic goes in `useMyComponent.ts`
- **NEVER** just separate logic within the same file - it must be physically separate files

```typescript
// ✅ CORRECT - Separate files for UI and logic
// MyComponent.tsx (UI only - < 300 lines)
import { useMyComponent } from './useMyComponent';

export const MyComponent = () => {
  const { data, handlers } = useMyComponent();
  return (
    <View>
      {/* Pure UI rendering */}
    </View>
  );
};

// useMyComponent.ts (Logic only - < 300 lines)
export const useMyComponent = () => {
  // All business logic, state management, API calls
  return { data, handlers };
};
```

```typescript
// ❌ WRONG - Fat screen with mixed logic and UI (> 300 lines)
export const MyComponent = () => {
  // Complex state hooks
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  
  // Complex useEffect logic
  useEffect(() => {
    // API calls, data transformation, etc.
  }, []);
  
  // Event handlers with business logic
  const handlePress = () => {
    // Complex logic here
  };
  
  // UI rendering mixed with logic
  return (
    <View>
      {/* Mixed concerns */}
    </View>
  );
};
```

### MOBILE-SPECIFIC API ENDPOINTS STRUCTURE

**Mobile applications MUST use mobile-specific API endpoints** located at `/api/mobile/v1/` instead of the standard `/api/v1/` endpoints.

- **Mobile Endpoint Base URL**: `/api/mobile/v1/`
- **Mobile Handler Location**: `@academyhub-backend/internal/handler/mobile/`
- **Mobile Route Registration**: In `@academyhub-backend/cmd/server/main.go` under `mobileApiGroup`

**Current Mobile-Specific Handlers**:
- **Auth Handler**: `auth_handler.go` → `/api/mobile/v1/auth/*`
- **Profile Handler**: `profile_handler.go` → `/api/mobile/v1/profile/*`
- **Canteen Handler**: `canteen_handler.go` → `/api/mobile/v1/canteen/*`

**MUST**: Mobile services call `/api/mobile/v1/` endpoints  
**MUST NOT**: Mobile services call `/api/v1/` endpoints for auth, profile, or canteen functionality  
**NEVER**: Mix mobile and web endpoints in the same service

### ENFORCEMENT RULES (MUST/MUST NOT/NEVER)

MUST: Screens are DUMB - only contain UI layout, JSX, and visual components  
MUST: Feature Hooks are SMART - handle ALL business logic, state management, data transformation, and API orchestrations  
MUST: Screens call Feature Hooks -> Feature Hooks call TanStack Query -> Queries call Services  
MUST NOT: Screens call Services directly  
MUST NOT: Screens have complex `useEffect` logic  
MUST NOT: Screens have more than two `useState` hooks  
NEVER: Allow Fat Screens with >300 lines of code  

### SCREEN vs HOOK RESPONSIBILITY MATRIX

| **SCREEN COMPONENTS** (`@features/{module}/screens/`) | **FEATURE HOOKS** (`@features/{module}/hooks/`) |
|------------------------------------------------------|------------------------------------------------|
| **DUMB**: Only contain UI layout, JSX, and visual components | **SMART**: Handle ALL business logic, state management, data transformation, and API orchestrations |
| **MUST NOT** call Services directly | **MUST** call TanStack Query hooks (`@core/states/queries`) |
| **MUST NOT** have complex `useEffect` logic | **MUST** handle data fetching, filtering, pagination, and caching |
| **MUST NOT** have more than two `useState` hooks | **MUST** manage complex state machines and form validation |
| **MUST** only call Feature Hooks | **MUST** provide clean, typed interfaces for Screens |

### ✅ CORRECT PATTERN EXAMPLE

```typescript
// ✅ CORRECT - Screen component (DUMB)
import { StudentListScreen } from '@features/student/screens';
import { useStudentList } from '@features/student/hooks/use-student-list';

export const StudentListScreen = () => {
  const { 
    students, 
    isLoading, 
    error, 
    onSearch, 
    onFilter, 
    onLoadMore 
  } = useStudentList();
  
  if (isLoading) return <LoadingIndicator />;
  if (error) return <ErrorMessage error={error} />;
  
  return (
    <StudentList 
      students={students}
      onSearch={onSearch}
      onFilter={onFilter}
      onLoadMore={onLoadMore}
    />
  );
};
```

```typescript
// ✅ CORRECT - Feature Hook (SMART)
import { useStudentListQuery, useChildrenListQuery } from '@core/states/queries';
import { useMemo, useState, useCallback } from 'react';

export const useStudentList = () => {
  const [keyword, setKeyword] = useState('');
  const [filter, setFilter] = useState<StudentFilterValue>(defaultStudentFilter);
  const [page, setPage] = useState(1);
  
  // Data fetching with proper query parameters
  const { data: studentListResponse, isFetching: isFetchingStudents } = useStudentListQuery({
    keyword,
    filter,
    page,
    limit: 20
  });
  
  // Business logic for data transformation
  const students = useMemo(() => {
    return studentListResponse?.data || [];
  }, [studentListResponse?.data]);
  
  // Event handlers with proper cleanup
  const onSearch = useCallback((searchTerm: string) => {
    setKeyword(searchTerm);
    setPage(1);
  }, []);
  
  const onFilter = useCallback((newFilter: StudentFilterValue) => {
    setFilter(newFilter);
    setPage(1);
  }, []);
  
  const onLoadMore = useCallback(() => {
    if (hasNextPage) {
      setPage(prev => prev + 1);
    }
  }, [hasNextPage]);
  
  return {
    students,
    isLoading: isFetchingStudents && page === 1,
    error: studentListResponse?.error,
    onSearch,
    onFilter,
    onLoadMore
  };
};
```

### ❌ INCORRECT PATTERN EXAMPLE

```typescript
// ❌ WRONG - Fat Screen with business logic
export const StudentListScreen = () => {
  const [keyword, setKeyword] = useState(''); // ❌ Too many useState hooks
  const [filter, setFilter] = useState<StudentFilterValue>(defaultStudentFilter);
  const [page, setPage] = useState(1);
  
  // ❌ Direct service calls in screen
  const { data: studentListResponse, isFetching: isFetchingStudents } = useStudentListQuery({
    keyword,
    filter,
    page,
    limit: 20
  });
  
  // ❌ Complex useEffect logic in screen
  const handleRefresh = useCallback(async () => {
    setRefreshing(true);
    setPage(1);
    await refetchStudents(); // ❌ Direct query manipulation
    setRefreshing(false);
  }, [refetchStudents]);
  
  // ❌ Business logic for data transformation in screen
  const studentData = useMemo(() => {
    return (studentListResponse?.data || []) as readonly any[];
  }, [studentListResponse?.data]);
  
  // ❌ Complex event handlers with business logic
  const handleEndReached = useCallback(() => {
    if (isLoading || !hasNextPage) return;
    setPage(prev => prev + 1); // ❌ Pagination logic in screen
  }, [isLoading, hasNextPage]);
  
  return (
    // ... JSX with inline logic
  );
};
```

### EFFECT CLEANUP DISCIPLINE (MANDATORY)

**ALL `useEffect` hooks MUST implement proper cleanup with `AbortController`**:

```typescript
// ✅ CORRECT - Proper cleanup
useEffect(() => {
  const abortController = new AbortController();
  fetchData();
  return () => abortController.abort();
}, [dependencies]);
```

### BUSINESS LOGIC EXTRACTION RULES

- **Extract to Feature Hooks**: Data fetching, filtering, sorting, pagination, form validation, API orchestration
- **Extract to Utility Functions**: Date formatting, string manipulation, mathematical calculations, data transformation
- **Extract to Custom Hooks**: Reusable logic patterns, complex state management, side effects with cleanup
- **Keep in Screens**: Only UI rendering, simple event propagation, basic conditional rendering

**VIOLATION EXAMPLES**:
- ❌ Screens with >2 `useState` hooks
- ❌ Screens with complex `useEffect` dependencies
- ❌ Screens calling services directly
- ❌ Screens with business logic in render methods
- ❌ Screens with >300 lines of code

**RULE OF THUMB**: If you find yourself writing complex logic in a Screen, STOP and move it to a Feature Hook immediately.