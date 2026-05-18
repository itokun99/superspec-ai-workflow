---
name: react-native-paper-skill
description: React Native Paper v5 component patterns and best practices. Use when working with Material Design 3 components, theming, or Paper UI library in React Native apps.
---

# React Native Paper Skill

Comprehensive guide for React Native Paper v5 - Material Design 3 components for React Native. Use this skill when working with Paper components, theming, or UI patterns.

## When to Use This Skill

Trigger this skill when:
- Using React Native Paper components
- Setting up theming
- Working with Material Design 3
- Creating UI components with Paper
- Customizing Paper components

## Core Components

### TextInput

```typescript
import { TextInput } from 'react-native-paper';

// Basic
<TextInput label="Email" value={email} onChangeText={setEmail} />

// With error
<TextInput
  label="Password"
  value={password}
  onChangeText={setPassword}
  secureTextEntry
  error={!!errors.password}
  mode="outlined"
/>

// With icon
<TextInput
  label="Search"
  value={search}
  onChangeText={setSearch}
  left={<TextInput.Icon icon="magnify" />}
  right={<TextInput.Icon icon="close" onPress={() => setSearch('')} />}
/>
```

**Modes:** `outlined` (recommended), `flat`, `filled`

### Button

```typescript
import { Button } from 'react-native-paper';

// Contained (primary action)
<Button mode="contained" onPress={handlePress}>
  Submit
</Button>

// Outlined (secondary action)
<Button mode="outlined" onPress={handleCancel}>
  Cancel
</Button>

// Text only
<Button mode="text" onPress={handleSkip}>
  Skip
</Button>

// With loading
<Button mode="contained" onPress={handleSubmit} loading={isLoading}>
  Submit
</Button>

// Disabled state
<Button mode="contained" onPress={handlePress} disabled={!canSubmit}>
  Submit
</Button>

// With icon
<Button mode="contained" onPress={handlePress} icon="check">
  Confirm
</Button>
```

**Mode variants:**
- `contained` - Primary action (filled)
- `outlined` - Secondary action (outline)
- `text` - Tertiary action (text only)

### Surface

```typescript
import { Surface } from 'react-native-paper';

// CRITICAL: Always use mode="flat"
<Surface elevation={2} mode="flat" style={styles.surface}>
  <Text>Content</Text>
</Surface>

// Elevation levels
<Surface elevation={0} mode="flat">...</Surface>  // Transparent
<Surface elevation={1} mode="flat">...</Surface>  // Subtle
<Surface elevation={2} mode="flat">...</Surface>  // Default card
<Surface elevation={3} mode="flat">...</Surface>  // Raised
<Surface elevation={4} mode="flat">...</Surface>  // Primary card
<Surface elevation={5} mode="flat">...</Surface>  // Highest
```

### Chip

```typescript
import { Chip } from 'react-native-paper';

// Basic
<Chip onPress={handlePress}>Filter</Chip>

// Selected state
<Chip selected={isSelected} onPress={handleSelect}>
  Option
</Chip>

// With icon
<Chip icon="close" onPress={handleClose}>
  Removable
</Chip>

// Chip group
<Chip.ChipGroup>
  <Chip onPress={() => setFilter('all')}>All</Chip>
  <Chip onPress={() => setFilter('active')}>Active</Chip>
  <Chip onPress={() => setFilter('completed')}>Completed</Chip>
</Chip.ChipGroup>
```

### Avatar

```typescript
import { Avatar } from 'react-native-paper';

// Image avatar
<Avatar.Image size={48} source={{ uri: photoUrl }} />

// Text avatar
<Avatar.Text size={40} label="JS" />

// Icon avatar
<Avatar.Icon size={40} icon="account" />
```

### Badge

```typescript
import { Badge } from 'react-native-paper';

// Absolute badge
<View>
  <Icon icon="bell" />
  <Badge size={8} style={styles.badge} />
</View>
```

### List

```typescript
import { List } from 'react-native-paper';

// List item
<List.Item
  title="List Title"
  description="Description text"
  left={props => <List.Icon {...props} icon="folder" />}
  right={props => <List.Icon {...props} icon="chevron-right" />}
  onPress={handlePress}
/>

// List with icon
<List.Item
  title="Title"
  left={() => <List.Icon icon="account" />}
/>
```

