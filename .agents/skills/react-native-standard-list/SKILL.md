---
name: react-native-standard-list
description: Create standardized list items for the AcademyHub mobile app using StandardListItem.
---

# react-native-standard-list

Create standardized list items for the AcademyHub mobile app using the `StandardListItem` component.

## When to Use

- User requests "Create a list item for [Entity]"
- User asks for list screen implementation
- Need to display items in a scrollable list
- Building list screens with FlashList

## What It Creates

- Consistent list item components
- Student, product, settings, category, and product unit list items
- Action buttons and status badges
- Info rows with icons

## Import Requirement

```typescript
import { StandardListItem } from '@features/_global';
```

**Important**: Always import from `@features/_global`. Do not use relative paths.

---

## Usage Examples

### 1. Student List

Use the `studentInfo` prop to display student-specific information.

```typescript
import { StandardListItem } from '@features/_global';
import { FlashList } from '@shopify/flash-list';

const StudentListScreen = () => {
  const { students } = useStudentList();

  const renderItem = ({ item }: { item: Student }) => (
    <StandardListItem
      title={item.nama}
      avatarUri={item.photo_url}
      studentInfo={{
        classLevel: String(item.tingkat_kelas),
        className: item.kelas_nama,
        dormitory: item.asrama_nama,
        room: String(item.nomor_kamar),
        violationPoints: item.total_point_violation
      }}
      onPress={() => navigateToDetail(item.id)}
    />
  );

  return (
    <FlashList
      data={students}
      renderItem={renderItem}
      estimatedItemSize={80}
    />
  );
};
```

### 2. Product List

Use the `productInfo` prop to display product-specific information.

```typescript
import { StandardListItem } from '@features/_global';
import { FlashList } from '@shopify/flash-list';

const ProductListScreen = () => {
  const { products } = useProductList();

  const renderItem = ({ item }: { item: Product }) => (
    <StandardListItem
      title={item.name}
      leftIcon="food"
      productInfo={{
        price: item.base_price,
        stock: item.stock,
        category: item.category_name,
        available: item.is_active
      }}
      onPress={() => navigateToDetail(item.id)}
    />
  );

  return (
    <FlashList
      data={products}
      renderItem={renderItem}
      estimatedItemSize={80}
    />
  );
};
```

### 3. Settings Menu

Use basic props for simple menu items.

```typescript
import { StandardListItem } from '@features/_global';
import { useTranslation } from 'react-i18next';

const SettingsScreen = () => {
  const { t } = useTranslation();

  return (
    <>
      <StandardListItem
        title={t('settings.profile')}
        leftIcon="account"
        onPress={() => navigateToProfile()}
      />
      <StandardListItem
        title={t('settings.notifications')}
        leftIcon="bell"
        onPress={() => navigateToNotifications()}
      />
      <StandardListItem
        title={t('settings.language')}
        leftIcon="translate"
        description={t('settings.languageDescription')}
        onPress={() => navigateToLanguage()}
      />
    </>
  );
};
```

### 4. Category List with Actions

Use `actionButtons` for edit and delete actions.

```typescript
import { StandardListItem } from '@features/_global';
import { FlashList } from '@shopify/flash-list';

const CategoryListScreen = () => {
  const { categories, deleteCategory } = useCategoryList();

  const renderItem = ({ item }: { item: Category }) => (
    <StandardListItem
      title={item.name}
      description={item.description}
      leftIcon="shape"
      actionButtons={[
        {
          icon: 'pencil',
          onPress: () => navigateToEdit(item.id),
          mode: 'contained-tonal'
        },
        {
          icon: 'delete',
          onPress: () => deleteCategory(item.id),
          mode: 'contained-tonal'
        }
      ]}
    />
  );

  return (
    <FlashList
      data={categories}
      renderItem={renderItem}
      estimatedItemSize={80}
    />
  );
};
```

### 5. Product Unit List

Combine `infoItems` with `actionButtons` for comprehensive display.

```typescript
import { StandardListItem } from '@features/_global';
import { FlashList } from '@shopify/flash-list';

const ProductUnitListScreen = () => {
  const { units, deleteUnit } = useProductUnitList();

  const renderItem = ({ item }: { item: ProductUnit }) => (
    <StandardListItem
      title={item.name}
      description={item.description}
      leftIcon="scale"
      infoItems={[
        { icon: 'barcode', text: item.code }
      ]}
      actionButtons={[
        {
          icon: 'delete',
          onPress: () => deleteUnit(item.id),
          mode: 'contained-tonal'
        }
      ]}
    />
  );

  return (
    <FlashList
      data={units}
      renderItem={renderItem}
      estimatedItemSize={80}
    />
  );
};
```

---

## Props Reference

### Core Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `title` | `string` | Yes | Main title text |
| `onPress` | `() => void` | No | Press handler. Shows chevron when provided |
| `description` | `string` | No | Secondary description text |
| `subtitle` | `string` | No | Alternative to description |
| `disabled` | `boolean` | No | Disables touch interactions. Default: `false` |
| `testID` | `string` | No | Test identifier for automation |

