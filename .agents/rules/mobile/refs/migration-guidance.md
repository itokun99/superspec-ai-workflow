## 🚀 MIGRATION GUIDANCE

### CRITICAL VIOLATIONS  
1. `unified-dashboard-sections.tsx` (1450 lines)  
2. `UnifiedDashboardScreen.tsx` (773 lines)  
3. `student-list-screen.tsx` (352 lines)
4. **22 files** using direct `showMessage` imports from `react-native-flash-message`
5. **Multiple detail screens** with repetitive layout code (product, user, staff, student details)

### FILE SIZE LIMITS
- **ALL FILES**: <300 lines (absolute hard limit)
  - Screens: <300 lines
  - Feature Hooks: <300 lines  
  - Components: <300 lines
  - Containers: <300 lines

### REFACTORING REQUIREMENTS
1. **Extract Logic** → Feature Hooks (separate physical files)
2. **Design Tokens** → Replace hardcoded values with `@core/styles`
3. **FlashList** → Replace FlatList
4. **Memoization** → React.memo
5. **Cleanup** → AbortController
6. **Surface Mode** → Add `mode="flat"` to all Surface components
7. **ShowMessage Wrapper** → Replace direct imports with `@features/_global`
8. **Global Detail Screen** → Replace repetitive detail screen layouts with `@features/_global/components/GlobalDetailScreen`
9. **Modular Bilingual Translations** → Ensure all UI strings have entries in both `en/{module}.json` and `id/{module}.json`

### SHOWMESSAGE WRAPPER MIGRATION
**Replace all direct imports from `react-native-flash-message` with custom wrapper:**

```typescript
// ❌ BEFORE (WRONG)
import { showMessage } from 'react-native-flash-message';

// ✅ AFTER (CORRECT)
import { showMessage } from '@features/_global';
```

**Files requiring showMessage wrapper migration:**
- All files currently importing from `react-native-flash-message` (22 files identified)

### GLOBAL DETAIL SCREEN MIGRATION
**Refactor existing detail screens to use the unified GlobalDetailScreen component:**

```typescript
// ❌ BEFORE (WRONG) - Repetitive custom layouts
const ProductDetailScreen = () => {
  return (
    <BaseLayout>
      <ScrollView>
        {/* Custom header, sections, action buttons */}
      </ScrollView>
    </BaseLayout>
  );
};

// ✅ AFTER (CORRECT) - Using GlobalDetailScreen
const ProductDetailScreen = () => {
  return (
    <GlobalDetailScreen
      headerTitle={product.name}
      detailSections={/* section data */}
      actionButtons={/* button config */}
    />
  );
};
```

**Screens requiring GlobalDetailScreen migration:**
- `product-detail-screen.tsx`
- `user-detail-screen.tsx` 
- `staff-detail-screen.tsx`
- `student-detail-screen.tsx`
- Any other detail screens with similar repetitive patterns

### MODULAR BILINGUAL TRANSLATION REQUIREMENTS
**All new UI strings must be added to both modular translation files following the feature-based structure:**

- **English**: `@academyhub-mobile/src/core/libs/multilang/translations/en/{feature_module}.json`
- **Indonesian**: `@academyhub-mobile/src/core/libs/multilang/translations/id/{feature_module}.json`

**Add translation keys following existing feature module naming convention:**
```json
// en/partnercanteen.json
{
  "partnercanteen": {
    "productDetailTitle": "Product Detail"
  }
}

// id/partnercanteen.json
{
  "partnercanteen": {
    "productDetailTitle": "Detail Produk"
  }
}
```

**Common feature modules include:**
- `partnercanteen.json` - Canteen partner features
- `student.json` - Student-related features
- `teacherStaff.json` - Teacher/Staff features  
- `common.json` - Shared/common strings
- `auth.json` - Authentication flows
- `dashboard.json` - Dashboard content
- `notifications.json` - Notification messages
- And other feature-specific modules

### IMPORT ORGANIZATION (STRICT)
Always organize imports in this exact order:

```typescript
// 1. React & React Native core
import React from 'react';
import { View, StyleSheet } from 'react-native';

// 2. Third-party libraries (alphabetical)
import { useQuery } from '@tanstack/react-query';
import { Text, Button } from 'react-native-paper';

// 3. @core imports (alphabetical by subfolder)
import { colors, spacing } from '@core/styles';
import { StudentModel } from '@core/models';
import { useStudentListQuery } from '@core/states/queries';

// 4. @features imports
import { StudentListItem } from '@features/student/components';

// 5. Relative imports
import { StudentFilter } from './components/student-filter';
```

**NEW CODE**: Must comply immediately.
