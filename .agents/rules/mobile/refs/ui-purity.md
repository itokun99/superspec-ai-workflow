## 🔥 DIRECTIVE 2: IRONCLAD UI PURITY & ELEVATED MD3 DICTATORSHIP

### ZERO TOLERANCE FOR INLINE STYLES

**NEVER use inline styles** - they create new objects every render and destroy performance. **ALL styling MUST use design tokens**.

MUST: Use `@core/styles` tokens for all styling (colors, spacing, fontSizes, borderRadius)  
MUST: Never hardcode values like `style={{ margin: 10 }}` or `backgroundColor: '#FFFFFF'`  
MUST NOT: Use inline styles for any reason, including edge cases  
NEVER: Hardcode design values anywhere in the codebase  

### ✅ CORRECT PATTERN EXAMPLE

```typescript
// ✅ CORRECT - Using design tokens exclusively
import { colors, spacing, fontSizes, borderRadius } from '@core/styles';

const styles = StyleSheet.create({
  container: {
    padding: spacing.md,        // ✅ Design token
    backgroundColor: colors.surface, // ✅ Design token
    fontSize: fontSizes.md,    // ✅ Design token
    borderRadius: borderRadius.md, // ✅ Design token
  },
  item: {
    marginHorizontal: spacing.md, // ✅ Design token
    gap: spacing.sm,           // ✅ Design token for flex spacing
  }
});

// ✅ CORRECT - Component using design tokens
<View style={[styles.container, appStyles.flexRow]}>
  <Text variant="bodyMedium" style={{ color: colors.onSurface }}>
    Content here
  </Text>
</View>
```

### ❌ INCORRECT PATTERN EXAMPLE

```typescript
// ❌ WRONG - Inline styles and hardcoded values
const BadComponent = () => {
  return (
    <View style={{ 
      padding: 16,              // ❌ Hardcoded value
      backgroundColor: '#FFFFFF', // ❌ Hardcoded color
      fontSize: 14,             // ❌ Hardcoded font size
      borderRadius: 8           // ❌ Hardcoded border radius
    }}>
      <Text style={{ color: '#000000' }}> // ❌ Inline style
        Content here
      </Text>
    </View>
  );
};

// ❌ WRONG - Even in global components
const GlobalComponent = () => {
  return (
    <View style={{ backgroundColor: '#E3F2FD' }}> // ❌ Hardcoded color in global component
      <Text style={{ color: '#1976D2' }}> // ❌ Hardcoded color
        Status text
      </Text>
    </View>
  );
};
```

### ELEVATED MD3 DESIGN SYSTEM (MANDATORY)

This project follows **MD3 elevated design**. All containers MUST use proper elevation patterns.

#### Surface + TouchableRipple Pattern (CRITICAL)

```typescript
// ✅ CORRECT - Elevated list item with proper pattern
<Surface elevation={1} mode="flat" style={styles.itemSurface}>
  <TouchableRipple borderless onPress={handlePress} style={styles.touchable}>
    <View style={styles.content}>
      {/* List item content */}
    </View>
  </TouchableRipple>
</Surface>

// Styles:
itemSurface: {
  borderRadius: borderRadius.md,
  overflow: 'hidden', // Ensures elevation border radius works properly
  marginBottom: spacing.xs,
}
```

#### StandardCard Pattern (elevation=4)

```typescript
// ✅ CORRECT - Always use StandardCard for primary content containers
import { StandardCard } from '@features/_global/components/StandardCard';

<StandardCard 
  title="Section Title" 
  subtitle="Description" 
  elevation={4} // Default elevation for primary content
>
  {children}
</StandardCard>
```

#### StandardListItem Pattern (elevation=1)

```typescript
// ✅ CORRECT - Always use StandardListItem for list entries
import { StandardListItem } from '@features/_global/components/StandardListItem';

<StandardListItem 
  title={item.title}
  subtitle={item.subtitle}
  elevation={1} // Default elevation for list items
  onPress={handlePress}
/>
```

### IMAGE LOADING ENFORCEMENT (CRITICAL)