### Divider

```typescript
import { Divider } from 'react-native-paper';

<Divider />
<Divider style={styles.divider} />
```

### Icon

```typescript
import { Icon } from 'react-native-paper';

<Icon source="home" size={24} />
<Icon source="magnify" color={colors.primary} />
```

### HelperText

```typescript
import { HelperText } from 'react-native-paper';

<View>
  <TextInput value={value} onChangeText={setValue} />
  <HelperText type="error" visible={!!error}>
    {error}
  </HelperText>
</View>
```

## Theming

### App Theme Setup

```typescript
// academyhub-mobile/src/core/libs/app-theme/index.ts
import { MD3LightTheme, configureFonts } from 'react-native-paper';

const fontConfig = {
  displayLarge: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  displayMedium: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  displaySmall: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  headlineLarge: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  headlineMedium: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  headlineSmall: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  titleLarge: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
  titleMedium: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
  titleSmall: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
  bodyLarge: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  bodyMedium: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  bodySmall: { fontFamily: 'Poppins-Regular', fontWeight: '400' },
  labelLarge: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
  labelMedium: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
  labelSmall: { fontFamily: 'Poppins-Medium', fontWeight: '500' },
};

export const theme = {
  ...MD3LightTheme,
  fonts: configureFonts({ config: fontConfig }),
  colors: {
    ...MD3LightTheme.colors,
    primary: '#0481cf',
    primaryContainer: '#cce5ff',
    secondary: '#50606e',
    secondaryContainer: '#d3e5f5',
    error: '#ba1a1a',
    errorContainer: '#ffdad6',
    background: '#fcfcff',
    surface: '#fcfcff',
    surfaceVariant: '#dde3ea',
    outline: '#72787e',
    // ...
  },
};
```

### Using Theme in Components

```typescript
import { useTheme } from 'react-native-paper';

const MyComponent = () => {
  const theme = useTheme();

  return (
    <View style={{ backgroundColor: theme.colors.primaryContainer }}>
      <Text style={{ color: theme.colors.onPrimaryContainer }}>
        Themed content
      </Text>
    </View>
  );
};
```

## Typography Variants

```typescript
import { Text } from 'react-native-paper';

// All typography variants
<Text variant="displayLarge">Display Large</Text>
<Text variant="displayMedium">Display Medium</Text>
<Text variant="displaySmall">Display Small</Text>
<Text variant="headlineLarge">Headline Large</Text>
<Text variant="headlineMedium">Headline Medium</Text>
<Text variant="headlineSmall">Headline Small</Text>
<Text variant="titleLarge">Title Large</Text>
<Text variant="titleMedium">Title Medium</Text>
<Text variant="titleSmall">Title Small</Text>
<Text variant="bodyLarge">Body Large</Text>
<Text variant="bodyMedium">Body Medium</Text>
<Text variant="bodySmall">Body Small</Text>
<Text variant="labelLarge">Label Large</Text>
<Text variant="labelMedium">Label Medium</Text>
<Text variant="labelSmall">Label Small</Text>
```

## Common Patterns

### Form Field with Error

```typescript
<View>
  <TextInput
    label="Email"
    value={email}
    onChangeText={setEmail}
    error={!!emailError}
    mode="outlined"
  />
  <HelperText type="error" visible={!!emailError}>
    {emailError}
  </HelperText>
</View>
```

### Card with Press

```typescript
import { Surface, TouchableRipple } from 'react-native-paper';

<Surface elevation={2} mode="flat" style={styles.cardSurface}>
  <TouchableRipple borderless onPress={handlePress} style={styles.touchable}>
    <View style={styles.content}>
      <Text variant="titleMedium">{title}</Text>
      <Text variant="bodySmall">{description}</Text>
    </View>
  </TouchableRipple>
</Surface>
```

### Icon Button

```typescript
import { IconButton } from 'react-native-paper';

<IconButton icon="pencil" onPress={handleEdit} />
<IconButton icon="delete" iconColor={colors.error} onPress={handleDelete} />
```

### FAB (Floating Action Button)

```typescript
import { FAB } from 'react-native-paper';

<FAB
  icon="plus"
  onPress={handleAdd}
  style={styles.fab}
/>
```

### Progress Indicator

