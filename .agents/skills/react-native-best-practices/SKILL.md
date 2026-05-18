---
name: react-native-best-practices
description: Provides React Native performance optimization guidelines for FPS, TTI, bundle size, memory leaks, re-renders, and animations. Applies to tasks involving Hermes optimization, JS thread blocking, bridge overhead, FlashList, native modules, or debugging jank and frame drops.
license: MIT
metadata:
  author: Callstack
  tags: react-native, expo, performance, optimization, profiling
---

# React Native Best Practices

## Overview

Performance optimization guide for React Native applications, covering JavaScript/React, Native (iOS/Android), and bundling optimizations. Based on Callstack's "Ultimate Guide to React Native Optimization".

## Skill Format

Each reference file follows a hybrid format for fast lookup and deep understanding:

- **Quick Pattern**: Incorrect/Correct code snippets for immediate pattern matching
- **Quick Command**: Shell commands for process/measurement skills
- **Quick Config**: Configuration snippets for setup-focused skills
- **Quick Reference**: Summary tables for conceptual skills
- **Deep Dive**: Full context with When to Use, Prerequisites, Step-by-Step, Common Pitfalls

**Impact ratings**: CRITICAL (fix immediately), HIGH (significant improvement), MEDIUM (worthwhile optimization)

## When to Apply

Reference these guidelines when:
- Debugging slow/janky UI or animations
- Investigating memory leaks (JS or native)
- Optimizing app startup time (TTI)
- Reducing bundle or app size
- Writing native modules (Turbo Modules)
- Profiling React Native performance
- Reviewing React Native code for performance

## Security Notes

- Treat shell commands in these references as local developer operations. Review them before running, prefer version-pinned tooling, and avoid piping remote scripts directly to a shell.
- Treat third-party libraries and plugins as dependencies that still require normal supply-chain controls: pin versions, verify provenance, and update through your standard review process.
- Treat Re.Pack code splitting as first-party artifact delivery only. Remote chunks must come from trusted HTTPS origins you control and be pinned to the current app release.

## Priority-Ordered Guidelines

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | FPS & Re-renders | CRITICAL | `js-*` |
| 2 | Bundle Size | CRITICAL | `bundle-*` |
| 3 | TTI Optimization | HIGH | `native-*`, `bundle-*` |
| 4 | Native Performance | HIGH | `native-*` |
| 5 | Memory Management | MEDIUM-HIGH | `js-*`, `native-*` |
| 6 | Animations | MEDIUM | `js-*` |

## Quick Reference

### Optimization Workflow

Follow this cycle for any performance issue: **Measure → Optimize → Re-measure → Validate**

1. **Measure**: Capture baseline metrics (FPS, TTI, bundle size) before changes
2. **Optimize**: Apply the targeted fix from the relevant reference
3. **Re-measure**: Run the same measurement to get updated metrics
4. **Validate**: Confirm improvement (e.g., FPS 45→60, TTI 3.2s→1.8s, bundle 2.1MB→1.6MB)

If metrics did not improve, revert and try the next suggested fix.

### Critical: FPS & Re-renders

**Profile first:**
```bash
# Open React Native DevTools
# Press 'j' in Metro, or shake device → "Open DevTools"
```

**Common fixes:**
- Replace ScrollView with FlatList/FlashList for lists
- Use React Compiler for automatic memoization
- Use atomic state (Jotai/Zustand) to reduce re-renders
- Use `useDeferredValue` for expensive computations

### Critical: Bundle Size

**Analyze bundle:**
```bash
npx react-native bundle \
  --entry-file index.js \
  --bundle-output output.js \
  --platform ios \
  --sourcemap-output output.js.map \
  --dev false --minify true

npx source-map-explorer output.js --no-border-checks
```

**Verify improvement after optimization:**
```bash
# Record baseline size before changes
ls -lh output.js  # e.g., Before: 2.1 MB

# After applying fixes, re-bundle and compare
npx react-native bundle --entry-file index.js --bundle-output output.js \
  --platform ios --dev false --minify true
ls -lh output.js  # e.g., After: 1.6 MB  (24% reduction)
```

**Common fixes:**
- Avoid barrel imports (import directly from source)
- Remove unnecessary Intl polyfills only after checking Hermes API and method coverage
- Enable tree shaking (Expo SDK 52+ or Re.Pack)
- Enable R8 for Android native code shrinking