**ALWAYS use the global `@features/_global/components/Image` wrapper for all image components. NEVER use `Image` from react-native directly or raw `NitroImage` from `react-native-nitro-image`.**

```typescript
// ✅ CORRECT - Use global Image wrapper
import { Image } from '@features/_global/components/image';

// For simple image display
<Image 
  source={{ uri: 'https://example.com/image.jpg' }}
  style={{ width: 200, height: 200 }}
  resizeMode="cover"
/>;

// With optional props
<Image 
  source={{ uri: 'https://example.com/image.jpg' }}
  blurhash="LEHV6nWB2yk8pyo0adR*.7kCMdnj"
  style={{ width: 200, height: 200 }}
  resizeMode="cover"
  onError={(message) => console.log('Image failed to load:', message)}
/>;
```

### INPUT COMPONENTS ENFORCEMENT (CRITICAL)

**ALWAYS use the global input components for consistent UI patterns and proper accessibility.**

#### Camera & Gallery Input
**ALWAYS use `@features/_global/components/input-camera` for camera/gallery functionality.**

```typescript
// ✅ CORRECT - Use global InputCamera component
import { InputCamera } from '@features/_global/components/input-camera';

<InputCamera
  value={proofUri}
  onChange={setProofUri}
  label="Bukti Pembayaran"
  placeholder="Unggah bukti pembayaran"
  error={!proofUri}
/>
```

#### Radio Selection Bottom Sheet
**ALWAYS use `@features/_global/components/input-select-radio-bottom-sheet` for radio button selections with bottom sheet.**

```typescript
// ✅ CORRECT - Use global InputSelectRadioBottomSheet component
import { InputSelectRadioBottomSheet, type RadioOption } from '@features/_global/components/input-select-radio-bottom-sheet';

const paymentOptions: RadioOption[] = [
  { title: 'Transfer Bank', value: 'bank_transfer' },
  { title: 'E-Wallet', value: 'ewallet' },
  { title: 'Cash', value: 'cash' },
];

<InputSelectRadioBottomSheet
  label="Metode Pembayaran"
  placeholder="Pilih metode pembayaran"
  value={selectedPaymentMethod}
  options={paymentOptions}
  onChange={setSelectedPaymentMethod}
  error={!selectedPaymentMethod}
/>
```

### LAYOUT COMPONENTS ENFORCEMENT (CRITICAL)

**ALWAYS use the global layout components for consistent screen structure and proper keyboard handling.**

#### Form Layout
**ALWAYS use `@features/_global/components/form-layout` for forms that require keyboard-aware scrolling and footer actions.**

```typescript
// ✅ CORRECT - Use global FormLayout component
import { FormLayout } from '@features/_global/components/form-layout';

<FormLayout
  title="Form Pembayaran"
  showBackButton
  footer={{
    mode: 'single',
    label: 'Lanjutkan',
    onPress: handleSubmit,
    loading: isSubmitting,
    disabled: !canSubmit,
  }}
>
  {/* Form content here */}
  <View style={styles.content}>
    <InputSelectRadioBottomSheet {...paymentProps} />
    <InputCamera {...cameraProps} />
  </View>
</FormLayout>
```

#### Base Layout
**ALWAYS use `@features/_global/components/base-layout` for basic screen structure with header and safe area handling.**

```typescript
// ✅ CORRECT - Use global BaseLayout component
import { BaseLayout } from '@features/_global/components/base-layout';

<BaseLayout
  title="Detail Pembayaran"
  showBackButton
  subHeaderActions={<Icon icon="dots-vertical" />}
>
  {/* Screen content here */}
  <View style={styles.content}>
    <Text variant="bodyMedium">Detail pembayaran</Text>
  </View>
</BaseLayout>
```

### WEBVIEW LOADING ENFORCEMENT (CRITICAL)

**ALWAYS use the global `@features/_global/components/webview` component for all WebView functionality. NEVER use `WebView` from `react-native-webview` directly.**

