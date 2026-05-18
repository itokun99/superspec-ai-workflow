## 🔥 DIRECTIVE 8: UI, STYLING & ARCHITECTURE ENFORCEMENT

### MANDATORY SURFACE MODE='FLAT' (CRITICAL)

**ALWAYS explicitly set `mode="flat"` on ALL `<Surface>` components from `react-native-paper`, regardless of elevation value.**

MUST: Set `mode="flat"` on every Surface component  
MUST NOT: Omit the mode prop on any Surface component  
NEVER: Use `mode="elevated"` or any other mode value  

```typescript
// ✅ CORRECT - Always include mode="flat"
<Surface elevation={1} mode="flat" style={styles.itemSurface}>
  {/* Content */}
</Surface>

// ❌ WRONG - Missing mode prop
<Surface elevation={1} style={styles.itemSurface}>
  {/* Content */}
</Surface>

// ❌ WRONG - Using elevated mode
<Surface elevation={1} mode="elevated" style={styles.itemSurface}>
  {/* Content */}
</Surface>
```

### STRICT SHOWMESSAGE IMPORT ENFORCEMENT

**You are STRICTLY FORBIDDEN from importing `showMessage` directly from `react-native-flash-message`. You MUST always use the custom wrapper from `@features/_global`.**

MUST: Import showMessage from `@features/_global`  
MUST NOT: Import showMessage from `react-native-flash-message`  
NEVER: Create direct imports from third-party flash message libraries  

```typescript
// ✅ CORRECT - Use custom wrapper
import { showMessage } from '@features/_global';

// ❌ WRONG - Direct import from library
import { showMessage } from 'react-native-flash-message';
```

### APPSTYLES ARRAY COMBINATION REQUIREMENT

**You are STRICTLY FORBIDDEN from using inline styles. You MUST leverage `appStyles` from `@core/styles` alongside `StyleSheet.create` using array syntax.**

MUST: Use array syntax combining `appStyles` with component-specific styles  
MUST NOT: Use inline styles (`style={{ margin: 10 }}`)  
MUST NOT: Hardcode design values anywhere in the codebase  
NEVER: Mix inline styles with design tokens  

```typescript
// ✅ CORRECT - Array syntax combination
import { appStyles } from '@core/styles';

<View style={[appStyles.flexRow, appStyles.itemsCenter, styles.customContainer]}>
  <Text>Content</Text>
</View>

// ❌ WRONG - Inline styles
<View style={{ flexDirection: 'row', alignItems: 'center', margin: 10 }}>
  <Text>Content</Text>
</View>

// ❌ WRONG - Hardcoded values
const styles = StyleSheet.create({
  container: {
    padding: 16, // ❌ Hardcoded
    backgroundColor: '#FFFFFF', // ❌ Hardcoded
  }
});
```

### ABSOLUTE 300-LINE CODE SPLITTING RULE (CRITICAL)

**No single file (Component, Screen, Container, or Hook) is allowed to exceed 300 lines of code. This is an absolute hard limit with ZERO exceptions.**

#### FILE SIZE LIMITS:
- **Screens**: MUST be < 300 lines
- **Feature Hooks**: MUST be < 300 lines  
- **Components**: MUST be < 300 lines
- **Containers**: MUST be < 300 lines
- **Any other file**: MUST be < 300 lines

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

### ENFORCEMENT PROTOCOL

**VIOLATIONS WILL BE REJECTED DURING CODE REVIEW:**
- ❌ Surface components without `mode="flat"`
- ❌ Direct imports from `react-native-flash-message`  
- ❌ Inline styles or hardcoded design values
- ❌ Files exceeding 300 lines
- ❌ Mixed UI and business logic in single files

**RULE OF THUMB**: If you find yourself writing code that violates any of these rules, STOP immediately and refactor to comply before proceeding.