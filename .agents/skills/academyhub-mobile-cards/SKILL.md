---
name: academyhub-mobile-cards
description: Card component patterns for AcademyHub React Native mobile app. Use when creating cards, surfaces, content containers, or display components in academyhub-mobile/.
---

# AcademyHub Mobile Cards Skill

Card component patterns for the AcademyHub React Native mobile app. This skill provides patterns for cards, surfaces, and content containers.

## When to Use This Skill

Trigger this skill when:
- Creating card components
- Displaying grouped content
- Building content containers
- Creating clickable cards
- Working with Surface components

## Card Components

### StandardCard (Primary Content Container)

```typescript
import { StandardCard } from '@features/_global/components/StandardCard';

// Basic usage
<StandardCard
  title="Card Title"
  subtitle="Card subtitle"
>
  {children}
</StandardCard>

// With elevation
<StandardCard
  title="Important Card"
  elevation={4}
>
  {content}
</StandardCard>

// Clickable card
<StandardCard
  title="Clickable Card"
  onPress={handlePress}
>
  {children}
</StandardCard>

// Padding variants (from appStyles)
<StandardCard padding="padd">...</StandardCard>  // padding: spacing.sm
<StandardCard padding="pxsm">...</StandardCard> // paddingHorizontal: spacing.sm
```

**Props:**
- `title` - Card title (optional)
- `subtitle` - Card subtitle (optional)
- `children` - Card content
- `padding` - Padding variant (default: `'pxsm'`)
- `elevation` - Elevation level 0-5 (default: `4`)
- `onPress` - Click handler (makes card clickable)
- `disabled` - Disable click
- `testID` - Test identifier

### Surface Pattern (Manual)

```typescript
import { Surface } from 'react-native-paper';
import { TouchableRipple } from 'react-native-paper';
import { borderRadius, colors, spacing } from '@core/styles';

<Surface elevation={2} mode="flat" style={styles.surface}>
  <TouchableRipple borderless onPress={handlePress}>
    <View style={styles.content}>
      {children}
    </View>
  </TouchableRipple>
</Surface>
```

**CRITICAL Rules:**
1. ALL Surface components MUST have `mode="flat"`
2. Use `overflow: 'hidden'` on Surface for border radius to work
3. TouchableRipple MUST have `borderless` prop

## Card Styles

### List Item Card (elevation=1)

```typescript
const styles = StyleSheet.create({
  itemSurface: {
    borderRadius: borderRadius.md,
    overflow: 'hidden',
    marginBottom: spacing.xs,
  },
});
```

### Content Card (elevation=2-3)

```typescript
const styles = StyleSheet.create({
  contentCard: {
    borderRadius: borderRadius.md,
    overflow: 'hidden',
  },
});
```

### Primary Card (elevation=4)

```typescript
const styles = StyleSheet.create({
  primaryCard: {
    borderRadius: borderRadius.lg,
    overflow: 'hidden',
    backgroundColor: colors.surface,
  },
});
```

## Card Content Patterns

### Card with Header

```typescript
<StandardCard title="Section Title" subtitle="Optional description">
  <View style={styles.content}>
    <Text variant="bodyMedium">Card content here</Text>
  </View>
</StandardCard>
```

### Card with Actions

```typescript
<StandardCard>
  <View style={styles.header}>
    <Text variant="titleMedium">Card Title</Text>
  </View>
  <View style={styles.body}>
    <Text variant="bodyMedium">Content</Text>
  </View>
  <View style={styles.actions}>
    <Button mode="contained" onPress={handleAction}>Action</Button>
  </View>
</StandardCard>
```

### Dashboard Card

```typescript
import { Surface, Text } from 'react-native-paper';
import { appStyles, colors, spacing } from '@core/styles';

const DashboardCard = ({ title, value, icon }) => (
  <Surface elevation={2} mode="flat" style={styles.card}>
    <View style={styles.cardContent}>
      <Icon source={icon} size={24} color={colors.primary} />
      <Text variant="headlineSmall" style={styles.value}>{value}</Text>
      <Text variant="bodySmall" style={styles.label}>{title}</Text>
    </View>
  </Surface>
);
```

### Clickable List Card

```typescript
<StandardCard onPress={() => navigate(RouteNames.detail, { id: item.id })}>
  <View style={styles.cardRow}>
    <Avatar source={{ uri: item.photo }} size={48} />
    <View style={styles.cardInfo}>
      <Text variant="titleMedium">{item.name}</Text>
      <Text variant="bodySmall">{item.description}</Text>
    </View>
    <Icon source="chevron-right" size={24} />
  </View>
</StandardCard>
```

## Status Cards

### Info Card

```typescript
<Surface elevation={2} mode="flat" style={[styles.infoCard, { backgroundColor: colors.primaryContainer }]}>
  <Icon source="information" color={colors.primary} />
  <Text variant="bodyMedium" style={{ color: colors.onPrimaryContainer }}>
    Information message here
  </Text>
</Surface>
```

### Success Card