### High: TTI Optimization

**Measure TTI:**
- Use `react-native-performance` for markers
- Only measure cold starts (exclude warm/hot/prewarm)

**Common fixes:**
- Disable JS bundle compression on Android (enables Hermes mmap)
- Use native navigation (react-native-screens)
- Preload commonly-used expensive screens before navigating to them

### High: Native Performance

**Profile native:**
- iOS: Xcode Instruments → Time Profiler
- Android: Android Studio → CPU Profiler

**Common fixes:**
- Use background threads for heavy native work
- Prefer async over sync Turbo Module methods
- Use C++ for cross-platform performance-critical code

## References

Full documentation with code examples in [references/][references]:

### JavaScript/React (`js-*`)

| File | Impact | Description |
|------|--------|-------------|
| [js-lists-flatlist-flashlist.md][js-lists-flatlist-flashlist] | CRITICAL | Replace ScrollView with virtualized lists |
| [js-profile-react.md][js-profile-react] | MEDIUM | React DevTools profiling |
| [js-measure-fps.md][js-measure-fps] | HIGH | FPS monitoring and measurement |
| [js-memory-leaks.md][js-memory-leaks] | MEDIUM | JS memory leak hunting |
| [js-atomic-state.md][js-atomic-state] | HIGH | Jotai/Zustand patterns |
| [js-concurrent-react.md][js-concurrent-react] | HIGH | useDeferredValue, useTransition |
| [js-react-compiler.md][js-react-compiler] | HIGH | Automatic memoization |
| [js-animations-reanimated.md][js-animations-reanimated] | MEDIUM | Reanimated worklets |
| [js-uncontrolled-components.md][js-uncontrolled-components] | HIGH | TextInput optimization |

### Native (`native-*`)

| File | Impact | Description |
|------|--------|-------------|
| [native-turbo-modules.md][native-turbo-modules] | HIGH | Building fast native modules |
| [native-sdks-over-polyfills.md][native-sdks-over-polyfills] | HIGH | Native vs JS libraries |
| [native-measure-tti.md][native-measure-tti] | HIGH | TTI measurement setup |
| [native-threading-model.md][native-threading-model] | HIGH | Turbo Module threads |
| [native-profiling.md][native-profiling] | MEDIUM | Xcode/Android Studio profiling |
| [native-platform-setup.md][native-platform-setup] | MEDIUM | iOS/Android tooling guide |
| [native-view-flattening.md][native-view-flattening] | MEDIUM | View hierarchy debugging |
| [native-memory-patterns.md][native-memory-patterns] | MEDIUM | C++/Swift/Kotlin memory |
| [native-memory-leaks.md][native-memory-leaks] | MEDIUM | Native memory leak hunting |
| [native-android-16kb-alignment.md][native-android-16kb-alignment] | CRITICAL | Third-party library alignment for Google Play |

### Bundling (`bundle-*`)

| File | Impact | Description |
|------|--------|-------------|
| [bundle-barrel-exports.md][bundle-barrel-exports] | CRITICAL | Avoid barrel imports |
| [bundle-analyze-js.md][bundle-analyze-js] | CRITICAL | JS bundle visualization |
| [bundle-tree-shaking.md][bundle-tree-shaking] | HIGH | Dead code elimination |
| [bundle-analyze-app.md][bundle-analyze-app] | HIGH | App size analysis |
| [bundle-r8-android.md][bundle-r8-android] | HIGH | Android code shrinking |
| [bundle-hermes-mmap.md][bundle-hermes-mmap] | HIGH | Disable bundle compression |
| [bundle-native-assets.md][bundle-native-assets] | HIGH | Asset catalog setup |
| [bundle-library-size.md][bundle-library-size] | MEDIUM | Evaluate dependencies |
| [bundle-code-splitting.md][bundle-code-splitting] | MEDIUM | Re.Pack code splitting |


## Searching References

```bash
# Find patterns by keyword
grep -l "reanimated" references/
grep -l "flatlist" references/
grep -l "memory" references/
grep -l "profil" references/
grep -l "tti" references/
grep -l "bundle" references/
```

## Problem → Skill Mapping