```typescript
// ✅ CORRECT - Use global WebView component
import { WebView } from '@features/_global/components/webview';

// For external URLs
<WebView
  source={{ uri: 'https://example.com' }}
  useCase="external-url"
  style={{ flex: 1 }}
/>;

// For payment checkout flows
<WebView
  source={{ uri: 'https://payment-gateway.com/checkout' }}
  useCase="payment-checkout"
  onMessage={(event) => {
    // Handle payment completion messages
    console.log(event.nativeEvent.data);
  }}
  style={{ flex: 1 }}
/>;
```

### WEBVIEW USE CASE CONFIGURATION

The global WebView component supports three use cases with appropriate security configurations:

- **`external-url`** - General web content with restricted security (cookies disabled, JavaScript enabled)
- **`payment-checkout`** - Payment flows with permissive settings (cookies enabled, custom user agents)
- **`custom`** - Fully customizable configuration for special requirements

### SECURITY BEST PRACTICES

- **✅ Always specify `useCase`** - Default is `external-url` but explicit is better
- **✅ Handle errors properly** - Use `onError` prop for error handling
- **✅ Handle messages** - Use `onMessage` for communication with web content
- **✅ Enable loading indicators** - Set `showLoadingIndicator={true}` (default)
- **✅ Use proper accessibility** - Set `accessibilityLabel` for screen readers

### VIOLATION EXAMPLES
- ❌ Direct `WebView` import from `react-native-webview`
- ❌ Using raw WebView without security configuration
- ❌ Not handling loading states
- ❌ Not handling error states
- ❌ Hardcoded URLs without proper origin restrictions

### TYPOGRAPHY & SPACING RULES (COMPACT LAYOUT)

This project uses a **compact, information-dense layout**. Large padding/margins and oversized text break the layout and waste screen space.

#### Screen Edge Padding (STRICT)
- **Left and right screen edge margin is ALWAYS `spacing.md` (24px)**
- **Never wider than 24px**

```typescript
// ✅ CORRECT — screen-level horizontal padding
scrollContent: {
  paddingHorizontal: spacing.md,   // 24px — standard screen edge
}

// ✅ CORRECT — section container edge margin
section: {
  marginHorizontal: spacing.md,    // 24px — aligns with screen edge
}
```

#### Form Field Spacing (CRITICAL)
- **ALWAYS use `gap: spacing.sm` (16px) between form fields inside a section**

```typescript
// ✅ CORRECT — comfortable gap between fields
section: {
  backgroundColor: colors.surface,
  borderRadius: borderRadius.md,
  paddingHorizontal: spacing.sm,
  paddingVertical: spacing.sm,
  gap: spacing.sm,   // 16px between each field — comfortable breathing room
},
```

### GLOBAL COMPONENTS DESIGN TOKEN REQUIREMENT

**Even global components MUST use design tokens** - hardcoded colors are forbidden everywhere.

MUST: Global components use `@core/styles` for all design values  
MUST NOT: Hardcode colors like `#E3F2FD` or `#1976D2` in any component  
MUST: Status colors and variant colors come from design token system  
NEVER: Make exceptions for global components - they set the example for the entire codebase  

### SURFACE MODE REQUIREMENT (MANDATORY)

**ALL `<Surface>` components from `react-native-paper` MUST explicitly set `mode="flat"` regardless of elevation value.**

This is a non-negotiable requirement that applies universally across the entire codebase.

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
```

### VIOLATION EXAMPLES
- ❌ Any inline styles (`style={{ margin: 10 }}`)
- ❌ Hardcoded colors (`backgroundColor: '#FFFFFF'`)
- ❌ Hardcoded spacing values (`padding: 16`)
- ❌ Hardcoded font sizes (`fontSize: 14`)
- ❌ Raw `Image` from react-native
- ❌ Flat design without proper elevation
- ❌ Global components with hardcoded colors
- ❌ Surface components without `mode="flat"`

**RULE OF THUMB**: If you're tempted to use an inline style, hardcoded value, or omit the `mode="flat"` prop, STOP and follow the proper patterns immediately.