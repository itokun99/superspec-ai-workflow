## 🔥 DIRECTIVE 10: StandardListItem MANDATORY USAGE

**Whenever rendering a list of items, you MUST use the global `<StandardListItem>`. Do not create custom list items unless explicitly required.**

### MANDATORY StandardListItem USAGE

**ALL list items in the AcademyHub mobile application MUST use the `<StandardListItem>` component from `@features/_global`.** This component provides a consistent, accessible, and maintainable list item implementation that follows Material Design 3 specifications.

MUST: Use StandardListItem for all list items in list screens
MUST: Use appropriate props (studentInfo, productInfo, infoItems, actionButtons) for specialized content
MUST: Import from `@features/_global` (not from relative paths)
MUST NOT: Create custom list item components (StudentListItem, ProductListItem, MenuItem, etc.)
MUST NOT: Use raw React Native Paper List.Item directly
NEVER: Duplicate StandardListItem functionality with custom implementations

```typescript
// ✅ CORRECT - Use StandardListItem for all list items
import { StandardListItem } from '@features/_global';

// Student list with specialized info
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
  onPress={() => navigateToDetail(student.id)}
/>

// Product list with price and stock
<StandardListItem
  title={product.name}
  leftIcon="food"
  productInfo={{
    price: product.base_price,
    stock: product.stock,
    category: product.category_name,
    available: product.is_active
  }}
  onPress={() => navigateToDetail(product.id)}
/>

// Settings menu items
<StandardListItem
  title={t('settings.profile')}
  leftIcon="account"
  onPress={() => navigateToProfile()}
/>

// Category with action buttons
<StandardListItem
  title={category.name}
  description={category.description}
  leftIcon="shape"
  actionButtons={[
    { icon: 'pencil', onPress: () => handleEdit(category) },
    { icon: 'delete', onPress: () => handleDelete(category) }
  ]}
/>

// Product unit with info items
<StandardListItem
  title={unit.name}
  description={unit.description}
  leftIcon="scale"
  infoItems={[{ icon: 'barcode', text: unit.code }]}
  actionButtons={[{ icon: 'delete', onPress: () => handleDelete(unit) }]}
/>
```

```typescript
// ❌ WRONG - Creating custom list item components
// StudentListItem.tsx
export const StudentListItem = ({ nama, avatar, onPress }) => (
  <Surface>
    <TouchableRipple onPress={onPress}>
      <View style={styles.container}>
        <Avatar.Image source={{ uri: avatar }} />
        <Text>{nama}</Text>
      </View>
    </TouchableRipple>
  </Surface>
);

// ❌ WRONG - Using raw List.Item
<List.Item
  title={item.name}
  description={item.description}
  left={() => <List.Icon icon="folder" />}
  onPress={() => {}}
/>

// ❌ WRONG - Inlining custom list item in screen
const renderItem = ({ item }) => (
  <Surface style={styles.item}>
    <TouchableRipple onPress={() => handlePress(item)}>
      <View style={styles.row}>
        <Icon name="account" />
        <Text>{item.name}</Text>
        <Icon name="chevron-right" />
      </View>
    </TouchableRipple>
  </Surface>
);
```

### StandardListItem PROPS REFERENCE

The component supports flexible props for different use cases:

#### Core Props (All List Items)
| Prop | Type | Description |
|------|------|-------------|
| `title` | `string` | **Required.** Main title text |
| `onPress` | `() => void` | Press handler (shows chevron when provided) |
| `description` | `string` | Secondary description text |
| `subtitle` | `string` | Alternative to description (legacy support) |
| `disabled` | `boolean` | Disables touch interactions |
| `testID` | `string` | Test identifier for automation |

#### Left Content Props
| Prop | Type | Description |
|------|------|-------------|
| `leftIcon` | `string` | React Native Paper icon name (in primary container) |
| `avatarUri` | `string` | Avatar image URL (overrides leftIcon) |
| `avatarSize` | `number` | Avatar size in pixels (default: 40) |
| `leading` | `ReactNode` | **Legacy.** Custom left element |

#### Right Content Props
| Prop | Type | Description |
|------|------|-------------|
| `rightAccessory` | `ReactNode` | Custom right element (hides chevron) |
| `showChevron` | `boolean` | Force show/hide chevron icon |
| `trailing` | `ReactNode` | **Legacy.** Alias for rightAccessory |
| `actionButtons` | `ActionButton[]` | Array of icon buttons (hides chevron) |

