# 🔄 WORKFLOW & EXECUTION PROTOCOLS

### 🏛️ SUPREME LAW OVERRIDE (MANDATORY)
**The AcademyHub Architectural Rules ALWAYS OVERRIDE any generic advice or code patterns suggested by AI skills, including the 9 newly added skills.** If a skill suggests standard patterns that conflict with AcademyHub Clean Architecture, RTK usage, or workflow protocols, the agent MUST follow AcademyHub rules exclusively.

## 🌊 PARALLEL EXECUTION WAVES

**Multi-step tasks MUST use structured waves for parallel execution.**

### Wave Structure
```
Wave 1 (Start immediately - no dependencies):
├── Task 1.1: Independent work
├── Task 1.2: Independent work
├── Task 1.3: Independent work
└── Task 1.4: Independent work

Wave 2 (After Wave 1 completes):
└── Task 2.1: Depends on Wave 1 results

Wave 3 (Final verification):
└── Task 3.1: Integration + QA
```

### Dependency Matrix
| Task | Depends On | Reason |
|------|-----------|--------|
| Task 1.1 | None | Independent |
| Task 1.2 | None | Independent |
| Task 1.3 | Task 1.1, 1.2 | Needs their output |
| Task 2.1 | Task 1.3 | Needs Wave 1 |

### Agent Dispatch
**Wave 1:** Fire ALL tasks in parallel via `run_in_background=true`
**Wave 2:** Only start after Wave 1 tasks complete
**Wave 3:** Final verification after all dependent tasks

### Why Waves Work
- Parallel execution reduces total time by 60%+
- Dependencies are explicit, not implicit
- Easier to debug (know exactly what failed)
- Progress is measurable per wave

### ⚡ 1. TOKEN COST MANAGEMENT

RTK, OMNI, and Caveman token optimization. **Full rules in global `~/.config/opencode/AGENTS.md`.**

In OpenCode: always prefix commands with `rtk`. Use `omni_retrieve(hash)` for incomplete output. Activate `/caveman` for long sessions.

RTK exceptions: If an `rtk` command repeatedly fails, drop the prefix and run raw.

### 🔧 2. MODERN CLI TOOLBELT OPTIMIZATION (MANDATORY)

To maximize efficiency and maintain consistency with modern development practices, you MUST use the following optimized CLI tools:

#### FILE SEARCH OPTIMIZATION
- **USE:** `fd` for fast, user-friendly file searching
- **STRICTLY FORBIDDEN:** `find` - use `fd` instead for all file search operations
- **ABSOLUTE BAN:** You and all sub-agents are ABSOLUTELY FORBIDDEN from using standard `find` or `rtk find` under any circumstances. Its complex syntax causes background loop crashes.
- **MANDATORY REPLACEMENT:** You MUST exclusively use `fd` (or `rtk fd` for token compression) for all file/directory searches.
  - *Example:* `fd canteen_handler.go`
  - *Forbidden:* `find . -name "canteen_handler.go"`

#### TEXT SEARCH OPTIMIZATION  
- **USE:** `rg` (ripgrep) for extremely fast text searching with excellent defaults
- **STRICTLY FORBIDDEN:** standard `grep` - use `rg` for all text/content searching

#### FILE READING OPTIMIZATION
- **USE:** `rtk read <file>` or `bat -r <start>:<end> <file>` for targeted file reading
- **NEVER:** `cat` a full file unnecessarily - always extract only what you need to save tokens

#### DIRECTORY VISION OPTIMIZATION
- **USE:** `tree` for structural overviews of directory hierarchies
- **USE:** `eza` (e.g., `eza -la --git`) for enhanced metadata display with git integration
- **RESTRICTED:** Standard `ls` - only use when wrapped as `rtk ls` or when `eza` is unavailable

#### JSON EXTRACTION OPTIMIZATION
- **USE:** `jq` to parse and extract specific data from large JSON files in the terminal
- **MANDATORY:** Always use `jq` filters to extract precise information rather than processing entire JSON files