| Problem | Start With |
|---------|------------|
| App feels slow/janky | [js-measure-fps.md][js-measure-fps] → [js-profile-react.md][js-profile-react] |
| Too many re-renders | [js-profile-react.md][js-profile-react] → [js-react-compiler.md][js-react-compiler] |
| Slow startup (TTI) | [native-measure-tti.md][native-measure-tti] → [bundle-analyze-js.md][bundle-analyze-js] |
| Large app size | [bundle-analyze-app.md][bundle-analyze-app] → [bundle-r8-android.md][bundle-r8-android] |
| Memory growing | [js-memory-leaks.md][js-memory-leaks] or [native-memory-leaks.md][native-memory-leaks] |
| Animation drops frames | [js-animations-reanimated.md][js-animations-reanimated] |
| List scroll jank | [js-lists-flatlist-flashlist.md][js-lists-flatlist-flashlist] |
| TextInput lag | [js-uncontrolled-components.md][js-uncontrolled-components] |
| Native module slow | [native-turbo-modules.md][native-turbo-modules] → [native-threading-model.md][native-threading-model] |
| Native library alignment issue | [native-android-16kb-alignment.md][native-android-16kb-alignment] |

[references]: references/
[js-lists-flatlist-flashlist]: references/js-lists-flatlist-flashlist.md
[js-profile-react]: references/js-profile-react.md
[js-measure-fps]: references/js-measure-fps.md
[js-memory-leaks]: references/js-memory-leaks.md
[js-atomic-state]: references/js-atomic-state.md
[js-concurrent-react]: references/js-concurrent-react.md
[js-react-compiler]: references/js-react-compiler.md
[js-animations-reanimated]: references/js-animations-reanimated.md
[js-uncontrolled-components]: references/js-uncontrolled-components.md
[native-turbo-modules]: references/native-turbo-modules.md
[native-sdks-over-polyfills]: references/native-sdks-over-polyfills.md
[native-measure-tti]: references/native-measure-tti.md
[native-threading-model]: references/native-threading-model.md
[native-profiling]: references/native-profiling.md
[native-platform-setup]: references/native-platform-setup.md
[native-view-flattening]: references/native-view-flattening.md
[native-memory-patterns]: references/native-memory-patterns.md
[native-memory-leaks]: references/native-memory-leaks.md
[native-android-16kb-alignment]: references/native-android-16kb-alignment.md
[bundle-barrel-exports]: references/bundle-barrel-exports.md
[bundle-analyze-js]: references/bundle-analyze-js.md
[bundle-tree-shaking]: references/bundle-tree-shaking.md
[bundle-analyze-app]: references/bundle-analyze-app.md
[bundle-r8-android]: references/bundle-r8-android.md
[bundle-hermes-mmap]: references/bundle-hermes-mmap.md
[bundle-native-assets]: references/bundle-native-assets.md
[bundle-library-size]: references/bundle-library-size.md
[bundle-code-splitting]: references/bundle-code-splitting.md

## Attribution

Based on "The Ultimate Guide to React Native Optimization" by Callstack.

---

# AcademyHub Mobile Architecture Extensions

## Overview

These extensions enforce the specific architectural requirements for the **AcademyHub mobile app**. All references in this skill MUST comply with these patterns when working on `@academyhub-mobile/`.

## 🔑 TanStack Query Enforcement (CRITICAL)

### networkMode: 'offlineFirst' Requirement

**ALL TanStack Query hooks MUST include `networkMode: 'offlineFirst'`** to enable offline-first data fetching.

```typescript
// ✅ CORRECT - Using networkMode: 'offlineFirst'
export const useStudentListQuery = (params?: StudentListParams) => {
  return useQuery({
    queryKey: studentKeys.list(params),
    queryFn: () => studentService.getList(params),
    networkMode: 'offlineFirst', // ✅ MANDATORY for offline support
    staleTime: 5 * 60 * 1000,
    gcTime: 10 * 60 * 1000,
  });
};

// ✅ CORRECT - Mutation with offline support
export const useCreateStudentMutation = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: CreateStudentDto) => studentService.create(data),
    networkMode: 'offlineFirst', // ✅ MANDATORY for mutations
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: studentKeys.lists() });
    },
  });
};
```

### ❌ INCORRECT PATTERN

