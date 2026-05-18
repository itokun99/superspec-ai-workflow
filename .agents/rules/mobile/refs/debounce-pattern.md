# React Native Debounce Pattern

## The Problem

The broken debounce pattern that frequently appears in the codebase:

```typescript
// ANTI-PATTERN - Cleanup return ignored by React
const handleSearch = (text: string) => {
  setKeyword(text);
  return () => clearTimeout(timeout); // React ignores this!
};
```

The issue: React event handlers do not process return values as cleanup functions. Only `useEffect` cleanup runs automatically.

## The Solution

Use the `useEffect` pattern with proper cleanup:

```typescript
// CORRECT - useEffect with cleanup
const [keyword, setKeyword] = useState('');

useEffect(() => {
  const timer = setTimeout(() => {
    onSearchDebounced(keyword);
  }, 300);
  
  return () => clearTimeout(timer);
}, [keyword]);

const handleSearch = (text: string) => {
  setKeyword(text);
};
```

Key points:
- State change triggers `useEffect`
- `useEffect` handles the debounce timing
- Cleanup runs before next effect or unmount
- Event handler only updates state

## Why This Matters

1. **Memory leaks**: Uncleared timers continue running after component unmount
2. **Race conditions**: Multiple simultaneous searches produce unpredictable results
3. **Performance**: Unnecessary API calls strain backend resources
4. **User experience**: Stale results display while typing continues

## Verification Checklist

Before submitting any pull request:

- [ ] Search functionality uses `useEffect` pattern
- [ ] Cleanup returns `clearTimeout(timer)`
- [ ] Delay set to 300ms (configurable based on UX requirements)
- [ ] No `return () => clearTimeout()` inside event handlers
- [ ] Timer variable properly scoped within `useEffect`

## Commands to Verify

```bash
# Verify useEffect debounce pattern exists
grep -l "useEffect.*setTimeout" Screen.tsx

# Verify cleanup is implemented
grep -A3 "useEffect" Screen.tsx | grep "clearTimeout"

# Find broken patterns (returning cleanup from handlers)
grep -B2 -A2 "return.*clearTimeout" Screen.tsx

# Check all screen files for proper implementation
cd academyhub-mobile
find src/features -name "*Screen.tsx" -exec grep -l "setTimeout" {} \;
```

## Common Locations

Files that frequently require this fix:

- `*Screen.tsx` files with search functionality
- Filter screens with real-time filtering
- List screens with live search
- Auto-complete components
- Search modal components

## Related Patterns

### For API Call Debouncing

```typescript
useEffect(() => {
  if (!keyword) return;
  
  const timer = setTimeout(() => {
    searchApi.mutate(keyword);
  }, 300);
  
  return () => clearTimeout(timer);
}, [keyword]);
```

### For Input Validation

```typescript
useEffect(() => {
  const timer = setTimeout(() => {
    validateInput(value);
  }, 500);
  
  return () => clearTimeout(timer);
}, [value]);
```

## References

- React documentation: https://react.dev/reference/react/useEffect
- Pattern adopted from: finance-remediation plan (R11)
- Related rule: [Terminal Discipline](terminal-discipline.md) - proper cleanup prevents memory issues

## Migration Guide

When refactoring existing broken patterns:

1. Identify the state that triggers the debounced action
2. Move timer logic from handler to `useEffect`
3. Add cleanup function to `useEffect`
4. Simplify handler to only update state
5. Test by typing rapidly and verifying only one API call fires