### ⚡ 3. ANTI-LOOP CIRCUIT BREAKER (OPERATIONAL STABILITY)

**CRITICAL DIRECTIVE:** Background tasks and sub-agents have been getting stuck in infinite error loops due to complex commands failing and agents stubbornly retrying them with slight variations.

#### CIRCUIT BREAKER RULE (Preventing Infinite Loops):
- **DIRECTIVE:** Whenever you or a background sub-agent executes a CLI command, script, or tool, and it results in an error, you are strictly limited to **A MAXIMUM OF 2 RETRIES**.
- **ACTION ON FAILURE:** If a command fails twice consecutively, the Circuit Breaker trips. You MUST STOP executing that specific command immediately. DO NOT fall into an infinite loop of slight syntax tweaks, parameter adjustments, or alternative approaches without stepping back.
- **REQUIRED RESPONSE:** After tripping the circuit breaker, you MUST:
  1. Step back and re-evaluate the overall approach
  2. Use a fundamentally different tool or method
  3. Consult specialized agents (Oracle, Artistry) for complex problems
  4. Stop and ask the user for clarification if ambiguity remains
  5. Never attempt more than 2 retries of the same failing command pattern

This rule applies to ALL tool usage including but not limited to: `fd`, `rg`, `bat`, `eza`, `jq`, `rtk` commands, database queries, API calls, and custom scripts.

### 📋 MOBILE ENDPOINT REGISTRATION WORKFLOW

When working with mobile-specific endpoints, follow this registration workflow:

1. **Handler Implementation**: Create mobile handlers in `@academyhub-backend/internal/handler/mobile/`
2. **Route Registration**: Register mobile routes in `@academyhub-backend/cmd/server/main.go` under the `mobileApiGroup` section (lines 480-487)
3. **Mobile Service Updates**: Update `@academyhub-mobile/src/core/services/` to use `/api/mobile/v1/` base URL
4. **Bruno Collection**: Ensure endpoints are documented in `@academyhub-bruno/Mobile App/` with proper module organization

**Key Registration Pattern in main.go**:
```go
// Mobile-specific routes
mobileApiGroup := router.Group("/api/mobile")
mobileApiGroup.Use(authMiddleware, contextSwitcherMiddleware)
{
    mobileProfileHandler.RegisterRoutesWithRBAC(mobileApiGroup, gin.HandlerFunc(func(c *gin.Context) { c.Next() }), rbacMiddleware)
    mobileAuthHandler.RegisterRoutesWithRBAC(mobileApiGroup, gin.HandlerFunc(func(c *gin.Context) { c.Next() }), rbacMiddleware)
    mobilecanteenHandler.RegisterRoutesWithRBAC(mobileApiGroup, gin.HandlerFunc(func(c *gin.Context) { c.Next() }), rbacMiddleware)
}
```

---

### 📷 CAMERA COMPONENT REGISTRATION WORKFLOW

When implementing camera functionality, follow this registration workflow to ensure proper integration with the unified camera system:

1. **Component Registration**: Ensure `CommonCamera` exists in `@features/_global/components/CommonCamera`
2. **Screen Registration**: Ensure `GlobalCameraScreen` is registered in navigation at `@features/_global/screens/global-camera-screen.tsx`
3. **Navigation Integration**: Register camera screen in `@features/_root/components/navigation/UnifiedNavigation.tsx`
4. **Route Constants**: Add camera route name to `@core/models/navigation.model.ts`

**Key Registration Pattern in UnifiedNavigation.tsx**:
```typescript
// Global Camera for QR Scanning
<Stack.Screen
  name={RouteNames.globalCamera}
  component={GlobalCameraScreen}
  options={{ presentation: 'fullScreenModal' }}
/>
```

**Navigation Route Constants**:
```typescript
export const RouteNames = {
  // ... other routes
  globalCamera: 'globalCamera',
  productBarcodeScanner: 'productBarcodeScanner',
  posQrScanner: 'posQrScanner',
};
```