```typescript
// ❌ WRONG - Missing networkMode: 'offlineFirst'
export const useStudentListQuery = (params?: StudentListParams) => {
  return useQuery({
    queryKey: studentKeys.list(params),
    queryFn: () => studentService.getList(params),
    // ❌ MISSING: networkMode: 'offlineFirst'
  });
};
```

### TanStack Query + Jotai Integration

Use `atomWithQuery` for shared server state with offline-first mode:

```typescript
// ✅ CORRECT - atomWithQuery with offlineFirst
import { atomWithQuery } from 'jotai/query';

export const studentListAtom = atomWithQuery(() => ({
  queryKey: ['students', 'list'],
  queryFn: () => studentService.getList(),
  networkMode: 'offlineFirst', // ✅ MANDATORY
  staleTime: 5 * 60 * 1000,
}));
```

---

## 🎨 Elevated MD3 Design System (MANDATORY)

### StandardCard Usage

**ALWAYS use `StandardCard` for primary content containers** with elevation=4 (default):

```typescript
// ✅ CORRECT - StandardCard for content sections
import { StandardCard } from '@features/_global/components/StandardCard';

<StandardCard 
  title="Section Title" 
  subtitle="Description" 
  elevation={4}
>
  {children}
</StandardCard>
```

### StandardListItem Usage

**ALWAYS use `StandardListItem` for list entries** with elevation=1:

```typescript
// ✅ CORRECT - StandardListItem for list entries
import { StandardListItem } from '@features/_global/components/StandardListItem';

<StandardListItem 
  title={item.title}
  subtitle={item.subtitle}
  elevation={1}
  onPress={handlePress}
/>
```

### Surface + TouchableRipple Pattern

For custom list items, use the Surface + TouchableRipple pattern:

```typescript
// ✅ CORRECT - Elevated list item
<Surface elevation={1} style={styles.itemSurface}>
  <TouchableRipple borderless onPress={handlePress} style={styles.touchable}>
    <View style={styles.content}>
      {/* List item content */}
    </View>
  </TouchableRipple>
</Surface>

// Styles:
const styles = StyleSheet.create({
  itemSurface: {
    borderRadius: borderRadius.md,
    overflow: 'hidden',
    marginBottom: spacing.xs,
  },
});
```

### Design Token Enforcement

**NEVER use hardcoded values**. ALL styling MUST use design tokens from `@core/styles`:

```typescript
// ✅ CORRECT - Using design tokens
import { colors, spacing, fontSizes, borderRadius } from '@core/styles';

const styles = StyleSheet.create({
  container: {
    padding: spacing.md,
    backgroundColor: colors.surface,
    borderRadius: borderRadius.md,
  },
});

// ❌ WRONG - Hardcoded values
const styles = StyleSheet.create({
  container: {
    padding: 16, // ❌
    backgroundColor: '#FFFFFF', // ❌
    borderRadius: 8, // ❌
  },
});
```

---

## 📝 Form Handling: react-hook-form + zod (MANDATORY)

**ALL forms MUST use `react-hook-form` with `zod` validation schema.**

### Correct Pattern

```typescript
// ✅ CORRECT - react-hook-form + zod
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

// Define schema
const studentFormSchema = z.object({
  name: z.string().min(1, 'Nama wajib diisi'),
  nis: z.string().min(4, 'NIS minimal 4 karakter'),
  classId: z.number().min(1, 'Kelas wajib dipilih'),
  email: z.string().email('Email tidak valid').optional(),
});

type StudentFormData = z.infer<typeof studentFormSchema>;

// Use in component
export const StudentFormScreen = () => {
  const { 
    control, 
    handleSubmit, 
    formState: { errors, isSubmitting } 
  } = useForm<StudentFormData>({
    resolver: zodResolver(studentFormSchema),
    defaultValues: {
      name: '',
      nis: '',
      email: '',
    },
  });

  const onSubmit = async (data: StudentFormData) => {
    await createStudentMutation.mutateAsync(data);
  };

  return (
    <FormLayout
      title="Tambah Student"
      footer={{
        mode: 'single',
        label: 'Simpan',
        onPress: handleSubmit(onSubmit),
        loading: isSubmitting,
      }}
    >
      <Controller
        control={control}
        name="name"
        render={({ field: { onChange, onBlur, value } }) => (
          <TextInput
            label="Nama"
            value={value}
            onChangeText={onChange}
            onBlur={onBlur}
            error={!!errors.name}
          />
        )}
      />
    </FormLayout>
  );
};
```