### Left Content Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `leftIcon` | `string` | No | React Native Paper icon name |
| `avatarUri` | `string` | No | Avatar image URL. Overrides `leftIcon` |
| `avatarSize` | `number` | No | Avatar size in pixels. Default: `48` |
| `leading` | `ReactNode` | No | Custom left element |

### Right Content Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `rightAccessory` | `ReactNode` | No | Custom right element. Hides chevron |
| `showChevron` | `boolean` | No | Force show/hide chevron icon |
| `trailing` | `ReactNode` | No | Alias for `rightAccessory` |
| `actionButtons` | `ActionButton[]` | No | Array of icon buttons. Hides chevron |

### Specialized Content Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `studentInfo` | `StudentInfo` | No | Student data (class, dormitory, violations) |
| `productInfo` | `ProductInfo` | No | Product data (price, stock, category) |
| `infoItems` | `InfoItem[]` | No | Generic info rows with icons |
| `statusText` | `string` | No | Status badge text |
| `statusVariant` | `StatusVariant` | No | Status color. Default: `secondary` |

### Backward Compatibility Props

| Prop | Type | Required | Description |
|------|------|----------|-------------|
| `imageUri` | `string` | No | Legacy. Use `avatarUri` instead |
| `imageSize` | `number` | No | Legacy. Use `avatarSize` instead |

### Type Definitions

```typescript
interface StudentInfo {
  classLevel: string;
  className: string;
  dormitory: string;
  room: string;
  violationPoints: number;
}

interface ProductInfo {
  price: number;
  stock: number;
  category: string;
  available: boolean;
}

interface InfoItem {
  icon: string;
  text: string;
  color?: string;
}

interface ActionButton {
  icon: string;
  onPress: () => void;
  testID?: string;
  mode?: 'contained-tonal' | 'contained' | 'outlined';
}

type StatusVariant = 'primary' | 'secondary' | 'success' | 'error' | 'warning' | 'info';
```

---

## Implementation Guidelines

### Do

- Import from `@features/_global` using the exact path
- Use `FlashList` with `estimatedItemSize` for lists
- Wrap `renderItem` with `React.memo` for performance
- Use specialized props (`studentInfo`, `productInfo`) when appropriate
- Use design tokens from `@core/styles` for custom styling

### Do Not

- Create custom list item components
- Use relative paths to import StandardListItem
- Use raw `List.Item` from React Native Paper
- Duplicate StandardListItem functionality

### Performance Best Practices

```typescript
// Memoized render function
const renderItem = React.memo(({ item }: { item: Student }) => (
  <StandardListItem
    title={item.nama}
    studentInfo={{...}}
    onPress={() => handlePress(item.id)}
  />
));

// FlashList configuration
<FlashList
  data={students}
  renderItem={renderItem}
  estimatedItemSize={80}
  keyExtractor={(item) => item.id.toString()}
/>
```

---

## Common Patterns

### Pattern 1: Basic List Item

Simple items with title and optional description:

```typescript
<StandardListItem
  title="Item Name"
  description="Optional description"
  onPress={handlePress}
/>
```

### Pattern 2: With Avatar

Items with avatar images:

```typescript
<StandardListItem
  title="John Doe"
  avatarUri="https://example.com/avatar.jpg"
  description="Student"
  onPress={handlePress}
/>
```

### Pattern 3: With Status Badge

Items with status indicators:

```typescript
<StandardListItem
  title="Order #123"
  description="Placed on Jan 15"
  statusText="Completed"
  statusVariant="success"
  onPress={handlePress}
/>
```

### Pattern 4: With Multiple Info Items

Items displaying multiple data points:

```typescript
<StandardListItem
  title="Contact Name"
  infoItems={[
    { icon: 'phone', text: '08123456789' },
    { icon: 'email', text: 'user@example.com' },
    { icon: 'map-marker', text: 'Jakarta' }
  ]}
/>
```

---

## Migration Guide

### From Custom List Item

Before:

```typescript
// StudentListItem.tsx - Custom component
export const StudentListItem = ({ student, onPress }) => (
  <Surface>
    <TouchableRipple onPress={onPress}>
      <View style={styles.row}>
        <Avatar.Image source={{ uri: student.photo_url }} />
        <Text>{student.nama}</Text>
        <Text>{student.kelas_nama}</Text>
      </View>
    </TouchableRipple>
  </Surface>
);
```

After:

```typescript
// Use StandardListItem directly
<StandardListItem
  title={student.nama}
  avatarUri={student.photo_url}
  studentInfo={{
    classLevel: String(student.tingkat_kelas),
    className: student.kelas_nama,
    dormitory: student.asrama_nama,
    room: String(student.nomor_kamar),
    violationPoints: student.total_point_violation
  }}
  onPress={onPress}
/>
```

---

## References

- Mobile Directive: `.agents/rules/mobile/refs/standard-list-item.md`
- Component Source: `academyhub-mobile/src/features/_global/components/StandardListItem.tsx`