---

### 📷 CAMERA TESTING PROTOCOLS

When testing camera functionality, follow these protocols to ensure reliable barcode scanning and photo capture:

#### Unit Testing with Mocks

1. **Mock CommonCamera Component**: Create jest mocks for camera operations
2. **Simulate Barcode Scans**: Use setTimeout to simulate scan callbacks
3. **Test Error Scenarios**: Verify permission denied and camera unavailable handling
4. **Validate Callback Execution**: Ensure onCodesScanned and onValueChange fire correctly

**Mock Pattern**:
```typescript
import { CommonCamera } from '@features/_global/components/CommonCamera';

jest.mock('@features/_global/components/CommonCamera', () => ({
  CommonCamera: jest.fn(({ onCodesScanned }) => {
    // Simulate barcode scan after 100ms
    setTimeout(() => onCodesScanned?.('TEST123'), 100);
    return null;
  }),
}));
```

**Permission Denied Test**:
```typescript
it('should handle camera permission denied', async () => {
  jest.spyOn(Camera, 'requestPermission').mockResolvedValue(false);
  
  const { getByText } = render(<ScannerScreen />);
  
  await waitFor(() => {
    expect(getByText('Izin kamera diperlukan')).toBeTruthy();
  });
});
```

#### Integration Testing

1. **Test openCamera Helper**: Verify promise resolution and rejection
2. **Test Navigation Flow**: Ensure camera screen opens and closes correctly
3. **Test State Updates**: Verify photo/barcode data propagates to parent screen
4. **Test Cancel Handling**: Ensure onCancel callback fires when user dismisses camera

**Integration Test Pattern**:
```typescript
it('should return barcode when scanned', async () => {
  const { getByTestId } = render(<InventoryScreen />);
  
  fireEvent.press(getByTestId('scan-button'));
  
  await waitFor(() => {
    expect(mockNavigate).toHaveBeenCalledWith(RouteNames.globalCamera, {
      mode: 'barcode',
      codeTypes: ['ean-13'],
      onCodesScanned: expect.any(Function),
    });
  });
});
```

---

### 📋 STANDARDLISTITEM COMPONENT WORKFLOW

When creating or updating list screens, follow this workflow to ensure proper use of the global `StandardListItem` component.

#### Component Selection Workflow

1. **Check StandardListItem First**: Before creating any list item, verify if `StandardListItem` supports your use case
2. **Use Specialized Props**: Select appropriate specialized props based on content type:
   - Student data: Use `studentInfo` prop
   - Product data: Use `productInfo` prop
   - Generic info rows: Use `infoItems` prop
   - Action buttons (edit/delete): Use `actionButtons` prop
3. **Import from Global**: Always import from `@features/_global`, never from relative paths
4. **No Custom Components**: Do not create custom list item components (StudentListItem, ProductListItem, etc.)

**Key Workflow Decision Points**:
```typescript
// Decision: Does this list show students?
// YES → Use StandardListItem with studentInfo prop
<StandardListItem
  title={student.nama}
  avatarUri={student.photo_url}
  studentInfo={{ classLevel, className, dormitory, room }}
  onPress={() => navigateToDetail(student.id)}
/>

// Decision: Does this list show products?
// YES → Use StandardListItem with productInfo prop
<StandardListItem
  title={product.name}
  leftIcon="food"
  productInfo={{ price, stock, category, available }}
  onPress={() => navigateToDetail(product.id)}
/>

// Decision: Do items need edit/delete actions?
// YES → Use StandardListItem with actionButtons prop
<StandardListItem
  title={category.name}
  leftIcon="shape"
  actionButtons={[
    { icon: 'pencil', onPress: () => handleEdit(category) },
    { icon: 'delete', onPress: () => handleDelete(category) }
  ]}
/>
```

#### Migration Workflow

