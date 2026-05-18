## 🔥 DIRECTIVE 5: REACT NATIVE DEBUGGING MANDATE (CRITICAL)

### MANDATORY DEBUGGING PROTOCOL

**For ALL React Native UI/state bugs and issues, you MUST use `react-native-debugger-mcp` BEFORE attempting to guess or fix code directly.**

#### DEBUGGING WORKFLOW:
1. **Identify Issue**: Isolate the specific UI or state behavior that's not working as expected
2. **Connect Debugger**: Use `react-native-debugger-mcp_getConnectedApps` to find connected apps
3. **Inspect Console**: Use `react-native-debugger-mcp_readConsoleLogsFromApp` to read actual console output  
4. **Analyze State**: Examine real-time state and component tree through debugger interface
5. **Fix Based on Evidence**: Only implement fixes based on actual debug evidence, not assumptions

#### WHEN TO USE REACT NATIVE DEBUGGER MCP:
- **UI Rendering Issues**: Components not displaying correctly, layout problems
- **State Management Bugs**: State not updating, unexpected re-renders
- **API Integration Problems**: Failed requests, incorrect response handling  
- **Performance Issues**: Jank, slow rendering, memory leaks
- **Event Handling Failures**: Button clicks not working, gesture issues
- **Any Unclear Behavior**: When you're unsure why something isn't working as expected

#### STRICT PROHIBITION:
- **NEVER** attempt to fix React Native bugs by guessing code changes without first using the debugger
- **NEVER** assume the issue is in your code without verifying through actual runtime inspection
- **ALWAYS** validate your understanding of the problem through the debugger before implementing solutions

### DEBUGGER USAGE EXAMPLE:

```typescript
// ✅ CORRECT - Use debugger before fixing
task(category="quick", load_skills=[], description="Debug RN UI issue", prompt="Connect to React Native debugger, inspect console logs for the reported UI bug, then implement fix based on actual findings.")

// ❌ WRONG - Guessing without debugging
// Just changing code based on assumption of what might be wrong
```

**Rationale**: React Native's asynchronous nature, bridge communication, and complex state management make blind debugging extremely error-prone. The debugger provides actual runtime insight that prevents wasted effort and incorrect fixes.

---

## 🔍 DIAGNOSING NATIVE MODULE NOT FOUND ERRORS (TurboModule/Fabric)

**SYMPTOMS**:
```
Invariant Violation: TurboModuleRegistry.getEnforcing(...): 'RNCDatePicker' could not be found
TypeError: Cannot read property 'validateAndroidProps' of undefined
```

**COMMON CAUSES**:

1. **Codegen didn't run** - New Architecture requires codegen to generate TurboModule registration
2. **Stale build cache** - Native binary built before codegen was added
3. **package.json override conflicts** - breaks `npx @react-native-community/cli config`
4. **Missing native dependency** - library not properly autolinked

**DIAGNOSTIC FLOW**:

```bash
# 1. Test if autolinking CLI works (THIS IS THE KEY TEST)
yarn react-native config

# 2. If #1 fails, fix package.json override conflict first
#    Then retry

# 3. Check if codegen files exist for the failing module
ls -la node_modules/{library}/android/build/generated/

# 4. If codegen missing, clean rebuild
cd android && ./gradlew clean && cd ..
yarn start:reset && yarn android

# 5. For iOS, also run pod install
cd ios && bundle exec pod install --repo-update && cd ..
```

**KEY INSIGHT**: `yarn react-native config` is the canary test. If it fails silently, Gradle autolinking fails, codegen doesn't run, and native modules won't be registered.