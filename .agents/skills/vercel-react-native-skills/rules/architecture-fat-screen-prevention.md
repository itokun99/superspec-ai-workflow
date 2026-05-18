---
title: Fat Screen Prevention and Separation of Concerns
impact: CRITICAL
impactDescription: Prevents bloated screens and enforces clean architecture
tags: architecture, separation-of-concerns, fat-screen, clean-architecture
---

# Fat Screen Prevention and Separation of Concerns

**Impact: CRITICAL**

Enforce strict separation of concerns between Screen components and Feature Hooks.
This prevents "Fat Screens" that contain business logic, making the codebase hard to maintain.

## File Size Limits (MANDATORY)

- **Screen components**: MUST be <300 lines of code
- **Feature Hooks**: MUST be <400 lines of code
- **Violations**: Files exceeding limits MUST be refactored immediately

## Screen vs Hook Responsibility Matrix

| **Screen Components** (`@features/{module}/screens/`) | **Feature Hooks** (`@features/{module}/hooks/`) |
|-------------------------------------------------------|------------------------------------------------|
| **DUMB**: Only contain UI layout, JSX, and visual components | **SMART**: Handle ALL business logic, state management, data transformation, and API orchestrations |
| **MUST NOT** call Services directly | **MUST** call TanStack Query hooks (`@core/states/queries`) |
| **MUST NOT** have complex `useEffect` logic | **MUST** handle data fetching, filtering, pagination, and caching |
| **MUST NOT** have more than two `useState` hooks | **MUST** manage complex state machines and form validation |
| **MUST** only call Feature Hooks | **MUST** provide clean, typed interfaces for Screens |

## Correct Pattern: Screen (DUMB)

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

## Correct Pattern: Feature Hook (SMART)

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

## Incorrect Pattern: Fat Screen (NEVER DO THIS)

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
    // ... JSX with inline logic - THIS FILE IS NOW >300 LINES
  );
};
```

## Business Logic Extraction Rules

- **Extract to Feature Hooks**: Data fetching, filtering, sorting, pagination, form validation, API orchestration
- **Extract to Utility Functions**: Date formatting, string manipulation, mathematical calculations, data transformation
- **Extract to Custom Hooks**: Reusable logic patterns, complex state management, side effects with cleanup
- **Keep in Screens**: Only UI rendering, simple event propagation, basic conditional rendering

## Rule of Thumb

If you find yourself writing complex logic in a Screen, STOP and move it to a Feature Hook immediately.

## Violation Examples

- ❌ Screens with >2 `useState` hooks
- ❌ Screens with complex `useEffect` dependencies
- ❌ Screens calling services directly
- ❌ Screens with business logic in render methods
- ❌ Screens with >300 lines of code