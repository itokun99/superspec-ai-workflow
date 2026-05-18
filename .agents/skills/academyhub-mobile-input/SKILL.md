---
name: academyhub-mobile-input
description: Input component patterns for AcademyHub React Native mobile app. Use when creating forms, input fields, camera uploads, radio selections, or any data entry UI in academyhub-mobile/.
---

# AcademyHub Mobile Input Skill

Input component patterns for the AcademyHub React Native mobile app. This skill provides patterns for forms, input fields, camera uploads, radio selections, and data entry UI.

## When to Use This Skill

Trigger this skill when:
- Creating form screens
- Adding input fields
- Implementing camera/gallery uploads
- Building radio button selections
- Working with any data entry UI

## Layout Components

### FormLayout (MANDATORY for Forms)

```typescript
import { FormLayout } from '@features/_global/components/form-layout';

// Single button form
<FormLayout
  title="Form Title"
  showBackButton
  footer={{
    mode: 'single',
    label: 'Submit',
    onPress: handleSubmit,
    loading: isSubmitting,
    disabled: !canSubmit,
  }}
>
  {children}
</FormLayout>

// Dual button form
<FormLayout
  title="Form Title"
  showBackButton
  footer={{
    mode: 'dual',
    primary: { label: 'Save', onPress: handleSave },
    secondary: { label: 'Cancel', onPress: handleCancel },
  }}
>
  {children}
</FormLayout>
```

**Props:**
- `title` - Screen title
- `showBackButton` - Show back navigation
- `subHeaderActions` - Custom header actions (e.g., `<Icon icon="dots-vertical" />`)
- `children` - Form content
- `footer` - CTA button configuration

### BaseLayout (Basic Screen Structure)

```typescript
import { BaseLayout } from '@features/_global/components/base-layout';

<BaseLayout
  title="Screen Title"
  showBackButton
  subHeaderActions={<Icon icon="dots-vertical" />}
>
  {children}
</BaseLayout>
```

## Input Components

### InputCamera (Camera/Gallery Upload)

```typescript
import { InputCamera } from '@features/_global/components/input-camera';

<InputCamera
  value={proofUri}
  onChange={setProofUri}
  label="Bukti Pembayaran"
  placeholder="Unggah bukti pembayaran"
  error={!proofUri}
/>
```

**Features:**
- Opens camera or gallery picker
- Shows image preview
- Returns file path via `onChange`
- Automatically handles file URI creation

### InputSelectRadioBottomSheet (Radio Selection)

```typescript
import { InputSelectRadioBottomSheet, type RadioOption } from '@features/_global/components/input-select-radio-bottom-sheet';

// Define options
const paymentOptions: RadioOption[] = [
  { title: 'Transfer Bank', value: 'bank_transfer', description: 'Via ATM' },
  { title: 'E-Wallet', value: 'ewallet' },
  { title: 'Cash', value: 'cash' },
];

// Use with ref for programmatic control
const bottomSheetRef = useRef<InputSelectRadioBottomSheetRef>(null);

<InputSelectRadioBottomSheet
  ref={bottomSheetRef}
  label="Metode Pembayaran"
  placeholder="Pilih metode pembayaran"
  value={selectedPaymentMethod}
  options={paymentOptions}
  onChange={setSelectedPaymentMethod}
  error={!selectedPaymentMethod}
/>

// Programmatic control
<Button onPress={() => bottomSheetRef.current?.open()}>Open</Button>
```

**Types:**
```typescript
interface RadioOption {
  title: string;
  description?: string;
  value: string;
}

interface InputSelectRadioBottomSheetRef {
  open: () => void;
  close: () => void;
}
```

### InputSelect (Multi/Single Select)

```typescript
import { InputSelect } from '@features/_global/components/input-select';

<InputSelect
  label="Kategori"
  placeholder="Pilih kategori"
  options={categoryOptions}
  values={selectedValues}
  onChange={setSelectedValues}
  multiSelect
/>
```

## Form Patterns

### Complete Form Example

