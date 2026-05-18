# 📱 MOBILE DIRECTIVES (@academyhub-mobile/)

**Last Updated**: 2026-05-03  
**Version**: 2.7

## 🎯 SUMMARY

**Extremely strict architectural guardrails** for AcademyHub mobile app. **AI agents MUST follow without exception** to prevent Fat Screens, memory leaks, inline-styling violations, and UI component leakages.

---

This file serves as the main index for mobile directives. Each directive is now maintained in separate reference files for better maintainability and modularity.

## 🔥 DIRECTIVES

- [Directive 1: Strict Separation of Concerns](refs/separation-of-concerns.md)
- [Directive 2: Ironclad UI Purity & Elevated MD3 Dictatorship](refs/ui-purity.md)
- [Directive 3: Performance & Re-render Shields](refs/performance.md)
- [Directive 4: API Mapping & Type Safety](refs/api-mapping.md)
- [Directive 5: React Native Debugging Mandate](refs/debugging.md)
- [Directive 6: Standardized Query Module Structure](refs/query-structure.md)
- [Directive 7: Terminal Command Discipline](refs/terminal-discipline.md)
- [Directive 8: UI, STYLING & ARCHITECTURE ENFORCEMENT](refs/ui-styling-architecture.md)
- [Directive 9: Global Reusable Components & Bilingual Translation Requirements](refs/global-components-bilingual.md)
- [Directive 10: StandardListItem Mandatory Usage](refs/standard-list-item.md)
- [Directive 11: The 2-Step Upload Protocol](refs/upload-protocol.md)
- [Directive 12: Smart Hook Pattern](refs/smart-hook-pattern.md)
- [Directive 13: Zero TypeScript Errors Policy](refs/zero-ts-errors.md)
- [Directive 14: Single Query Instance Rule](refs/single-query-instance.md)
- [Directive 15: RBAC UI Consistency](refs/rbac-ui-consistency.md)
- [Directive 16: New Student Admission Refactor Insights — Dual Implementation Detection, Native Components, Dropdown Patterns](refs/enhancements-admission-refactor.md)
- [Directive 17: package.json overrides Can Break Gradle Autolinking + Codegen](refs/enhancements-admission-refactor.md#-enhancement-9-packagejson-overrides-break-gradle-autolinking--native-codegen)

## 🪝 SMART HOOK PATTERN (CRITICAL - ENFORCED)

**Principle: Screens are DUMB, Hooks are SMART**

**Screens (dumb):**
- Only contain JSX/layout
- Max 300 lines per screen file
- Call hooks for all business logic
- NO API calls directly
- NO state management directly
- NO complex calculations

**Hooks (smart):**
- All business logic
- State management via Jotai
- API calls via TanStack Query
- Complex calculations
- Data transformations

**Pattern:**
```typescript
// ✅ CORRECT - Screen.tsx (dumb)
export const StudentListScreen = () => {
  const { students, isLoading } = useStudentList();
  return <FlashList data={students} renderItem={renderItem} />;
};

// ✅ CORRECT - useStudentList.ts (smart hook)
export const useStudentList = () => {
  const query = useQuery({ queryKey: ['students'], queryFn: fetchStudents });
  const filteredStudents = useMemo(() =>
    query.data?.filter(s => s.active) ?? [],
    [query.data]
  );
  return { students: filteredStudents, isLoading: query.isLoading };
};

// ❌ WRONG - Screen with business logic
export const StudentListScreen = () => {
  const [students, setStudents] = useState([]);
  // business logic in screen = FORBIDDEN
};
```

**File naming:**
- Hooks: `use{Name}.ts` (e.g., `useStudentList.ts`)
- Custom hooks in `features/{module}/hooks/`

## 🚫 ZERO TYPESCRIPT ERRORS POLICY (CRITICAL)

**ALL TypeScript compilation errors MUST be resolved before completing work.**

**Enforcement:**
```bash
cd academyhub-mobile && yarn tsc --noEmit
```
Must return exit code 0 before marking any mobile task complete.

**Forbidden suppressions:**
- `as any` - Type assertions that bypass type checking
- `@ts-ignore` - Error suppression comments
- `@ts-expect-error` - Hiding known errors

**Why:**
- Prevents type safety degradation
- Catches bugs at compile time
- Makes refactoring safer
- Accumulated suppressions = technical debt

**If stuck on a type error:**
1. Fix the root cause (correct type annotation)
2. Extract to utility function with proper types
3. Ask for help before suppressing

## 🔄 SINGLE QUERY INSTANCE RULE (CRITICAL)

**NEVER call the same query hook multiple times in component tree.**

**Problem pattern (FORBIDDEN):**
```typescript
// ❌ WRONG - Duplicate useProfileQuery calls cause race conditions
const { data: profile1 } = useProfileQuery();
const { data: profile2 } = useProfileQuery(); // Duplicate!
```

**Correct pattern:**
```typescript
// ✅ CORRECT - Single instance, shared via context or hook composition
const useSharedProfile = () => {
  const query = useProfileQuery();
  return {
    profile: query.data,
    isLoading: query.isLoading,
    updateProfile: query.mutationFn,
  };
};

// Then components use the shared hook
const ProfileDisplay = () => {
  const { profile } = useSharedProfile();
  // ...
};

const ProfileEdit = () => {
  const { profile, updateProfile } = useSharedProfile();
  // ...
};
```

**Why:**
- Prevents race conditions
- Ensures state consistency
- Reduces unnecessary API calls
- Single source of truth for query state

## 🔐 RBAC UI CONSISTENCY (MANDATORY)

**Every screen with restricted access MUST:**

1. **PermissionGuard for actions:**
```tsx
<PermissionGuard permissionKey="student.data_student" requiredLevel={AccessLevel.FULL}>
  <Button icon="plus" onPress={handleCreate}>Add</Button>
</PermissionGuard>
```

2. **ReadOnlyBadge for limited access:**
```tsx
{accessLevel !== AccessLevel.FULL && (
  <ReadOnlyBadge accessLevel={accessLevel} />
)}
```

3. **ForbiddenScreen for no access:**
```tsx
if (accessLevel === AccessLevel.NONE) {
  return <ForbiddenScreen />;
}
```

**Inconsistent usage is a BUG:**
- PermissionGuard missing = users see actions they can't perform
- ReadOnlyBadge missing = users don't know their access is limited
- Both missing = confusion and support tickets

## 🔥 DIRECTIVE 12: SKILL INTEGRATION & AI SKILL DIRECTIVES

**REACT NATIVE SKILLS INTEGRATION**
- `react-native-best-practices` → MUST use FlashList, design tokens, Surface mode="flat", 300-line limit
- `react-native-standard-list` → MUST use StandardListItem, never custom list items
- `vercel-react-native-skills` → AcademyHub uses RN CLI (not Expo), Paper v5 patterns

**ACADEMYHUB-SPECIFIC SKILLS**
- `academyhub-component` → MUST follow ui-purity.md, Surface mode="flat", design tokens
- `academyhub-service` → MUST use /api/mobile/v1/, atomWithQuery pattern
- `academyhub-crud` → MUST follow 5-layer clean arch, RBAC seeding, 2-Step Upload
- `academyhub-screen` → MUST be <300 lines, logic in hooks, GlobalDetailScreen
- `academyhub-debug` → MUST use react-native-debugger-mcp before fixing

**GENERAL SKILLS**
- `enhance-prompt` & `prompt-builder` → For complex features, use before writing code
- `refactor` → Preserve Clean Architecture layers, 300-line limit

**CONFLICT RESOLUTION**
- Rules > Skills always
- Common conflicts and overrides

## 🚀 MIGRATION GUIDANCE & IMPORT ORGANIZATION

See [Migration Guidance](refs/migration-guidance.md) for critical violations and refactoring guidance.

**NEW CODE**: Must comply immediately.