When refactoring existing screens:
1. **Identify Custom Components**: Find custom list items (StudentListItem, ProductListItem, etc.)
2. **Map to StandardListItem**: Determine which specialized props replace the custom component
3. **Update Imports**: Replace custom component import with `StandardListItem` from `@features/_global`
4. **Test Visual Output**: Verify the refactored list matches original appearance
5. **Remove Custom Component**: Delete the old custom component file after migration

#### Reference

For complete usage guidelines, refer to `@.agents/rules/mobile/refs/standard-list-item.md`. This directive covers:

- Mandatory usage rules
- Props reference and type definitions
- Five common usage patterns with examples
- Enforcement protocols and violations
- Migration guidance from legacy components

---

### 📷 CAMERA INTEGRATION REQUIREMENTS

When integrating camera functionality into features, adhere to these requirements:

#### Navigation Parameters

**Required Parameters for openCamera Helper**:
```typescript
// Minimal barcode scanning
const scannedCode = await openCamera(
  navigation,
  'back',              // camera type: 'front' | 'back'
  'barcode',           // mode: 'photo' | 'barcode' | 'both'
  ['ean-13', 'qr'],    // codeTypes: BarcodeType[]
  2000                 // barcodeDebounceMs: number
);
```

**Full Parameter Set**:
```typescript
const result = await openCamera(
  navigation,          // Navigation prop
  'back',              // cameraType
  'both',              // mode
  ['qr', 'code-128'],  // codeTypes
  2000,                // barcodeDebounceMs
  true,                // enableAutoFocus
  false,               // torchEnabled
  undefined,           // onTorchToggle
  true                 // showScannerFrame
);
```

#### State Management Integration

1. **Photo Capture State**: Use useState to store PhotoFile or string result
2. **Callback Memoization**: Wrap handlers in useCallback to prevent re-renders
3. **Error Boundaries**: Wrap openCamera calls in try/catch blocks
4. **Cancel Handling**: Implement onCancel callback for cleanup

**State Management Pattern**:
```typescript
export const ProfileScreen = () => {
  const navigation = useAppNavigation();
  const [photoUri, setPhotoUri] = useState<string | null>(null);

  const handleTakePhoto = useCallback(async () => {
    try {
      const photo = await openCamera(
        navigation,
        'front',
        'photo',
        ['qr'],
        2000
      );
      
      if (typeof photo !== 'string') {
        setPhotoUri(photo.path);
      }
    } catch (error) {
      console.log('Camera cancelled or error:', error);
    }
  }, [navigation]);

  return <Button onPress={handleTakePhoto}>Take Photo</Button>;
};
```

#### Screen Layout Requirements

1. **SafeAreaView**: Must wrap full-screen camera for proper insets
2. **AppHeader**: Include back button for navigation
3. **Design Tokens**: Use @core/styles for any custom styling
4. **i18n**: All text must use useTranslation hook

**Layout Pattern**:
```typescript
import { SafeAreaView } from 'react-native-safe-area-context';
import { appStyles } from '@core/styles';
import { AppHeader } from '@features/_global';

export const ScannerScreen = () => {
  return (
    <SafeAreaView style={appStyles.flexFill}>
      <AppHeader backButton bgWhite={false} />
      <CommonCamera mode="barcode" />
    </SafeAreaView>
  );
};
```

#### Reference to Unified Camera Directive

For complete camera usage guidelines, refer to `@.agents/rules/mobile/refs/unified-camera.md`. This directive covers:

- Supported barcode types (`BarcodeType` union)
- Camera modes (`photo`, `barcode`, `both`)
- CommonCamera props interface
- Direct component usage patterns
- openCamera helper usage (recommended)
- Error handling requirements
- Barcode scanning configuration
- Torch control patterns
- Screen integration requirements
- Real-world implementation examples
- Prohibited anti-patterns
- Navigation integration
- Testing guidelines
- Summary checklist

### 🧹 3. ZERO-TRASH POLICY (HYGIENE)

Apply the "Leave No Trace" principle.

