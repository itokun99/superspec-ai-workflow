## 🔥 DIRECTIVE 3: PERFORMANCE & RE-RENDER SHIELDS (CRITICAL)

### FLASHLIST ENFORCEMENT (ZERO TOLERANCE)

**NEVER use `FlatList` or `ScrollView.map` for lists. ALWAYS use `FlashList` from `@shopify/flash-list`.**

MUST: Use FlashList for ALL list implementations  
MUST: Include `estimatedItemSize` prop for EVERY FlashList  
MUST NOT: Use FlatList under any circumstances  
MUST NOT: Use ScrollView.map for lists  
NEVER: Render lists without proper virtualization  

### ✅ CORRECT PATTERN EXAMPLE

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

```typescript
// ✅ CORRECT - Memoized list item component
export const StudentListItem = React.memo(({ student }: Props) => {
  const handlePress = useCallback(() => {
    // Handle press with proper memoization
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

### ❌ INCORRECT PATTERN EXAMPLE

```typescript
// ❌ WRONG - Using FlatList instead of FlashList
import { FlatList } from 'react-native';

const BadStudentList = () => {
  return (
    <FlatList
      data={students}
      renderItem={({ item }) => <StudentListItem student={item} />} // ❌ Non-memoized inline function
      // ❌ Missing estimatedItemSize equivalent
    />
  );
};
```

```typescript
// ❌ WRONG - Non-memoized list item component
export const StudentListItem = ({ student }: Props) => {
  // ❌ Non-memoized function passed as prop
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

### MEMOIZATION REQUIREMENTS (MANDATORY)

**ALL functions passed as props to child components MUST be wrapped in `useCallback` to prevent unnecessary re-renders.**

```typescript
// ✅ CORRECT - Proper useCallback usage
const StudentListScreen = () => {
  const { students } = useStudentList();
  
  // ✅ MANDATORY - useCallback for all event handlers
  const handleStudentPress = useCallback((studentId: number) => {
    navigateToStudentDetail(studentId);
  }, []); // Dependencies properly specified
  
  const handleAddStudent = useCallback(() => {
    navigateToCreateStudent();
  }, []);
  
  return (
    <FlashList
      data={students}
      renderItem={({ item }) => (
        // ✅ Pass memoized functions as props
        <StudentListItem 
          student={item} 
          onPress={handleStudentPress}
          onLongPress={handleStudentLongPress}
        />
      )}
      estimatedItemSize={80}
    />
  );
};
```

### ESTIMATED ITEM SIZE (CRITICAL)

**The `estimatedItemSize` prop is MANDATORY for ALL FlashList components. Missing this prop causes severe performance issues and layout thrashing.**

```typescript
// ✅ CORRECT - Always include estimatedItemSize
<FlashList
  data={items}
  renderItem={renderItem}
  estimatedItemSize={120} // ✅ Required - adjust based on actual item height
/>

// ✅ CORRECT - Different sizes for different lists
<FlashList
  data={compactItems}
  renderItem={renderCompactItem}
  estimatedItemSize={60} // ✅ Smaller items
/>
```

### USE EFFECT CLEANUP (PERFORMANCE CRITICAL)

**All useEffect hooks MUST implement proper cleanup to prevent memory leaks.**

```typescript
// ✅ CORRECT - Proper cleanup
useEffect(() => {
  const abortController = new AbortController();
  fetchData();
  return () => abortController.abort();
}, [dependencies]);
```

### PERFORMANCE VIOLATION CHECKLIST

- ❌ Using FlatList instead of FlashList
- ❌ Missing `estimatedItemSize` in FlashList
- ❌ Non-memoized list item components
- ❌ Inline functions in `renderItem`
- ❌ Non-memoized functions passed as props
- ❌ Missing useEffect cleanup
- ❌ Creating new objects in render methods
- ❌ Heavy computations in render methods

**RULE OF THUMB**: If your list scrolls poorly or feels janky, you've violated one of these rules. Profile with React DevTools to identify re-render issues.