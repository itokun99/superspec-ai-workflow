# 📱 MOBILE DIRECTIVES (@academyhub-mobile/) — ENHANCEMENTS

**Last Updated**: 2026-05-03
**Version**: 2.6
**Source**: admission-refactor plan execution insights

---

## 🆕 ENHANCEMENT 1: DUAL IMPLEMENTATION DETECTION (CRITICAL)

**PROBLEM**: When a feature has BOTH separate component files AND inline implementations in the main screen, sub-agents often modify the wrong one.

**EXAMPLE FROM New Student Admission REFACTOR**:
- `public-form-step2.tsx` existed as a separate file
- BUT `admission-public-form-screen.tsx` had an **inline** `Step2BiodataOrangTua` component that was the ACTIVE one
- Tasks initially referenced the separate file, but the correct target was the inline version

### RULE:

**Before writing any task that modifies a form/step component:**

1. **Determine which implementation is active**:
   ```bash
   grep -rn "import.*public-form-step" academyhub-mobile/src/features/{module}/screens/
   ```
   If the separate step file is NOT imported by the screen, the inline version is active.

2. **Check for dual implementations**:
   - Separate files: `public-form-step1.tsx`, `public-form-step2.tsx`, etc.
   - Inline components: `const Step1...`, `const Step2...` inside the screen file
   - The one that's **imported** is the active one

3. **Clarify in task prompt**:
   - "The ACTIVE implementation is the inline Step2BiodataOrangTua at lines X-Y in admission-public-form-screen.tsx"
   - "Do NOT modify the separate public-form-step2.tsx file (not imported/active)"

### ANTI-PATTERN:
```
❌ WRONG: "Update public-form-step2.tsx to use InputSelectBottomSheet"
   → Updated the INACTIVE file while the active inline version kept using TextInput
```

### CORRECT PATTERN:
```
✅ CORRECT: "The active Step2 is INLINE at admission-public-form-screen.tsx:314-450.
   Update THAT file's pendidikan/pekerjaan TextInput fields to InputSelectBottomSheet."
```

---

## 🆕 ENHANCEMENT 2: VERIFY SUBAGENT WORK (MANDATORY)

**PROBLEM**: Sub-agents can complete a task technically but miss applying the fix to the actual execution path (e.g., create sanitize utility but never call it in the form).

### RULE:

**After every sub-agent task completion, verify:**

1. **Sanity check the integration**:
   ```bash
   # If task creates a utility, verify it's actually USED
   grep -n "sanitizeName" academyhub-mobile/src/features/admission/screens/admission-public-form-screen.tsx

   # If task adds a ref, verify the ref is CREATED
   grep -n "kelasSheetRef" academyhub-mobile/src/features/admission/screens/admission-public-form-screen.tsx
   ```

2. **Check claim vs reality**:
   - Subagent: "sanitizeName utility created and integrated"
   - Reality: `sanitize.ts` exists but was NOT imported in the form screen
   - Fix: Import and use it on the nama field

3. **For form components**:
   - Verify `onChangeText` uses the sanitization function
   - Verify `watch()` calls are added for selected values
   - Verify `setValue()` is passed/used correctly

### IMPLEMENTATION:

The orchestrator MUST run targeted grep queries after task completion to verify integration, not just check that the file exists.

---

## 🆕 ENHANCEMENT 3: PUBLIC FORM LAYOUT PATTERN

**PROBLEM**: `FormLayout` wraps `BaseLayout` which always renders `MainHeader` (auth-dependent UI). Public forms (New Student Admission registration, etc.) cannot use FormLayout.

### PATTERN:

```typescript
// academyhub-mobile/src/features/_global/components/PublicFormLayout.tsx
// - Uses SafeAreaView (NOT BaseLayout)
// - Uses Appbar.Header with optional back button (NO MainHeader)
// - Same footer pattern as FormLayout
// - For UNAUTHENTICATED forms only
```

**CREATED**: `PublicFormLayout.tsx` for New Student Admission public registration form