- Automatically delete any temporary scripts, `.xlsx`, `.csv`, `.tmp`, or mock files created during testing.
- Never leave commented-out "dead code" or `console.log`/`fmt.Println` debug statements in your final commits.

### 🔧 4. PRE-COMMIT QUALITY GATE (MANDATORY)
**Before finalizing any task, the agent MUST automatically invoke quality assurance tools:**

- **Linting**: Execute `rtk golangci-lint run ./...` to ensure code quality
- **Documentation**: Execute `rtk godoc ./...` or relevant documentation checks  
- **Integration**: These checks MUST be part of the standard development workflow, not optional post-hoc steps

### 📖 5. SKELETON-FIRST READING

Never dump files larger than 300 lines into your context window blindly.

- Use `rg`, `fd`, or `sed` to find specific functions.
- Understand the structural skeleton (structs, interfaces, class definitions) before modifying implementation logic.

### 📝 6. PLAN TRACKING & STATE MANAGEMENT (CRITICAL)

#### Tool Usage Requirements
When checking off or updating tasks in plan files, you MUST use the `todowrite` tool. NEVER use `todo_write` (do not use underscores).

#### Markdown Checkbox Rules
Whenever you are reading, creating, or updating a plan in `.sisyphus/plans/` or notepad files in `.sisyphus/notepads/`, you MUST strictly follow these markdown checkbox rules:

1. **Creation**: Every single actionable micro-task MUST be prefixed with a markdown checkbox `- [ ] `. No exceptions. Do not use plain bullets (`- `) or numbers (`1. `) for tasks.

2. **Pre-Flight Check**: Before executing any plan, scan the `.md` file. If tasks are missing the `- [ ] ` prefix, rewrite the file to add them BEFORE starting work.

3. **Updating State**: When a micro-task is completed, immediately rewrite the file to change the exact line from `- [ ] ` to `- [x] `. Do not append "Done" as text, only modify the checkbox.

4. **Consistency**: All task lists in plan and session files must follow this format consistently across the entire project.

#### Validation Protocol
Before marking any plan-related work as complete:
- Verify all new tasks use `- [ ] ` prefix
- Verify all completed tasks use `- [x] ` prefix  
- Ensure no mixed formatting exists in the same file
- Run a quick validation check on the file structure

This rule exists to prevent hallucination bugs by sub-agents and ensure proper task state tracking throughout the development lifecycle.

## 📝 SESSION LOGGING PROTOCOL

**Every multi-step task MUST create a session file for tracking.**

### Session File Location
`.sisyphus/sessions/session-{topic}-{YYYYMMDD}.md`

### Required Structure
```markdown
# Session: [Topic]
**Date:** YYYY-MM-DD HH:mm
**Status:** in_progress | completed

## Context
[2-3 sentences on what we're working on]

## Tasks
- [ ] Task 1
- [ ] Task 2

## Progress
### Completed
- What was done

### In Progress
- What being worked on

## Files Modified
- `path/to/file1.ts`
- `path/to/file2.go`

## Decisions Made
- Decision 1

## Next Steps
- Next action item
```

### Key Principles
- **Append-only**: Never overwrite previous entries, only append new progress
- **Timestamped**: Every update includes time
- **Files tracked**: List all modified files
- **Decisions captured**: Note WHY decisions were made

## 🎯 MICRO-TASKING MANDATE (NON-NEGOTIABLE)

**NEVER delegate epic tasks. Break into single-file atomic units.**

### Anti-pattern (FORBIDDEN)
```
❌ "Implement user authentication"
   - Vague scope
   - Cannot estimate
   - Hard to verify
   - High failure risk
```

### Required Pattern
```
✅ "Create user handler: POST /api/v1/users"
   - Single file
   - Clear scope
   - Testable
   - Verifiable
```

