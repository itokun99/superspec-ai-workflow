---
title: FlashList Enforcement (Mandated)
impact: CRITICAL
impactDescription: Zero tolerance for FlatList or ScrollView.map in lists
tags: flashlist, flatlist, virtualized-list, performance
---

# FlashList Enforcement (MANDATORY)

**Impact: CRITICAL**

**NEVER use `FlatList` or `ScrollView.map` for lists. ALWAYS use `FlashList` from `@shopify/flash-list`.**

This rule is ZERO TOLERANCE - there are no exceptions.

## Why FlashList?

- FlashList is significantly faster than FlatList
- It recycles views more efficiently
- Memory usage is dramatically reduced
- Smooth scrolling even with large datasets

## Correct Pattern: FlashList

```typescript
// ✅ CORRECT - Proper FlashList implementation
import { FlashList } from '@shopify/flash-list';
import { StudentListItem } from './components';

// Screen component
const StudentListScreen = () => {
  const { students, isLoading, onLoadMore } = useStudentList();
  
  if (isLoading) return <LoadingIndicator />;
  
  return (
    <FlashList
      data={students}
      renderItem={renderStudentItem} // Memoized renderItem function
      estimatedItemSize={80} // ✅ MANDATORY - prevents layout thrashing
      onEndReached={onLoadMore}
      keyExtractor={(item) => item.id.toString()}
    />
  );
};

// ✅ CORRECT - Memoized renderItem function
const renderStudentItem = React.memo(({ item }: { item: Student }) => {
  return <StudentListItem student={item} />;
});
```

## Correct Pattern: Memoized List Item

```typescript
// ✅ CORRECT - Memoized list item component
export const StudentListItem = React.memo(({ student }: Props) => {
  const handlePress = useCallback(() => {
    navigateToStudentDetail(student.id);
  }, [student.id]);
  
  return (
    <Surface elevation={1} style={styles.itemSurface}>
      <TouchableRipple borderless onPress={handlePress}>
        <View style={styles.content}>
          <Text>{student.name}</Text>
          <Text variant="bodySmall">{student.className}</Text>
        </View>
      </TouchableRipple>
    </Surface>
  );
});
```

## Incorrect Patterns (NEVER DO THIS)

```typescript
// ❌ WRONG - Using FlatList instead of FlashList
import { FlatList } from 'react-native';

const BadStudentList = () => {
  return (
    <FlatList
      data={students}
      renderItem={({ item }) => <StudentListItem student={item} />}
      // ❌ Missing estimatedItemSize equivalent
    />
  );
};
```

```typescript
// ❌ WRONG - Using ScrollView with map
const BadList = () => {
  return (
    <ScrollView>
      {students.map(student => (
        <StudentListItem key={student.id} student={student} />
      ))}
    </ScrollView>
  );
};
```

```typescript
// ❌ WRONG - Non-memoized list item component
export const StudentListItem = ({ student }: Props) => {
  const handlePress = () => {
    navigateToStudentDetail(student.id);
  };
  
  return (
    <TouchableOpacity onPress={handlePress}> // ❌ Causes deep re-renders
      <Text>{student.name}</Text>
    </TouchableOpacity>
  );
};
```

## Requirements Summary

| Requirement | Details |
|--------------|---------|
| **MUST** | Use FlashList for ALL list implementations |
| **MUST** | Include `estimatedItemSize` prop for EVERY FlashList |
| **MUST NOT** | Use FlatList under any circumstances |
| **MUST NOT** | Use ScrollView.map for lists |
| **NEVER** | Render lists without proper virtualization |

## Estimated Item Size Guidelines

- **List items with avatar + text**: 80-100px
- **Simple text-only items**: 60px
- **Complex items with multiple elements**: 120px+
- **Adjust based on actual item height in your design**

```typescript
// Different sizes for different lists
<FlashList
  data={students}
  renderItem={renderStudentItem}
  estimatedItemSize={80} // Standard student list
/>

<FlashList
  data={compactItems}
  renderItem={renderCompactItem}
  estimatedItemSize={60} // Smaller items
/>
```

## Performance Impact

Using FlashList vs FlatList:
- **Render time**: ~60% faster
- **Memory usage**: ~50% less
- **Scroll smoothness**: Noticeably better, especially on older devices