**WHEN TO USE**:
- New Student Admission/registration forms
- Public-facing forms without auth
- Any form that should NOT show MainHeader/navigation auth elements

**WHEN NOT TO USE**:
- Authenticated user forms (use FormLayout)
- Any screen requiring MainHeader

---

## 🆕 ENHANCEMENT 4: NATIVE COMPONENT INTEGRATION

**PROBLEM**: Custom `InputDateBottomSheet` was a 3-column scroll picker with Indonesian month names. The native `@react-native-community/datetimepicker` already installed provides better UX.

### PATTERN:

```typescript
// ✅ CORRECT: Native DateTimePicker wrapper
import DateTimePickerModal from '@react-native-community/datetimepicker';

// Display format: Indonesian locale
format(date, 'dd MMMM yyyy', { locale: id }) // "15 Januari 2010"

// Storage format: YYYY-MM-DD for API
`${year}-${month}-${day}` // "2010-01-15"
```

**WHEN TO REPLACE CUSTOM PICKERS**:
- `InputDateBottomSheet` → use `DateTimePicker` wrapper
- Native picker provides better UX, less code, easier maintenance
- @react-native-community/datetimepicker v9.1.0 already installed

---

## 🆕 ENHANCEMENT 5: JSON DATA FILES FOR DROPDOWNS

**PROBLEM**: Occupation and education fields were free-text, leading to inconsistent data.

### PATTERN:

```typescript
// Standardized data files
import pekerjaanOptions from '../data/pekerjaan.json';
import pendidikanOptions from '../data/pendidikan.json';

// Format matches OptionItem interface
[{ title: string, description: string, value: string }]
```

**FILES CREATED**:
- `academyhub-mobile/src/features/admission/data/pekerjaan.json` — 16 occupation options
- `academyhub-mobile/src/features/admission/data/pendidikan.json` — 11 education levels

**USE WHEN**:
- Creating dropdown fields for standardized data (occupation, education, etc.)
- Create a `data/` folder under the feature
- Populate with common Indonesian values
- Import and use with InputSelectBottomSheet

---

## 🆕 ENHANCEMENT 6: CASCADING SELECT RESET (useEffect)

**PROBLEM**: When user selects "MI" tingkatan (1-6 classes available) then changes to "MTS" (1-3 classes), the previously selected kelas (e.g., "5") becomes invalid.

### PATTERN:

```typescript
// Reset dependent field when parent changes
const selectedKelas = watch('kelas');
const selectedTingkatan = watch('tingkatan');

React.useEffect(() => {
  if (selectedKelas) {
    const maxKelas = selectedTingkatan === 'MI' ? 6 : 3;
    if (parseInt(selectedKelas) > maxKelas) {
      setValue('kelas', '', { shouldValidate: true });
    }
  }
}, [selectedTingkatan, selectedKelas, setValue]);
```

**USE WHEN**:
- Conditional dropdown options based on parent selection
- Parent selection invalidates child selection
- Example: tingkatan (MI/MTS/MA) → kelas (1-6 based on tingkatan)

---

## 🆕 ENHANCEMENT 7: CHARACTER LIMITS IN TWO PLACES

**PROBLEM**: maxLength on TextInput alone is not enough — Zod schema validation also needs `.max()` to catch API/form programmatic submissions.

### PATTERN:

```typescript
// 1. Zod schema (validation layer)
nama: z.string()
  .min(2, 'Nama minimal 2 karakter')
  .max(50, 'Nama maksimal 50 karakter')

// 2. TextInput JSX (UI layer)
<TextInput
  value={field.value ?? ''}
  onChangeText={field.onChange}
  maxLength={50}  // Visual feedback
/>
```

**BOTH REQUIRED**:
- Zod `.max()` → catches programmatic submissions, API calls, etc.
- JSX `maxLength` → provides visual feedback, prevents over-typing

**COMMON PAIRS**:
- `nama`: maxLength=50
- `tempat_lahir`: maxLength=50
- `alamat`: maxLength=255

---

## 🆕 ENHANCEMENT 8: INPUT SANITIZATION PATTERN

