---
title: useEffect Cleanup with AbortController
impact: HIGH
impactDescription: Prevents memory leaks from async operations
tags: useEffect, cleanup, abortcontroller, memory-leak, async
---

# useEffect Cleanup with AbortController

**Impact: HIGH**

**ALL `useEffect` hooks that perform async operations MUST implement proper cleanup with `AbortController`.**

This prevents memory leaks, race conditions, and stale data updates when components unmount or dependencies change.

## Why AbortController?

- Cancels pending async operations when component unmounts
- Prevents state updates on unmounted components (React warning)
- Handles rapid dependency changes gracefully
- Essential for clean navigation between screens

## Correct Pattern: useEffect with AbortController

```typescript
// ✅ CORRECT - Proper cleanup with AbortController
useEffect(() => {
  const abortController = new AbortController();
  
  const fetchData = async () => {
    try {
      const result = await fetch('/api/data', {
        signal: abortController.signal
      });
      const json = await result.json();
      setData(json);
    } catch (error) {
      if (error.name === 'AbortError') {
        // Request was cancelled, ignore
        console.log('Request cancelled');
      } else {
        setError(error);
      }
    }
  };
  
  fetchData();
  
  // Cleanup function cancels the request
  return () => abortController.abort();
}, [dependencies]);
```

## Correct Pattern: Multiple Async Operations

```typescript
// ✅ CORRECT - Multiple async operations with single AbortController
useEffect(() => {
  const abortController = new AbortController();
  
  const loadData = async () => {
    try {
      // All fetches share the same signal
      const [usersResponse, postsResponse] = await Promise.all([
        fetch('/api/users', { signal: abortController.signal }),
        fetch('/api/posts', { signal: abortController.signal })
      ]);
      
      const users = await usersResponse.json();
      const posts = await postsResponse.json();
      
      setUsers(users);
      setPosts(posts);
    } catch (error) {
      if (error.name !== 'AbortError') {
        setError(error);
      }
    }
  };
  
  loadData();
  
  return () => abortController.abort();
}, [userId]);
```

## Correct Pattern: Using AbortController with TanStack Query

```typescript
// ✅ CORRECT - TanStack Query handles cancellation automatically
// But you can add explicit cleanup for additional safety
useEffect(() => {
  const abortController = new AbortController();
  
  // QueryClient handles cancellation internally
  // But we can cancel on unmount for immediate cleanup
  queryClient.cancelQueries({ queryKey: ['users'] });
  
  return () => {
    abortController.abort();
  };
}, [queryClient]);
```

## Incorrect Patterns (NEVER DO THIS)

```typescript
// ❌ WRONG - No cleanup
useEffect(() => {
  const fetchData = async () => {
    const result = await fetch('/api/data');
    setData(await result.json());
  };
  fetchData();
}, [userId]);
// ❌ Missing cleanup - causes memory leaks
```

```typescript
// ❌ WRONG - Empty cleanup function
useEffect(() => {
  const fetchData = async () => {
    const result = await fetch('/api/data');
    setData(await result.json());
  };
  fetchData();
  
  return () => {}; // ❌ Does nothing - still causes memory leaks
}, [userId]);
```

```typescript
// ❌ WRONG - Cleanup without AbortController
useEffect(() => {
  let cancelled = false;
  
  const fetchData = async () => {
    const result = await fetch('/api/data');
    if (!cancelled) {
      setData(await result.json());
    }
  };
  fetchData();
  
  return () => {
    cancelled = true; // ❌ Doesn't actually cancel the network request
  };
}, [userId]);
```

## Pattern: Event Listener Cleanup

```typescript
// ✅ CORRECT - Event listener with cleanup
useEffect(() => {
  const handleResize = () => {
    setWindowSize({
      width: window.innerWidth,
      height: window.innerHeight
    });
  };
  
  window.addEventListener('resize', handleResize);
  
  return () => {
    window.removeEventListener('resize', handleResize);
  };
}, []);
```

## Pattern: Timer Cleanup

```typescript
// ✅ CORRECT - Timer cleanup
useEffect(() => {
  const timerId = setInterval(() => {
    setTime(new Date());
  }, 1000);
  
  return () => {
    clearInterval(timerId);
  };
}, []);
```

## Summary

| Pattern | Cleanup Required |
|---------|------------------|
| `fetch()` with AbortController | ✅ YES |
| `setTimeout` / `setInterval` | ✅ YES |
| `addEventListener` | ✅ YES |
| WebSocket connections | ✅ YES |
| TanStack Query (built-in) | Optional but recommended |
| Simple state updates | Usually not needed |

## Memory Leak Warning Signs

- "Can't perform a React state update on an unmounted component"
- Navigation feels sluggish
- Multiple requests firing unexpectedly
- Data appearing for wrong screen

If you see these, check your useEffect cleanup!