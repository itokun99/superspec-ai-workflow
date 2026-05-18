---
name: academyhub-debug
description: Debug issues systematically in the AcademyHub mobile app.
---

# academyhub-debug

Debug issues systematically in the AcademyHub mobile app.

## When to Use
- User requests "Debug [issue]" or "Help fix [error]"
- User encounters TypeScript errors, runtime errors, or unexpected behavior
- Need systematic debugging approach
- UI not rendering correctly
- API calls failing
- State management issues

## What It Provides
- Systematic debugging checklist
- Common issue patterns
- Debug tools guide
- Fix strategies
- Error resolution steps

## MANDATORY DEBUG PROTOCOL

**NEVER attempt to fix React Native bugs by guessing code changes without first using the debugger.**

### Step 1: Connect Debugger
Use `react-native-debugger-mcp` tools to connect to the running app:
```
react-native-debugger-mcp_getConnectedApps (metroServerPort: 8081)
```

### Step 2: Inspect Console
Read actual console output:
```
react-native-debugger-mcp_readConsoleLogsFromApp (app: connectedApp, maxLogs: 100)
```

### Step 3: Analyze State & Component Tree
- Examine real-time state through debugger interface
- Check component tree for improper nesting or missing providers
- Verify TanStack Query cache state
- Check Jotai atom values

### Step 4: Fix Based on Evidence
- Only implement fixes based on actual debug evidence
- NEVER guess-fix or assume the problem
- Cross-reference errors with known patterns below

## Common Issue Patterns

### TypeScript Errors
- **Missing imports**: Check barrel exports (`index.ts`)
- **Type mismatches**: Verify DTO/Model interfaces match backend response
- **Generic type issues**: Check TanStack Query generic parameters

### Runtime Errors
- **Undefined is not a function**: Check if service method exists, verify hook dependencies
- **Cannot read property of undefined**: Add optional chaining (`?.`) or null checks
- **Invariant Violation**: Check React Native Paper component props

### API Issues
- **Network errors**: Check `API_BASE_URL` in `.env`, verify backend running
- **401 Unauthorized**: Check auth token refresh, verify JWT not expired
- **404 Not Found**: Verify endpoint URL matches backend route exactly

### UI Issues
- **Components not rendering**: Check conditional rendering logic, verify data exists
- **List not scrolling**: Verify FlashList `estimatedItemSize` prop
- **Styles not applying**: Check design token usage, no inline styles
- **Touchable not working**: Verify TouchableRipple is inside Surface

### State Management Issues
- **Query not refetching**: Check queryKey uniqueness, verify invalidation
- **Atom not updating**: Check atom definition, verify provider wrapping
- **Stale data**: Check staleTime configuration, verify cache invalidation

## Debug Tools Guide

| Tool | Command | Use When |
|------|---------|----------|
| Metro logs | `yarn start` console | General app errors |
| Debugger MCP | `react-native-debugger-mcp_*` | Deep inspection |
| Flipper | React Native Flipper | Network requests, state |
| React DevTools | `npx react-devtools` | Component tree |

## Implementation Guidelines
- Follow mobile critical rules from AGENTS.md
- Use structured debugging approach
- Check for common issues: TypeScript errors, missing imports, broken navigation, missing states
- Verify against design tokens and proper patterns
- Ensure proper error handling is implemented
- Test fixes thoroughly before completion
- **ALWAYS use debugger before fixing - never guess-fix**

## References
- Mobile debugging rules: `.agents/rules/mobile/refs/debugging.md`
- Unified camera directive: `.agents/rules/mobile/refs/unified-camera.md`