**PROBLEM**: User can type special characters/numbers in name fields that shouldn't be there.

### PATTERN:

```typescript
// sanitize.ts
export const sanitizeName = (input: string): string => {
  return input.replace(/[^a-zA-Z\s']/g, '');
};

// Usage in TextInput
onChangeText={(text) => field.onChange(sanitizeName(text))}
```

**WHEN TO USE**:
- Name fields (nama lengkap, nama ayah, nama ibu)
- Any field that should only contain letters and spaces
- Preserve apostrophes for names like "O'Neil"

**IMPORT**:
```typescript
import { sanitizeName } from '@core/utils';
```

---

## 🆕 ENHANCEMENT 9: package.json overrides BREAK Gradle autolinking + Native Codegen

**PROBLEM**: `package.json` `overrides` block caused `@types/react` version conflict that silently broke Gradle autolinking.

**IMPACT**:
- `npx @react-native-community/cli config` fails with `EOVERRIDE` error
- Gradle's `autolinkLibrariesFromCommand()` catches this and throws non-zero exit
- **Codegen never runs** → TurboModules not generated for New Architecture
- Native modules fail at runtime: `TurboModuleRegistry.getEnforcing(...): 'RNCDatePicker' could not be found`

**ROOT CAUSE CHAIN**:
```
package.json overrides @types/react version
  ↓
npx cli config fails with EOVERRIDE
  ↓
Gradle autolinkLibrariesFromCommand() exits non-zero
  ↓
Codegen tasks skipped (build appears to succeed but codegen missing)
  ↓
TurboModule not registered in native binary
  ↓
Runtime crash: Native module not found
```

**EXAMPLE FROM THIS DEBUG**:
```json
// PROBLEMATIC - caused npm override conflict
"overrides": {
  "@types/react": "19.1.0",
  "@types/react-native": "*"
}
```

**WHY IT'S SILENT**:
- Build appears to succeed (926 tasks)
- But `datetimepicker/android/build/generated/` is empty/missing
- Error only visible when running `npx @react-native-community/cli config` directly
- Runtime crash on Android when date picker is rendered

**RULES**:

1. **Before any React Native build that uses New Architecture**:
   ```bash
   yarn react-native config
   ```
   If this fails, fix before building.

2. **Check codegen output after building**:
   ```bash
   ls -la node_modules/{library}/android/build/generated/
   ```
   If `generated/` is missing/empty, codegen didn't run → build will fail at runtime.

3. **Avoid conflicting overrides**:
   - `overrides.@types/react` must match `dependencies.@types/react` version
   - Or use `resolutions` (yarn) instead of `overrides` if possible
   - Test `yarn react-native config` after any package.json change

4. **When debugging native module not found errors** (e.g., `RNCDatePicker could not be found`):
   - First verify: `yarn react-native config` works
   - Then verify: codegen files exist for the library
   - Then rebuild after fixing

**DIAGNOSTIC COMMANDS**:
```bash
# Test if autolinking works
yarn react-native config

# Check if codegen ran for a specific library
ls -la node_modules/@react-native-community/datetimepicker/android/build/generated/

# Full rebuild
cd android && ./gradlew clean && cd ..
yarn start:reset && yarn android
```

---

## 📝 CHANGELOG

| Version | Date | Change |
|---------|------|--------|
| 2.7 | 2026-05-03 | Added Enhancement 9: package.json overrides can break Gradle autolinking/codegen |
| 2.6 | 2026-05-03 | Added 8 enhancements from admission-refactor plan execution |
| 2.5 | 2026-05-02 | Added Terminal Command Discipline reference |
| 2.4 | 2026-05-01 | Added RBAC UI Consistency directive |
| 2.3 | 2026-04-15 | Added Smart Hook Pattern mandate |
| 2.2 | 2026-04-01 | Added Zero TypeScript Errors Policy |
| 2.1 | 2026-03-15 | Added Single Query Instance Rule |
| 2.0 | 2026-03-01 | Major restructuring with reference files |