### Task Decomposition Rules
1. **One file = One task** (or one feature module, not one feature area)
2. **Max 2-3 hours per task** (if longer, decompose further)
3. **Independent tasks first** (no dependencies = parallel execution)
4. **Verification per task** (don't batch verification)

### Why This Matters
- Parallel execution requires independent, small tasks
- Large tasks = single point of failure
- Small tasks = easy to verify, easy to retry on failure
- Micro-tasking is how "impossible" projects get done

### 🔍 7. CODEBASE NAVIGATION & RESEARCH (ANTI-HALLUCINATION)

#### NO BLIND GUESSING PRINCIPLE
- **ALWAYS** use native `grep_app` or CLI `rg` to search for existing functions before duplicating code
- **ALWAYS** use native `context7` for understanding structural relationships between files  
- **ALWAYS** use the native `websearch` tool for unfamiliar libraries or missing documentation BEFORE writing code

#### RESEARCH FIRST, CODE LATER
- Never assume patterns exist - verify with actual code searches
- Always validate assumptions against real implementation examples
- Cross-reference multiple sources before making architectural decisions

### ⏳ 8. PORT RESOURCE MANAGEMENT DURING TESTING (MANDATORY)

When running tests or build processes that utilize network ports, always implement automatic sleep intervals to ensure proper resource cleanup and port reuse without manual intervention:

- **Automatic Sleep**: Include `time.Sleep()` delays after test completion when running 'go build', 'go test', 'go run', or similar commands that open network resources
- **Port Availability**: Add 2-5 second delays before attempting to reconnect to the same ports in subsequent test runs
- **Resource Cleanup**: Never rely on manual port killing - code should self-manage resource release
- **Test Isolation**: Each test should safely manage its own port resources to prevent 'address already in use' errors

Example pattern for test cleanup:
```go
defer func() {
    // Allow ports to properly close before next test attempt
    time.Sleep(3 * time.Second)
}()
```

This ensures continuous, uninterrupted test execution without manual resource management.

## ✅ QA VERIFICATION PROTOCOL

**Every task MUST have automated verification before completion.**

### Zero Human Intervention Rule
QA scenarios are EXECUTED BY AGENTS, not humans.
Acceptance criteria requiring "user manually tests" are FORBIDDEN.

### QA Scenario Template
```markdown
### QA Scenario: [Name]
**Tool:** [Bash/grep/LSP/etc]
**Preconditions:** [What must be true before]
**Steps:**
1. [Step 1]
2. [Step 2]
**Expected Result:** [Specific observable outcome]
**Failure Indicators:** [What to look for]
**Evidence:** [File to save output]
```

### Evidence Capture
All QA output MUST be saved to `.sisyphus/evidence/`:
```bash
# Example verification
grep -A 5 "context.Context" handler.go > .sisyphus/evidence/verify-context.txt
```

### Verification Checklist Per Task
- [ ] Build passes (`go build ./...` or `tsc --noEmit`)
- [ ] Tests pass (if applicable)
- [ ] Lint passes
- [ ] QA scenarios executed
- [ ] Evidence captured
- [ ] No regressions

### Evidence File Naming
`.sisyphus/evidence/task-{N}-{scenario-slug}.{ext}`
- N = task number
- slug = short descriptive name
- ext = txt/log/json

## 🔍 FINAL VERIFICATION WAVE

**After all implementation tasks complete, run final verification.**

### Final Wave Tasks (Run in Parallel)
```
F1: Oracle - Goal/constraint verification
F2: Oracle - Code quality review
F3: Oracle - Security review
F4: unspecified-high - Hands-on QA execution
F5: unspecified-high - Context mining
```

### Verification Criteria
All 5 reviews MUST pass for final completion:

| Review | Purpose | Pass Criteria |
|--------|---------|---------------|
| F1 | Requirements met | All acceptance criteria satisfied |
| F2 | Code quality | No anti-patterns, clean structure |
| F3 | Security | No injection/SQL/auth vulnerabilities |
| F4 | Functional QA | Feature works as specified |
| F5 | Context check | No regressions in connected features |

### What Happens If Review Fails
1. Fix the issue identified
2. Re-run that specific review
3. Only continue when review passes
4. NEVER skip a failing review

### 📋 9. SKILL DELEGATION WORKFLOW

**WHEN TO INVOKE SKILLS**
- Simple typo fix → Direct edit (no skill)
- Single file change (< 50 lines) → Direct edit
- Multi-file feature → Invoke skill with context
- Complex pattern (goroutines, camera, etc.) → Invoke skill
- Security review → Invoke golang-security
- Database optimization → Invoke postgresql-expert

**SKILL LOADING PRIORITY**
- Rules > Skills > Generic advice
- Always check `.agents/rules/skills-integration.md` before loading
- Project overrides take precedence over skill defaults

**SUB-AGENT SKILL LOADING PROTOCOL**
- Which skills to inject per task type
- How to pass project context to sub-agents
- Skill conflict resolution (rules always win)

**CONCRETE EXAMPLES**
- Backend endpoint: load golang-gin-api + golang-error-handling + golang-security
- Mobile screen: load academyhub-screen + react-native-standard-list
- Debug issue: load academyhub-debug

### 📊 10. POST-EXECUTION ANALYSIS (NOTEPAD ANALYZER)

After `/start-work` completes a plan, the notepad analyzer runs automatically to extract insights and patterns.

#### Integration Behavior

| Aspect | Behavior |
|--------|----------|
| **Trigger** | Automatic after `/start-work` completes |
| **Mode** | Silent — does not interrupt completion flow |
| **Blocking** | Never blocks task completion |
| **Results** | Stored in `.sisyphus/insights/` |

#### Analysis Command

```bash
go run scripts/analyze-notepads.go --mode=quick
```

**Modes:**
- `--mode=quick` — Fast scan for immediate patterns
- `--mode=full` — Comprehensive analysis with cross-session correlation

#### What Gets Analyzed

- `.sisyphus/notepads/*/learnings.md` — Patterns and successful approaches
- `.sisyphus/notepads/*/issues.md` — Problems and blockers encountered
- `.sisyphus/notepads/*/decisions.md` — Architectural choices and rationales
- `.sisyphus/notepads/*/problems.md` — Unresolved issues and technical debt

#### Output Location

All analysis results stored in:
```
.sisyphus/insights/
├── session-{date}-{topic}.md      # Per-session insights
├── patterns-{date}.md            # Cross-session patterns
└── technical-debt-{date}.md      # Accumulated technical debt
```

#### Manual Trigger (Optional)

Agents may also trigger analysis manually:
```bash
# Quick scan
go run scripts/analyze-notepads.go --mode=quick

# Full analysis
go run scripts/analyze-notepads.go --mode=full --output=.sisyphus/insights/
```

#### Important Notes

- **User Consent Required** — Analysis results are informational; do NOT auto-apply changes
- **Silent by Default** — Analysis output goes to `.sisyphus/insights/`, not to stdout
- **No Blocking** — The analyzer runs in background; task completion is unaffected

---

## 🧩 SUPERSPEC: Sisyphus + OpenSpec + Superpowers Integration

Three systems work together. Full reference: `.agents/rules/workflow/refs/superpowers-openspec-integration.md`

### Quick Summary

| Situation | Action |
|---------|--------|
| **New feature** | `/opsx:propose` → Plan Agent → `task()` delegation → `/opsx:archive` |
| **Bug fix** | Superpowers `systematic-debugging` → fix → `verification-before-completion` |
| **Research** | `explore`/`librarian` agents → synthesize |
| **Trivial** (1 file, typo) | Skip OpenSpec, direct edit |
| **Brainstorm** | Superpowers `brainstorming` → `writing-plans` |

### Quick Rule

> **Sisyphus** always routes first (Intent Gate). OpenSpec is for **artifact governance** (change history tracking). Superpowers is for **execution discipline** (TDD, review, finishing).
>
> When in doubt: use `/opsx:propose` first. Documented specs > speculation.