```typescript
import { ActivityIndicator, ProgressBar } from 'react-native-paper';

// Indeterminate
<ActivityIndicator animating size="large" />

// Determinate
<ProgressBar progress={0.5} />

// With color
<ProgressBar progress={0.7} color={colors.primary} />
```

### Snackbar

```typescript
import { Snackbar } from 'react-native-paper';

const [snackbarVisible, setSnackbarVisible] = useState(false);

<Snackbar
  visible={snackbarVisible}
  onDismiss={() => setSnackbarVisible(false)}
  duration={3000}
  action={{
    label: 'Undo',
    onPress: handleUndo,
  }}
>
  Message text here
</Snackbar>
```

### Dialog/Modal

```typescript
import { Dialog, Portal, Button } from 'react-native-paper';

const [dialogVisible, setDialogVisible] = useState(false);

<Portal>
  <Dialog visible={dialogVisible} onDismiss={() => setDialogVisible(false)}>
    <Dialog.Title>Confirm</Dialog.Title>
    <Dialog.Content>
      <Text variant="bodyMedium">Are you sure?</Text>
    </Dialog.Content>
    <Dialog.Actions>
      <Button onPress={() => setDialogVisible(false)}>Cancel</Button>
      <Button onPress={handleConfirm}>Confirm</Button>
    </Dialog.Actions>
  </Dialog>
</Portal>
```

### Segmented Buttons

```typescript
import { SegmentedButtons } from 'react-native-paper';

const [value, setValue] = useState('');

<SegmentedButtons
  value={value}
  onValueChange={setValue}
  buttons={[
    { value: 'left', label: 'Left' },
    { value: 'right', label: 'Right' },
  ]}
/>
```

## MD3 Color System

```typescript
// Primary colors
colors.primary           // Main brand color
colors.onPrimary        // Text on primary
colors.primaryContainer  // Light primary background
colors.onPrimaryContainer // Text on primary container

// Secondary colors
colors.secondary
colors.onSecondary
colors.secondaryContainer
colors.onSecondaryContainer

// Tertiary colors
colors.tertiary
colors.onTertiary
colors.tertiaryContainer
colors.onTertiaryContainer

// Error colors
colors.error
colors.onError
colors.errorContainer
colors.onErrorContainer

// Surface colors
colors.background
colors.surface
colors.surfaceVariant
colors.onSurface
colors.onSurfaceVariant
colors.outline

// Elevation colors
colors.elevation.level0  // Transparent
colors.elevation.level1 // Lightest
colors.elevation.level2
colors.elevation.level3
colors.elevation.level4
colors.elevation.level5 // Darkest
```

## Common Mistakes

### ❌ WRONG

```typescript
// Missing mode on Surface
<Surface elevation={2}>
  <Text>Content</Text>
</Surface>

// Using wrong mode
<Surface elevation={2} mode="elevated">
  <Text>Content</Text>
</Surface>

// Using deprecated TextInput mode
<TextInput mode="fullWidth" />

// Wrong variant
<Text variant="h1">Title</Text>

// Button without mode
<Button onPress={handlePress}>Text</Button>
```

### ✅ CORRECT

```typescript
// Correct Surface with mode="flat"
<Surface elevation={2} mode="flat" style={styles.surface}>
  <Text>Content</Text>
</Surface>

// Correct TextInput with mode="outlined"
<TextInput label="Email" mode="outlined" />

// Correct variant
<Text variant="headlineMedium">Title</Text>

// Button with mode
<Button mode="contained" onPress={handlePress}>Submit</Button>
```

## Import Checklist

```typescript
// Core components
import { TextInput, Button, Surface, Text } from 'react-native-paper';

// Additional components
import { Chip, Avatar, List, Divider, Icon } from 'react-native-paper';
import { IconButton, FAB, HelperText } from 'react-native-paper';
import { ActivityIndicator, ProgressBar } from 'react-native-paper';
import { Snackbar, Portal, Dialog } from 'react-native-paper';
import { SegmentedButtons } from 'react-native-paper';

// Theming
import { useTheme } from 'react-native-paper';
```

## References

- React Native Paper Docs: https://callstack.github.io/react-native-paper/
- Material Design 3: https://m3.material.io/
- AcademyHub theme: `academyhub-mobile/src/core/libs/app-theme/`