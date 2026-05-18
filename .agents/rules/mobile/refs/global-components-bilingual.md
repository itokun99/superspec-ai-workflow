## 🔥 DIRECTIVE 9: GLOBAL REUSABLE COMPONENTS & BILINGUAL TRANSLATION REQUIREMENTS

### GLOBAL DETAIL SCREEN MANDATORY USAGE

**ALWAYS use `@features/_global/components/GlobalDetailScreen` for detail screens that display key-value data with action buttons. This eliminates repetitive layout code across product, user, staff, and other detail screens.**

MUST: Use GlobalDetailScreen for all new detail screens  
MUST: Refactor existing detail screens to use GlobalDetailScreen  
NEVER: Create new custom detail screen layouts that duplicate functionality  

```typescript
// ✅ CORRECT - Use global GlobalDetailScreen component
import { GlobalDetailScreen } from '@features/_global/components/GlobalDetailScreen';

const ProductDetailScreen = () => {
  return (
    <GlobalDetailScreen
      headerTitle={product.name}
      detailSections={[
        {
          title: "Price",
          items: [
            { label: "Sale Price", value: product.price, icon: "cash" }
          ]
        }
      ]}
      actionButtons={[
        { label: "Edit", onPress: handleEdit, mode: "contained" }
      ]}
    />
  );
};

// ❌ WRONG - Creating custom detail screen layout
const ProductDetailScreen = () => {
  return (
    <BaseLayout>
      <ScrollView>
        {/* Custom layout code that duplicates GlobalDetailScreen functionality */}
      </ScrollView>
    </BaseLayout>
  );
};
```

### MODULAR BILINGUAL TRANSLATION COPY REQUIREMENTS (MANDATORY)

**All UI strings MUST have translations in both English and Indonesian modular JSON files following the feature-based directory structure in `@academyhub-mobile/src/core/libs/multilang/translations/`.**

#### MODULAR TRANSLATION DIRECTORY STRUCTURE:
- **English**: `@academyhub-mobile/src/core/libs/multilang/translations/en/{feature_module}.json`
- **Indonesian**: `@academyhub-mobile/src/core/libs/multilang/translations/id/{feature_module}.json`

#### FEATURE MODULE NAMING CONVENTION:
- **partnercanteen.json** - Canteen partner module
- **student.json** - Student module  
- **teacherStaff.json** - Teacher/Staff module
- **common.json** - Common/shared strings
- **auth.json** - Authentication module
- **dashboard.json** - Dashboard module
- **notifications.json** - Notifications module
- **validation.json** - Validation messages
- **routes.json** - Navigation route names
- **rbac.json** - RBAC permission labels
- And other feature-specific modules

#### MANDATORY REQUIREMENTS:
1. **Every new UI string** must be added to BOTH modular translation files (`en/{module}.json` and `id/{module}.json`)
2. **Consistent key naming** across both files (same key, different values)
3. **Use i18next format** with t() function calls in components
4. **Feature-specific keys** should follow the existing module structure

#### CORRECT TRANSLATION USAGE:

```typescript
// ✅ CORRECT - Using i18next with proper key structure
import { useTranslation } from 'react-i18next';

const MyComponent = () => {
  const { t } = useTranslation();
  
  return (
    <Text>{t('partnercanteen.productDetailTitle', 'Product Detail')}</Text>
  );
};
```

#### MODULAR TRANSLATION FILE FORMAT:

```json
// en/partnercanteen.json
{
  "partnercanteen": {
    "productDetailTitle": "Product Detail",
    "labelTipeLayanan": "Service Type"
  }
}

// id/partnercanteen.json  
{
  "partnercanteen": {
    "productDetailTitle": "Detail Produk",
    "labelTipeLayanan": "Tipe Layanan"
  }
}
```

### ENFORCEMENT PROTOCOL

**VIOLATIONS WILL BE REJECTED DURING CODE REVIEW:**
- ❌ New detail screens without GlobalDetailScreen usage
- ❌ UI strings without bilingual translation copies in modular files
- ❌ Missing translation keys in either en/{module}.json or id/{module}.json
- ❌ Hardcoded text strings instead of i18next usage
- ❌ Adding translations to flat en.json/id.json instead of modular files

**RULE OF THUMB**: Before committing any new UI component:
1. Check if GlobalDetailScreen can be used instead of custom layout
2. Ensure all new text strings have entries in both en/{module}.json and id/{module}.json
3. Use proper i18next t() function calls with fallback English text
4. Follow the existing feature module naming convention for translation files

### ADDITIONAL RULES (New Student Admission Module Learnings):

#### Translation File Location - MODULAR ONLY
- ❌ NEVER add translations to flat `translations/en.json` or `translations/id.json`
- ✅ ALWAYS add to modular files `translations/en/{feature}.json` and `translations/id/{feature}.json`
- The index.ts files merge all modular files - flat files are NOT used by the app
- Violation: Adding to flat files results in translations that are NEVER loaded

#### Navigation Architecture - Two Navigator Scope
- **RootStack** (in `@features/_root/components/Navigation.tsx`): Public routes accessible before login
  - Contains: LandingScreen, LoginScreen, ForgetPasswordScreen, ResetPasswordScreen, admissionPublicForm
  - RouteNames.landing, RouteNames.login, RouteNames.admissionPublicForm, etc.
- **UnifiedNavigation** (in `@features/_root/components/navigation/UnifiedNavigation.tsx`): Private routes after login
  - Contains: Dashboard, StudentList, New Student Admission List/Detail/Form, all authenticated screens
- **CRITICAL**: To navigate from LoginScreen to a screen, that screen MUST be in RootStack
- Example: `navigation.navigate(RouteNames.admissionPublicForm)` from LoginScreen requires admissionPublicForm registered in RootStack, not UnifiedNavigation