#### Specialized Content Props
| Prop | Type | Description |
|------|------|-------------|
| `studentInfo` | `StudentInfo` | Student-specific data (class, dormitory, etc.) |
| `productInfo` | `ProductInfo` | Product-specific data (price, stock, etc.) |
| `infoItems` | `InfoItem[]` | Generic info rows with icons |
| `statusText` | `string` | Status badge text |
| `statusVariant` | `StatusVariant` | Status color variant |

#### Backward Compatibility Props
| Prop | Type | Description |
|------|------|-------------|
| `imageUri` | `string` | **Legacy.** Use avatarUri instead |
| `imageSize` | `number` | **Legacy.** Use avatarSize instead |

### StandardListItem USAGE PATTERNS

#### Pattern 1: Simple Menu Items (Settings)
```typescript
<StandardListItem
  title={t('settings.profile')}
  leftIcon="account"
  onPress={() => navigateToProfile()}
/>
// Automatically shows chevron when onPress is provided
```

#### Pattern 2: Student Information Display
```typescript
<StandardListItem
  title={student.nama}
  avatarUri={student.photo_url}
  studentInfo={{
    classLevel: String(student.tingkat_kelas),
    className: student.kelas_nama,
    dormitory: student.asrama_nama,
    room: String(student.nomor_kamar),
    violationPoints: student.total_point_violation // Only shows if > 0
  }}
  onPress={() => navigateToDetail(student.id)}
/>
```

#### Pattern 3: Product Information Display
```typescript
<StandardListItem
  title={product.name}
  leftIcon="food"
  productInfo={{
    price: product.base_price,        // Formatted as Rp X.XXX
    stock: product.stock,             // Shows "Stok Terbatas" if <= 5
    category: product.category_name,  // Shows with tag icon
    available: product.is_active      // Shows "Stok Habis" if false
  }}
  onPress={() => navigateToDetail(product.id)}
/>
```

#### Pattern 4: Items with Action Buttons (Categories, Units)
```typescript
<StandardListItem
  title={category.name}
  description={category.description}
  leftIcon="shape"
  actionButtons={[
    { icon: 'pencil', onPress: () => handleEdit(category), mode: 'contained-tonal' },
    { icon: 'delete', onPress: () => handleDelete(category), mode: 'contained-tonal' }
  ]}
/>
// Chevron is automatically hidden when actionButtons are present
```

#### Pattern 5: Items with Generic Info Rows
```typescript
<StandardListItem
  title={unit.name}
  description={unit.description}
  leftIcon="scale"
  infoItems={[
    { icon: 'barcode', text: unit.code },
    { icon: 'phone', text: contact.phone },
    { icon: 'email', text: contact.email }
  ]}
/>
```

### ENFORCEMENT PROTOCOL

**VIOLATIONS WILL BE REJECTED DURING CODE REVIEW:**
- ❌ New custom list item components (StudentListItem, ProductListItem, etc.)
- ❌ Using raw List.Item without StandardListItem wrapper
- ❌ Duplicating StandardListItem styling/logic in screen files
- ❌ Importing StandardListItem from relative paths (must use `@features/_global`)
- ❌ Not using specialized props when appropriate (studentInfo, productInfo)

**RULE OF THUMB**: Before creating any list item:
1. Check if StandardListItem already supports your use case
2. Use appropriate specialized props (studentInfo, productInfo, infoItems, actionButtons)
3. Import from `@features/_global`
4. Only create custom components if StandardListItem genuinely cannot support the requirement (rare)

### MIGRATION GUIDANCE

Existing custom list item components should be migrated to StandardListItem:
- `StudentListItem` → Use `StandardListItem` with `studentInfo` prop
- `ProductListItem` → Use `StandardListItem` with `productInfo` prop
- `CategoryListItem` → Use `StandardListItem` with `actionButtons` prop
- `ProductUnitListItem` → Use `StandardListItem` with `infoItems` and `actionButtons` props
- `MenuItem` → Use `StandardListItem` with basic props (title, leftIcon, onPress)

See migration examples in the codebase for reference implementations.