```typescript
import { FormLayout } from '@features/_global/components/form-layout';
import { InputCamera } from '@features/_global/components/input-camera';
import { InputSelectRadioBottomSheet, type RadioOption } from '@features/_global/components/input-select-radio-bottom-sheet';
import { useTranslation } from 'react-i18next';
import { colors, spacing } from '@core/styles';

const paymentOptions: RadioOption[] = [
  { title: 'Transfer Bank', value: 'bank_transfer' },
  { title: 'E-Wallet', value: 'ewallet' },
  { title: 'Cash', value: 'cash' },
];

export const PaymentForm = () => {
  const { t } = useTranslation();
  const [method, setMethod] = useState('');
  const [proofUri, setProofUri] = useState('');

  const canSubmit = method && proofUri;

  return (
    <FormLayout
      title={t('payment.title', 'Pembayaran')}
      showBackButton
      footer={{
        mode: 'single',
        label: t('common.submit', 'Kirim'),
        onPress: handleSubmit,
        disabled: !canSubmit,
        loading: isSubmitting,
      }}
    >
      <View style={styles.formSection}>
        <InputSelectRadioBottomSheet
          label={t('payment.method', 'Metode Pembayaran')}
          placeholder={t('common.selectOption', 'Pilih opsi')}
          value={method}
          options={paymentOptions}
          onChange={setMethod}
          error={!method}
        />

        <InputCamera
          label={t('payment.proof', 'Bukti Pembayaran')}
          value={proofUri}
          onChange={setProofUri}
          error={!proofUri}
        />
      </View>
    </FormLayout>
  );
};

const styles = StyleSheet.create({
  formSection: {
    gap: spacing.sm,  // 16px between fields
  },
});
```

## Common Patterns

### Error State Handling

```typescript
// All input components accept error prop
<InputSelectRadioBottomSheet
  label="Field Label"
  value={value}
  onChange={setValue}
  error={!value}  // Shows error state when true
/>

// To show error message, wrap with HelperText
import { HelperText } from 'react-native-paper';

<View>
  <InputSelectRadioBottomSheet {...inputProps} error={!!error} />
  {error && <HelperText type="error">{errorMessage}</HelperText>}
</View>
```

### Disabled State

```typescript
<InputSelectRadioBottomSheet
  label="Field Label"
  value={value}
  onChange={setValue}
  disabled={isLoading}  // Disables interaction
/>
```

## Design Token Usage

All inputs use design tokens for styling:

```typescript
import { colors, spacing, borderRadius } from '@core/styles';

// Inside components
const styles = StyleSheet.create({
  section: {
    gap: spacing.sm,           // 16px between fields
    paddingHorizontal: spacing.md, // 24px edge padding
  },
  errorText: {
    color: colors.error,
    fontSize: fontSizes.sm,
  },
});
```

## Import Checklist

Before creating any form or input:

```typescript
// Layout
import { FormLayout } from '@features/_global/components/form-layout';
import { BaseLayout } from '@features/_global/components/base-layout';

// Inputs
import { InputCamera } from '@features/_global/components/input-camera';
import { InputSelectRadioBottomSheet, type RadioOption } from '@features/_global/components/input-select-radio-bottom-sheet';
import { InputSelect } from '@features/_global/components/input-select';

// Utilities
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';
import { colors, spacing } from '@core/styles';
```

## Common Mistakes

### ❌ WRONG

```typescript
// Direct TextInput without wrapper
<TextInput label="Name" value={name} onChangeText={setName} />

// Hardcoded styling
<View style={{ padding: 16, gap: 16 }}>

// No error handling
<InputCamera onChange={setProof} />

// Forgotten i18n
<Text>Name</Text>
```

### ✅ CORRECT

```typescript
// Using proper wrapper
import { InputCamera } from '@features/_global/components/input-camera';
<InputCamera value={proofUri} onChange={setProofUri} label="Bukti" />

// Design tokens
<View style={{ padding: spacing.sm, gap: spacing.sm }}>

// With error handling
<InputCamera
  value={proofUri}
  onChange={setProofUri}
  error={!proofUri}
  label="Bukti Pembayaran"
/>

// With i18n
<Text variant="bodyMedium">{t('form.name', 'Nama')}</Text>
```

## References

- Input components: `academyhub-mobile/src/features/_global/components/input-*.tsx`
- Form layout: `academyhub-mobile/src/features/_global/components/form-layout.tsx`
- Base layout: `academyhub-mobile/src/features/_global/components/base-layout.tsx`
- UI Purity rules: `.agents/rules/mobile/refs/ui-purity.md`
- Styling skill: `.agents/skills/academyhub-mobile-styling/SKILL.md`