```typescript
<Surface elevation={2} mode="flat" style={[styles.infoCard, { backgroundColor: colors.successContainer }]}>
  <Icon source="check-circle" color={colors.success} />
  <Text variant="bodyMedium" style={{ color: colors.onSuccessContainer }}>
    Success message here
  </Text>
</Surface>
```

### Warning Card

```typescript
<Surface elevation={2} mode="flat" style={[styles.infoCard, { backgroundColor: colors.warningContainer }]}>
  <Icon source="alert" color={colors.warning} />
  <Text variant="bodyMedium" style={{ color: colors.onWarningContainer }}>
    Warning message here
  </Text>
</Surface>
```

## Financial Cards

### Balance Card

```typescript
import { colors, spacing } from '@core/styles';

const BalanceCard = ({ balance, name }) => (
  <Surface elevation={3} mode="flat" style={styles.balanceCard}>
    <View style={styles.balanceHeader}>
      <Text variant="labelSmall" style={{ color: colors.onSurfaceVariant }}>
        {name}
      </Text>
    </View>
    <Text variant="headlineMedium" style={{ color: colors.primary }}>
      {formatCurrency(balance)}
    </Text>
  </Surface>
);
```

### Transaction Card

```typescript
const TransactionCard = ({ item }) => (
  <Surface elevation={1} mode="flat" style={styles.transactionCard}>
    <View style={styles.transactionRow}>
      <View style={styles.transactionInfo}>
        <Text variant="titleSmall">{item.title}</Text>
        <Text variant="bodySmall" style={{ color: colors.onSurfaceVariant }}>
          {formatDate(item.date)}
        </Text>
      </View>
      <Text
        variant="titleMedium"
        style={{ color: item.isCredit ? colors.success : colors.error }}
      >
        {item.isCredit ? '+' : '-'}{formatCurrency(item.amount)}
      </Text>
    </View>
  </Surface>
);
```

## Grid Cards

### 2-Column Grid Card

```typescript
import { gridHelpers } from '@core/styles';

const GridCard = ({ item }) => (
  <Surface elevation={2} mode="flat" style={styles.gridCard}>
    <Image source={{ uri: item.image }} style={styles.gridImage} />
    <View style={styles.gridContent}>
      <Text variant="titleSmall" numberOfLines={2}>{item.title}</Text>
      <Text variant="bodySmall">{item.price}</Text>
    </View>
  </Surface>
);

// With gridHelpers
const styles = StyleSheet.create({
  gridCard: {
    width: gridHelpers.grid2Col,
    borderRadius: borderRadius.md,
    overflow: 'hidden',
  },
});
```

## Design Token Usage

```typescript
import { colors, spacing, borderRadius, appStyles } from '@core/styles';

const styles = StyleSheet.create({
  card: {
    borderRadius: borderRadius.md,    // 16
    overflow: 'hidden',
    backgroundColor: colors.surface,
    elevation: 4,
  },
  cardContent: {
    padding: spacing.sm,              // 16
    gap: spacing.xs,                 // 8
  },
  cardTitle: {
    color: colors.onSurface,
  },
});
```

## Common Mistakes

### ❌ WRONG

```typescript
// Missing mode="flat"
<Surface elevation={2}>
  <Text>Content</Text>
</Surface>

// Missing overflow: hidden
<Surface elevation={2} style={{ borderRadius: 16 }}>
  <Text>Content</Text>
</Surface>

// Hardcoded values
<Surface elevation={2} style={{ padding: 16, backgroundColor: '#fff' }}>
  <Text>Content</Text>
</Surface>

// Wrong TouchableRipple
<TouchableRipple onPress={handlePress}>
```

### ✅ CORRECT

```typescript
// Correct Surface with mode="flat" and overflow
<Surface elevation={2} mode="flat" style={styles.cardSurface}>
  <TouchableRipple borderless onPress={handlePress} style={styles.touchable}>
    <View style={styles.content}>
      <Text variant="bodyMedium">Content</Text>
    </View>
  </TouchableRipple>
</Surface>

// Using design tokens
<Surface elevation={2} mode="flat" style={[styles.card, { backgroundColor: colors.surface }]}>
  <View style={{ padding: spacing.sm }}>
    <Text variant="bodyMedium">Content</Text>
  </View>
</Surface>

// StandardCard handles all of this automatically
<StandardCard title="Title" onPress={handlePress}>
```

## Import Checklist

```typescript
// Card component
import { StandardCard } from '@features/_global/components/StandardCard';

// Surface/TouchableRipple
import { Surface, TouchableRipple, Text } from 'react-native-paper';

// Design tokens
import { appStyles, colors, spacing, borderRadius } from '@core/styles';
import { gridHelpers } from '@core/styles';

// View
import { View, StyleSheet } from 'react-native';
```

## References

- StandardCard: `academyhub-mobile/src/features/_global/components/StandardCard.tsx`
- Design tokens: `academyhub-mobile/src/core/styles/`
- Styling skill: `.agents/skills/academyhub-mobile-styling/SKILL.md`