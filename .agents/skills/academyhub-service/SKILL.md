---
name: academyhub-service
description: Create API services for entities in the AcademyHub mobile app.
---

# academyhub-service

Create API services for entities in the AcademyHub mobile app.

## When to Use
- User requests "Create service for [Entity]"
- User asks for API integration
- Need to create service layer for backend communication
- Need query module (keys + queries) for TanStack Query

## What It Creates
- API service with CRUD methods in `@core/services/`
- Query keys in `@core/states/queries/{entity}/keys.ts`
- Query hooks in `@core/states/queries/{entity}/query.ts`
- Barrel export in `@core/states/queries/{entity}/index.ts`
- Proper TypeScript typing throughout

## MANDATORY PATTERNS

### 1. API Endpoint Structure
**ALL mobile services MUST use `/api/mobile/v1/` endpoints:**
```typescript
// ✅ CORRECT
const API_URL = '/api/mobile/v1/students';

// ❌ WRONG - Never use web endpoints
const API_URL = '/api/v1/students';
```

### 2. Service Structure
```typescript
// src/core/services/student.service.ts
export interface StudentListParams {
  keyword?: string;
  page?: number;
  limit?: number;
}

export interface StudentListResponse {
  data: Student[];
  total: number;
  page: number;
  page_size: number;
}

const getStudentList = async (params?: StudentListParams): Promise<StudentListResponse> => {
  const { data } = await apiClient.get<ApiResponse<StudentListResponse>>(
    '/api/mobile/v1/students',
    { params }
  );
  return data.data;
};

export const studentService = {
  getStudentList,
  getStudentDetail,
  create,
  update,
  delete: deleteStudent,
};
```

### 3. Query Module Structure
**Every query module MUST follow the 3-file pattern:**

```typescript
// src/core/states/queries/student/keys.ts
export const studentQueryKeys = {
  all: ['students'] as const,
  lists: () => [...studentQueryKeys.all, 'list'] as const,
  list: (params?: StudentListParams) => [...studentQueryKeys.lists(), params] as const,
  details: () => [...studentQueryKeys.all, 'detail'] as const,
  detail: (id: number) => [...studentQueryKeys.details(), id] as const,
};
```

```typescript
// src/core/states/queries/student/query.ts
export const useStudentListQuery = (params?: StudentListParams) => {
  return useQuery({
    queryKey: studentQueryKeys.list(params),
    queryFn: () => studentService.getStudentList(params),
    staleTime: 5 * 60 * 1000,
  });
};
```

```typescript
// src/core/states/queries/student/index.ts
export * from './keys';
export * from './query';
```

### 4. Context Injection
Services MUST inject context (like selected school ID) from Jotai atoms:
```typescript
export const useStudentListQuery = (params?: StudentListParams) => {
  const selectedSchoolId = useAtomValue(selectedSchoolIdAtom);
  
  const paramsWithContext = {
    ...params,
    academyhub_id: selectedSchoolId,
  };

  return useQuery({
    queryKey: studentQueryKeys.list(paramsWithContext),
    queryFn: () => studentService.getStudentList(paramsWithContext),
  });
};
```

## Implementation Guidelines
- Follow mobile critical rules from AGENTS.md
- Use proper TypeScript typing - no `any` type
- Implement robust error handling (Timeout, 500 Server Error, No Internet Connection)
- Never hardcode API base URLs - use environment variables
- Follow defined request/response contracts with backend
- Use structured error handling patterns
- Ensure proper validation of responses
- **MUST use `/api/mobile/v1/` endpoints**
- **MUST follow 3-file query module structure (keys.ts + query.ts + index.ts)**
- **NEVER call services directly from screens - always use query hooks**

## References
- API mapping rules: `.agents/rules/mobile/refs/api-mapping.md`
- Query structure rules: `.agents/rules/mobile/refs/query-structure.md`
- Separation of concerns: `.agents/rules/mobile/refs/separation-of-concerns.md`
