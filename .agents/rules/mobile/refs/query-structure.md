## 🔥 DIRECTIVE 6: STANDARDIZED QUERY MODULE STRUCTURE (MANDATORY)

### QUERY MODULE DIRECTORY STRUCTURE

**ALL TanStack Query modules in `@core/states/queries/` MUST follow the standardized three-file structure pattern** established by the `children/` module:

```
@core/states/queries/{module}/
├── index.ts      # Barrel export file
├── keys.ts       # Query key constants and factories  
└── query.ts      # React Query hooks (useQuery, useMutation)
```

### FILE RESPONSIBILITIES

#### `index.ts` - Barrel Export (MANDATORY)
- **ONLY contains barrel exports**: `export * from './keys'; export * from './query';`
- **NEVER contains logic, imports, or implementations**
- **MUST be exactly 2 lines** (except for comment headers if needed)

```typescript
// ✅ CORRECT - index.ts
export * from './keys';
export * from './query';
```

#### `keys.ts` - Query Key Constants (MANDATORY)  
- **Contains ONLY query key factory functions and constants**
- **MUST use const assertion (`as const`) for all key arrays**
- **MUST follow hierarchical key structure**: `[domain, entity, operation, params...]`
- **MUST import types from `@core/services` or `@core/models` when needed**
- **SHOULD include JSDoc explaining key purpose**

```typescript
// ✅ CORRECT - keys.ts
import type { BillingListParams } from '@core/services';

export const billingKeys = {
  all: ['billings'] as const,
  lists: () => [...billingKeys.all, 'list'] as const,
  list: (params?: BillingListParams) =>
    [...billingKeys.lists(), params] as const,
  details: () => [...billingKeys.all, 'detail'] as const,
  detail: (id: string | number) => [...billingKeys.details(), id] as const,
};
```

#### `query.ts` - React Query Hooks (MANDATORY)
- **Contains ONLY React Query hooks** (`useQuery`, `useMutation`, `useInfiniteQuery`)
- **MUST import query keys from `./keys`**
- **MUST import services from `@core/services`**
- **MUST include proper error handling and retry logic**
- **SHOULD include JSDoc explaining hook purpose, backend endpoints, and parameters**
- **MUST use proper staleTime, gcTime, and cache configuration**
- **MUST invalidate appropriate query keys in mutations**

```typescript
// ✅ CORRECT - query.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingService, Billing, BillingListParams } from '@core/services';
import { billingKeys } from './keys';

/**
 * Hook to get list of billings
 */
export const useBillingListQuery = (params?: BillingListParams) => {
  return useQuery({
    queryKey: billingKeys.list(params),
    queryFn: () => billingService.getList(params),
  });
};

/**
 * Hook to create billing
 */
export const useCreateBillingMutation = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (data: Partial<Billing>) => billingService.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: billingKeys.lists() });
      queryClient.invalidateQueries({ queryKey: billingKeys.summary() });
    },
  });
};
```

### PROHIBITED PATTERNS (STRICTLY FORBIDDEN)

- ❌ **Standalone `.queries.ts` files** outside of module directories
- ❌ **Non-standard file naming** like `module.queries.ts`, `module.query-keys.ts`, `module.mutations.ts`
- ❌ **Mixed queries and mutations in separate files** - all hooks go in single `query.ts`
- ❌ **Query logic in `index.ts`** - only barrel exports allowed
- ❌ **Keys defined inline in query files** - MUST be in separate `keys.ts`
- ❌ **Missing const assertions** on query key arrays
- ❌ **Hardcoded query keys** scattered throughout codebase

### ROOT INDEX EXPORT REQUIREMENTS

The root `@core/states/queries/index.ts` file:
- **MUST export each module directory**: `export * from "./{module}";`
- **MUST NOT export individual files**: `export * from "./{module}.queries";`
- **MUST maintain alphabetical order** for readability

```typescript
// ✅ CORRECT - root index.ts
export * from "./admin-dashboard";
export * from "./attendance";  
export * from "./auth";
export * from "./billing";
// ... other modules in alphabetical order
```

### MIGRATION REQUIREMENTS

**EXISTING CODEBASE**: All modules with standalone `.queries.ts` files or non-standard naming **MUST be migrated** to the standard structure.

**NEW DEVELOPMENT**: All new query modules **MUST follow** this structure from inception.

**VIOLATIONS**: Any deviation from this structure **WILL BE REJECTED** during code review.

### BENEFITS OF STANDARDIZATION

- **Consistency**: Every developer knows exactly where to find query logic
- **Maintainability**: Clear separation of concerns between keys and hooks  
- **Discoverability**: Easy to navigate and understand query module structure
- **Type Safety**: Proper imports and exports ensure correct typing
- **Performance**: Optimized query key invalidation and caching strategies
- **Testing**: Isolated units make testing query hooks straightforward

**RULE OF THUMB**: If you're creating or modifying query modules, they **MUST** follow this exact three-file structure. No exceptions.