---
name: academyhub-mobile-styling
description: Comprehensive styling enforcement for AcademyHub React Native mobile app. Enforces design tokens, elevated MD3 patterns, and zero hardcoded values. Use when building UI components, screens, or any visual elements in academyhub-mobile/.
---

# AcademyHub Mobile Styling Skill

Comprehensive styling enforcement for the AcademyHub React Native mobile app. This skill ensures all UI code follows the strict design token system and elevated Material Design 3 patterns.

## When to Use This Skill

Trigger this skill when:
- Building new UI components or screens
- Fixing styling issues
- Creating form layouts
- Working with any visual elements in `academyhub-mobile/`
- User mentions "desain berantakan" (messy design) or styling problems

## Design Token System

All styling MUST use design tokens from `@core/styles`. **Never hardcode any value.**

### Import Design Tokens

```typescript
import { colors, spacing, fontSizes, borderRadius, appStyles } from '@core/styles';
```

### Available Tokens

**Colors** (`@core/styles/colors.ts`):
```typescript
colors.primary        // #0481cf
colors.onPrimary      // #ffffff
colors.primaryContainer
colors.onPrimaryContainer
colors.secondary
colors.secondaryContainer
colors.error
colors.success        // #4caf50
colors.warning        // #FBC02D
colors.background
colors.surface
colors.onSurface
colors.surfaceVariant
colors.outline
colors.elevation      // { level0-5 }
```

**Spacing** (`@core/styles/spacing.ts`):
```typescript
spacing.xxs  // 4
spacing.xs   // 8
spacing.sm   // 16
spacing.md   // 24
spacing.lg   // 32
spacing.xl   // 48
spacing.xxl  // 64
spacing.bottomTab  // 80
```

**Border Radius** (`@core/styles/spacing.ts`):
```typescript
borderRadius.xxs  // 2
borderRadius.xs   // 4
borderRadius.sm   // 8
borderRadius.md   // 16
borderRadius.lg   // 24
borderRadius.xl   // 32
borderRadius.xxl  // 48
```

**Typography** (`@core/styles/typography.ts`):
```typescript
fontSizes.xs    // 12
fontSizes.sm    // 14
fontSizes.md    // 16
fontSizes.lg    // 18
fontSizes.xl    // 20
fontSizes.xxl   // 24
fontSizes.xxxl  // 32

fontFamilies.regular   // Poppins-Regular
fontFamilies.medium    // Poppins-Medium
fontFamilies.bold      // Poppins-Bold

fontWeights.light    // '300'
fontWeights.regular  // '400'
fontWeights.medium   // '500'
fontWeights.bold     // '700'
```

## Elevated MD3 Pattern (MANDATORY)

All UI containers MUST follow the elevated Surface + TouchableRipple pattern.

### List Item Pattern (elevation=1)

```typescript
import { Surface, TouchableRipple } from 'react-native-paper';
import { View } from 'react-native';
import { colors, spacing, borderRadius } from '@core/styles';

const styles = StyleSheet.create({
  itemSurface: {
    borderRadius: borderRadius.md,
    overflow: 'hidden',
    marginBottom: spacing.xs,
  },
  touchable: {
    // TouchableRipple must have borderless and style
  },
  content: {
    padding: spacing.sm,
  },
});

function ListItem({ title, onPress }: Props) {
  return (
    <Surface elevation={1} mode="flat" style={styles.itemSurface}>
      <TouchableRipple borderless onPress={onPress} style={styles.touchable}>
        <View style={styles.content}>
          <Text variant="bodyLarge">{title}</Text>
        </View>
      </TouchableRipple>
    </Surface>
  );
}
```

### Card Pattern (elevation=4)

```typescript
import { StandardCard } from '@features/_global/components/StandardCard';

<StandardCard
  title="Section Title"
  subtitle="Description"
  elevation={4}
>
  {children}
</StandardCard>
```

### CRITICAL Rules

1. **ALL Surface components MUST have `mode="flat"`**
2. **Use `borderless` on TouchableRipple**
3. **Use `overflow: 'hidden'` on Surface for border radius to work**
4. **Always import from `@core/styles`, NEVER hardcode values**

