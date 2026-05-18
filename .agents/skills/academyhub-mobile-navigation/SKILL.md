---
name: academyhub-mobile-navigation
description: Navigation patterns for AcademyHub React Native mobile app. Use when working with React Navigation, screen transitions, route parameters, or navigation code in academyhub-mobile/.
---

# AcademyHub Mobile Navigation Skill

Navigation patterns for the AcademyHub React Native mobile app. This skill provides patterns for React Navigation v7, screen transitions, and role-based navigation.

## When to Use This Skill

Trigger this skill when:
- Working with navigation setup
- Creating new screens
- Adding routes to navigation
- Implementing screen transitions
- Working with route parameters
- Building role-based UI flows

## Navigation Architecture

### Core Navigation Files

```
academyhub-mobile/src/features/_root/components/navigation/
├── UnifiedNavigation.tsx    # Main stack navigator with ALL screens
├── RoleBasedNavigation.tsx   # Auth guard + role loading → UnifiedNavigation
```

### Navigation Setup

```typescript
import { NavigationContainer } from '@react-navigation/native';

// In App.tsx
export const App = () => {
  return (
    <NavigationContainer>
      <RoleBasedNavigation />
    </NavigationContainer>
  );
};
```

## UnifiedNavigation Pattern

All screens registered in `UnifiedNavigation` - single source of truth:

```typescript
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';

const Stack = createNativeStackNavigator();
const Tab = createBottomTabNavigator();

// Tab Navigator (shared structure for all roles)
const UnifiedTabs = () => {
  return (
    <Tab.Navigator
      tabBar={props => <BottomTabBar {...props} />}
      screenOptions={{ headerShown: false }}
    >
      <Tab.Screen name={RouteNames.dashboard} component={UnifiedDashboardScreen} />
      <Tab.Screen name={RouteNames.menu} component={RoleSpecificScreen} />
      <Tab.Screen name={RouteNames.notifications} component={NotificationListScreen} />
      <Tab.Screen name={RouteNames.profile} component={ProfileScreen} />
    </Tab.Navigator>
  );
};

// Stack Navigator
export const UnifiedNavigation = () => {
  return (
    <Stack.Navigator screenOptions={{ headerShown: false }}>
      <Stack.Screen name="UnifiedTabs" component={UnifiedTabs} />
      {/* All screens registered here */}
      <Stack.Screen name={RouteNames.studentDetail} component={StudentDetailScreen} />
      {/* ... more screens */}
    </Stack.Navigator>
  );
};
```

## Screen Registration Pattern

Register new screens in `UnifiedNavigation.tsx`:

```typescript
// In UnifiedNavigation.tsx Stack.Navigator

// Import screen
import { NewScreen } from '@features/module/screens';

// Register screen
<Stack.Screen
  name={RouteNames.newScreen}
  component={NewScreen}
  options={{
    headerShown: false,  // or true for default header
    presentation: 'modal',  // for modal screens
  }}
/>
```

## Route Names

Use `RouteNames` enum from `@core/models`:

```typescript
import { RouteNames } from '@core/models';

// Examples
RouteNames.dashboard
RouteNames.students
RouteNames.studentDetail
RouteNames.profile
RouteNames.notifications
```

## Navigation Hooks

### useAppNavigation

```typescript
import { useAppNavigation } from '@features/_global';

const MyScreen = () => {
  const { navigate, goBack } = useAppNavigation();

  return (
    <Button onPress={() => navigate(RouteNames.studentDetail, { id: '123' })}>
      Go to Student
    </Button>
  );
};
```

### Navigation Props Type

```typescript
import type { NativeStackNavigationProp } from '@react-navigation/native-stack';
import type { RouteProp } from '@react-navigation/native';

// Screen props
type ScreenProps = {
  navigation: NativeStackNavigationProp<StackParamList, 'StudentDetail'>;
  route: RouteProp<StackParamList, 'StudentDetail'>;
};

// Access route params
const { id, name } = route.params;
```

## Screen Patterns

### Screen with Header

```typescript
import { BaseLayout } from '@features/_global/components/base-layout';

export const MyScreen = () => {
  return (
    <BaseLayout title="Screen Title" showBackButton>
      {children}
    </BaseLayout>
  );
};
```

### Modal Screen

```typescript
// In navigation registration
<Stack.Screen
  name={RouteNames.globalCamera}
  component={GlobalCameraScreen}
  options={{ presentation: 'fullScreenModal' }}
/>

// Or programmatically
navigation.navigate(RouteNames.screenName, {}, { presentation: 'modal' });
```

### Tab Screen

```typescript
// Don't add to Stack.Navigator
// Add to UnifiedTabs inside UnifiedNavigation
<Tab.Screen
  name={RouteNames.notifications}
  component={NotificationListScreen}
  options={{ tabBarLabel: 'Notifikasi' }}
/>
```

## Common Patterns

### Navigate with Params

```typescript
// Navigate
navigate(RouteNames.studentDetail, { id: '123' });

// Receive params
type StudentDetailParams = {
  id: string;
};

const StudentDetailScreen = ({ route }: RouteProp<{ StudentDetail: StudentDetailParams }, 'StudentDetail'>) => {
  const { id } = route.params;
};
```

### Back Navigation

```typescript
const { goBack } = useAppNavigation();
goBack();

// Or with params
navigation.navigate('PreviousScreen', { updated: true });
```

### Replace Screen

```typescript
// Replace current screen (no back history)
navigation.replace(RouteNames.login);
```

### Reset Stack

```typescript
// Reset to root
navigation.reset({
  index: 0,
  routes: [{ name: RouteNames.dashboard }],
});
```

## Role-Based Navigation

All roles use `UnifiedNavigation` with permission-based content filtering:

```typescript
// RoleBasedNavigation.tsx
export const RoleBasedNavigation = () => {
  const { isAuthenticated, isProfileReady } = useAuth();
  const { role, isRoleLoading } = useRole();

  if (!isAuthenticated || isRoleLoading || !isProfileReady || !role) {
    return <LoadingScreen />;
  }

  // All roles use same navigation structure
  return <UnifiedNavigation />;
};
```

## Tab 2 Role-Specific Content

Tab 2 changes based on role (inside UnifiedTabs):

```typescript
const getTab2Screen = () => {
  switch (role) {
    case UserRole.doctor:
      return MedicineStockListScreen;
    case UserRole.partner_canteen:
      return ProductListScreen;
    case UserRole.security:
      return ExitPermitListScreen;
    default:
      return StudentListScreen;
  }
};
```

## Import Checklist

```typescript
// Navigation
import { useAppNavigation } from '@features/_global';
import { RouteNames } from '@core/models';

// Types
import type { NativeStackNavigationProp } from '@react-navigation/native-stack';
import type { RouteProp } from '@react-navigation/native';

// Navigation components
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
```

## Common Mistakes

### ❌ WRONG

```typescript
// Using useNavigation from @react-navigation/native directly
const navigation = useNavigation();

// Hardcoded route names
navigate('StudentDetail');

// No type safety
navigation.navigate('screen', { id: 123 });
```

### ✅ CORRECT

```typescript
// Use useAppNavigation
import { useAppNavigation } from '@features/_global';
const { navigate } = useAppNavigation();

// Use RouteNames
navigate(RouteNames.studentDetail, { id: '123' });

// Type params
navigate<StackNavigationProp<ParamList>>('Screen', { param: value });
```

## References

- Navigation files: `academyhub-mobile/src/features/_root/components/navigation/`
- Route names: `academyhub-mobile/src/core/models/navigation.model.ts`
- Navigation hooks: `academyhub-mobile/src/features/_global/hooks/index.ts`