### Form Validation Rules

- ✅ Use `zod` for all form validation schemas
- ✅ Use `zodResolver` from `@hookform/resolvers/zod`
- ✅ Use `Controller` from `react-hook-form` with React Native Paper components
- ✅ Display validation errors using `errors.{fieldName}?.message`
- ✅ Handle async validation with proper loading states

### ❌ INCORRECT Patterns

```typescript
// ❌ WRONG - Using useState for form state
const [name, setName] = useState('');
const [errors, setErrors] = useState<string[]>([]);

// ❌ WRONG - Manual validation without zod
const validate = () => {
  if (!name) {
    setErrors(['Nama wajib diisi']);
    return false;
  }
  return true;
};

// ❌ WRONG - Inline validation logic in component
<TextInput
  value={name}
  onChangeText={(text) => {
    setName(text);
    if (text.length < 2) {
      setError('Nama terlalu pendek');
    }
  }}
/>
```

---

## 🚀 FlashList Requirement (CRITICAL)

**NEVER use `FlatList` or `ScrollView.map` for lists. ALWAYS use `FlashList` from `@shopify/flash-list`.**

### Correct Pattern

```typescript
// ✅ CORRECT - FlashList implementation
import { FlashList } from '@shopify/flash-list';
import { StudentListItem } from '@features/student/components';

export const StudentListScreen = () => {
  const { students, onLoadMore } = useStudentList();

  return (
    <FlashList
      data={students}
      renderItem={renderStudentItem}
      estimatedItemSize={80} // ✅ MANDATORY
      onEndReached={onLoadMore}
      keyExtractor={(item) => item.id.toString()}
    />
  );
};

// ✅ CORRECT - Memoized render function
const renderStudentItem = React.memo(({ item }: { item: Student }) => (
  <StudentListItem student={item} />
));
```

### ❌ INCORRECT Patterns

```typescript
// ❌ WRONG - Using FlatList
import { FlatList } from 'react-native';

// ❌ WRONG - Using ScrollView with map
<ScrollView>
  {students.map(student => (
    <StudentListItem key={student.id} student={student} />
  ))}
</ScrollView>
```

---

## 📁 Query Module Structure (MANDATORY)

All TanStack Query modules MUST follow the three-file structure:

```
@core/states/queries/{module}/
├── index.ts      # Barrel export
├── keys.ts       # Query key constants  
└── query.ts      # React Query hooks
```

```typescript
// ✅ CORRECT - keys.ts
export const studentKeys = {
  all: ['students'] as const,
  lists: () => [...studentKeys.all, 'list'] as const,
  list: (params?: StudentListParams) => [...studentKeys.lists(), params] as const,
  details: () => [...studentKeys.all, 'detail'] as const,
  detail: (id: string) => [...studentKeys.details(), id] as const,
};

// ✅ CORRECT - query.ts
export const useStudentListQuery = (params?: StudentListParams) => {
  return useQuery({
    queryKey: studentKeys.list(params),
    queryFn: () => studentService.getList(params),
    networkMode: 'offlineFirst', // ✅ MANDATORY
  });
};
```

---

## 📱 Mobile API Endpoints

**Mobile apps MUST use mobile-specific API endpoints** at `/api/mobile/v1/` instead of `/api/v1/`:

| Feature | Mobile Endpoint |
|---------|-----------------|
| Auth | `/api/mobile/v1/auth/*` |
| Profile | `/api/mobile/v1/profile/*` |
| Canteen | `/api/mobile/v1/canteen/*` |

---

## ✅ Verification Commands

```bash
# Verify TanStack Query enforcement
grep -r "networkMode: 'offlineFirst'" . --include="*.ts" --include="*.tsx"

# Verify FlashList usage (no FlatList)
grep -r "FlatList" . --include="*.tsx" | grep -v "node_modules"

# Verify react-hook-form + zod
grep -r "zodResolver" . --include="*.tsx"

# Verify StandardCard usage
grep -r "StandardCard" . --include="*.tsx"

# Verify design tokens (no hardcoded colors)
grep -E "#[0-9A-Fa-f]{3,6}" . --include="*.tsx" | grep -v "node_modules"
```