## Screen Layout Rules

### Screen Edge Padding

```typescript
// CORRECT - Screen edge padding is ALWAYS spacing.md (24px)
const styles = StyleSheet.create({
  container: {
    paddingHorizontal: spacing.md,  // 24px
  },
  section: {
    marginHorizontal: spacing.md,  // Aligns with screen edge
  },
});

// WRONG - Never hardcode screen padding
const wrongStyles = {
  paddingHorizontal: 16,  // ❌ HARDCODED
};
```

### Form Field Spacing

```typescript
// CORRECT - gap: spacing.sm (16px) between form fields
const styles = StyleSheet.create({
  formSection: {
    gap: spacing.sm,  // 16px between fields
  },
});
```

## Component Usage Rules

### Image Components (CRITICAL)

**ALWAYS use the global Image wrapper:**

```typescript
import { Image } from '@features/_global/components/image';

<Image
  source={{ uri: 'https://example.com/image.jpg' }}
  style={{ width: 200, height: 200 }}
  resizeMode="cover"
/>
```

**NEVER use:**
- `Image` from `react-native`
- `NitroImage` directly

### Layout Components (CRITICAL)

**Use global layout components:**

```typescript
import { FormLayout } from '@features/_global/components/form-layout';
import { BaseLayout } from '@features/_global/components/base-layout';
import { InputCamera } from '@features/_global/components/input-camera';
import { InputSelectRadioBottomSheet } from '@features/_global/components/input-select-radio-bottom-sheet';
```

### Standard Components

```typescript
import { StandardCard } from '@features/_global/components/StandardCard';
import { StandardListItem } from '@features/_global/components/StandardListItem';
```

## Common Mistakes to Avoid

### ❌ WRONG - Hardcoded values

```typescript
// ALL WRONG
<View style={{ padding: 16, backgroundColor: '#FFFFFF' }}>
<Text style={{ color: '#000000', fontSize: 14 }}>
<Surface elevation={1} style={{ borderRadius: 8 }}>
```

### ✅ CORRECT - Design tokens

```typescript
import { colors, spacing, borderRadius } from '@core/styles';

<View style={{ padding: spacing.sm, backgroundColor: colors.surface }}>
<Text style={{ color: colors.onSurface, fontSize: fontSizes.sm }}>
<Surface elevation={1} mode="flat" style={{ borderRadius: borderRadius.sm }}>
```

## Styling Checklist

Before completing any UI work, verify:

- [ ] All colors from `colors.*` token system
- [ ] All spacing from `spacing.*` token system
- [ ] All border radius from `borderRadius.*` token system
- [ ] All font sizes from `fontSizes.*` token system
- [ ] Surface components have `mode="flat"`
- [ ] TouchableRipple has `borderless` prop
- [ ] Images use global `@features/_global/components/image`
- [ ] Screen edge padding is `spacing.md`
- [ ] Form fields use `gap: spacing.sm`

## Quick Reference

| What | Token Source | Example |
|------|-------------|---------|
| Background | `colors.surface` | `backgroundColor: colors.surface` |
| Text Color | `colors.onSurface` | `color: colors.onSurface` |
| Primary | `colors.primary` | `backgroundColor: colors.primary` |
| Padding | `spacing.*` | `padding: spacing.md` |
| Gap | `spacing.*` | `gap: spacing.sm` |
| Border Radius | `borderRadius.*` | `borderRadius: borderRadius.md` |
| Font Size | `fontSizes.*` | `fontSize: fontSizes.md` |
| Screen Edge | `spacing.md` | `paddingHorizontal: spacing.md` |

## References

- Design tokens: `academyhub-mobile/src/core/styles/`
- UI Purity rules: `.agents/rules/mobile/refs/ui-purity.md`
- Frontend design skill: `.agents/skills/frontend-design/SKILL.md`
- Vercel RN skills: `.agents/skills/vercel-react-native-skills/AGENTS.md`