# AcademyHub Mobile Architecture Upgrade Plan

## TL;DR

> **Quick Summary**: Strictly upgrade the AI Workflow rule file `@.agents/rules/mobile.md` with 5 core architectural directives to prevent Fat Screens, memory leaks, inline-styling violations, and UI component leakages while preserving existing good rules.
> 
> **Deliverables**: 
> - Updated `@.agents/rules/mobile.md` file with 5 new directive sections
> - Preserved existing Import Organization, Typography/Spacing rules, and Jotai/MMKV patterns
> - Explicit examples and anti-patterns for each directive
> - Migration guidance for existing codebase violations
> 
> **Estimated Effort**: Medium
> **Parallel Execution**: NO - sequential (single file update)
> **Critical Path**: Task 1 → Task 2 → Task 3 → Task 4 → Task 5 → Task 6

---

## Context

### Original Request
User wants to upgrade the AI Workflow rule file `@.agents/rules/mobile.md` for the AcademyHub project with extremely strict, non-negotiable architectural guardrails without losing existing UI patterns.

### Interview Summary
**Key Discussions**:
- User provided 5 core directives to enforce: STRICT SEPARATION OF CONCERNS, IRONCLAD UI PURITY & ELEVATED MD3 DICTATORSHIP, PERFORMANCE & RE-RENDER SHIELDS, API MAPPING & TYPE SAFETY, TERMINAL COMMAND DISCIPLINE
- Must preserve existing good rules like Import Organization, Typography/Spacing rules, and Jotai/MMKV patterns
- Current mobile.md has good foundations but needs stricter enforcement language

**Research Findings**:
- Current codebase shows StudentListScreen.tsx (352 lines) and UnifiedDashboardScreen.tsx (773 lines) with extensive business logic in screen components
- unified-dashboard-sections.tsx has 1450 lines of business logic (critical violation)
- 26 files still use FlatList instead of FlashList
- StandardListItem.tsx has hardcoded status colors (#E3F2FD, #1976D2, etc.)
- Attendance hooks show good pattern for feature hooks that handle business logic
- Global components like StandardCard and StandardListItem are properly implemented otherwise
- Project has Jest test infrastructure but no actual test files

### Metis Review
**Identified Gaps** (addressed):
- Added explicit file size limits (Screens <300 lines, Hooks <400 lines)
- Included migration guidance section for existing violations
- Required design tokens even in global components (no hardcoded colors)
- Enforced FlashList with zero tolerance policy
- Clarified TanStack Query pattern preference (atomWithQuery + hooks)

---

## Work Objectives

### Core Objective
Upgrade the `@.agents/rules/mobile.md` file with 5 strictly enforced architectural directives that prevent common AI agent shortcuts while preserving all existing good rules and patterns.

### Concrete Deliverables
- Updated `@.agents/rules/mobile.md` file with enhanced structure and content
- 5 new primary directive sections at the top of the file
- Preservation of existing Import Organization section (lines 13-36 exactly as-is)
- Enhanced Design System and Elevated MD3 sections with stricter examples
- Explicit ✅ CORRECT and ❌ WRONG examples for each directive
- Migration guidance for existing codebase violations

### Definition of Done
- [ ] `@.agents/rules/mobile.md` file updated and saved
- [ ] All 5 core directives implemented with proper examples
- [ ] Existing good rules preserved exactly
- [ ] File size < 800 lines total
- [ ] All code examples are TypeScript valid
- [ ] No rule conflicts with backend.md patterns

### Must Have
- STRICT SEPARATION OF CONCERNS with Screen vs Hook responsibility matrix
- IRONCLAD UI PURITY with zero tolerance for inline styles
- PERFORMANCE & RE-RENDER SHIELDS with FlashList mandatory enforcement
- API MAPPING & TYPE SAFETY with proper TanStack Query + Jotai patterns
- TERMINAL COMMAND DISCIPLINE with yarn-only commands
- Explicit file size limits (Screens <300 lines, Hooks <400 lines)
- Migration guidance for existing violations

### Must NOT Have (Guardrails)
- Removal or significant alteration of existing Import Organization section
- Hardcoded values in any examples (all must use design tokens)
- FlatList usage in any code examples
- Rules that conflict with backend.md patterns
- File size exceeding 800 lines total
- Placeholders or incomplete examples

---

## Verification Strategy (MANDATORY)

> **ZERO HUMAN INTERVENTION** — ALL verification is agent-executed. No exceptions.
> Acceptance criteria requiring "user manually tests/confirms" are FORBIDDEN.

### Test Decision
- **Infrastructure exists**: YES (Jest configured)
- **Automated tests**: NO (not applicable for markdown rule file)
- **Framework**: None needed
- **If TDD**: Not applicable

### QA Policy
Every task MUST include agent-executed QA scenarios. Evidence saved to `.sisyphus/evidence/task-{N}-{scenario-slug}.{ext}`.

- **Rule File Verification**: Use Bash (grep, wc) to validate structure, content, and formatting
- **Code Example Validation**: Use TypeScript compiler to verify examples are valid

---

## Execution Strategy

### Sequential Execution (Single File)

Since this is a single file update, tasks must be executed sequentially to ensure proper structure and content flow.

```
Task 1: Setup and structure foundation
Task 2: Implement DIRECTIVE 1 - Separation of Concerns  
Task 3: Implement DIRECTIVE 2 - UI Purity & Elevated MD3
Task 4: Implement DIRECTIVE 3 - Performance & Re-render Shields
Task 5: Implement DIRECTIVE 4 - API Mapping & Type Safety
Task 6: Implement DIRECTIVE 5 - Terminal Command Discipline
Task 7: Add migration guidance and final touches
```

### Dependency Matrix
- **1**: — — 2, 3, 4, 5, 6, 7
- **2**: 1 — 3, 4, 5, 6, 7  
- **3**: 2 — 4, 5, 6, 7
- **4**: 3 — 5, 6, 7
- **5**: 4 — 6, 7
- **6**: 5 — 7
- **7**: 6 — Final Verification

---

## TODOs

> Implementation + Test = ONE Task. Never separate.
> EVERY task MUST have: Recommended Agent Profile + Parallelization info + QA Scenarios.
> **A task WITHOUT QA Scenarios is INCOMPLETE. No exceptions.**

- [ ] 1. Setup Mobile Rules File Structure and Foundation

  **What to do**:
  - Create the new mobile.md file structure with 5 primary directive sections at the top
  - Preserve the existing Import Organization section (lines 13-36) exactly as-is
  - Set up the document structure following backend.md style with clear section headers
  - Add file metadata (Last Updated date, version number)

  **Must NOT do**:
  - Alter the existing Import Organization section content
  - Remove any existing good content from the current mobile.md
  - Exceed 800 lines total file size

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: This is primarily a documentation task requiring clear, structured writing
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling and version tracking
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing
    - `quick`: Task requires careful preservation of existing content

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Tasks 2, 3, 4, 5, 6, 7
  - **Blocked By**: None (can start immediately)

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/backend.md` - Document structure with ✅ CORRECT/❌ WRONG examples
  - `@.agents/rules/mobile.md:13-36` - Import Organization section to preserve exactly

  **WHY Each Reference Matters**:
  - `backend.md` shows the enforcement pattern with clear examples that should be followed
  - The Import Organization section must be preserved exactly as it's a critical existing rule

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify file structure and preserved Import Organization section
    Tool: Bash (grep)
    Preconditions: New mobile.md file created
    Steps:
      1. grep -A 25 "## Import Organization (STRICT)" .sisyphus/drafts/mobile.md.temp
      2. Compare output with original mobile.md lines 13-36
      3. Verify all 5 directive section headers exist at the top
    Expected Result: Exact match of Import Organization section, all 5 directive headers present
    Failure Indicators: Missing lines, altered content, missing directive headers
    Evidence: .sisyphus/evidence/task-1-structure-verification.txt

  Scenario: Verify file size limit compliance
    Tool: Bash (wc)
    Preconditions: New mobile.md file created
    Steps:
      1. wc -l .sisyphus/drafts/mobile.md.temp
      2. Check line count is less than 800
    Expected Result: Line count < 800
    Evidence: .sisyphus/evidence/task-1-file-size-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}
  - [ ] Screenshots for UI, terminal output for CLI, response bodies for API

  **Commit**: YES
  - Message: `docs(mobile): setup mobile rules file structure and foundation`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 2. Implement DIRECTIVE 1 - STRICT SEPARATION OF CONCERNS (FAT SCREEN PREVENTION)

  **What to do**:
  - Add explicit Screen vs Hook responsibility matrix
  - Define file size limits (Screens <300 lines, Hooks <400 lines)
  - Provide ✅ CORRECT and ❌ WRONG examples for screen/hook separation
  - Include useEffect cleanup discipline with AbortController pattern
  - Specify business logic extraction patterns

  **Must NOT do**:
  - Allow screens to call services directly
  - Permit complex useEffect logic in screens
  - Allow more than two useState hooks in screens

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring clear architectural guidance
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Tasks 3, 4, 5, 6, 7
  - **Blocked By**: Task 1

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/backend.md` - Enforcement language patterns
  - `academyhub-mobile/src/features/attendance/hooks/use-attendance.ts` - Good feature hook example
  - `academyhub-mobile/src/features/student/screens/student-list-screen.tsx` - Bad screen example (has business logic)

  **WHY Each Reference Matters**:
  - `backend.md` provides the enforcement language template
  - `use-attendance.ts` shows proper feature hook implementation
  - `student-list-screen.tsx` demonstrates what NOT to do (business logic in screen)

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify Separation of Concerns directive content
    Tool: Bash (grep)
    Preconditions: Directive 1 section added to mobile.md
    Steps:
      1. grep -A 50 "## DIRECTIVE 1" .sisyphus/drafts/mobile.md.temp
      2. Verify ✅ CORRECT and ❌ WRONG examples present
      3. Verify file size limits specified (<300 lines for screens, <400 for hooks)
      4. Verify useEffect cleanup pattern documented
    Expected Result: All required content present with proper examples
    Failure Indicators: Missing examples, no file size limits, missing cleanup patterns
    Evidence: .sisyphus/evidence/task-2-separation-verification.txt

  Scenario: Verify enforcement language usage
    Tool: Bash (grep)
    Preconditions: Directive 1 section added
    Steps:
      1. grep -c "MUST:" .sisyphus/drafts/mobile.md.temp
      2. grep -c "MUST NOT:" .sisyphus/drafts/mobile.md.temp  
      3. grep -c "NEVER:" .sisyphus/drafts/mobile.md.temp
    Expected Result: At least 3 MUST/MUST NOT/NEVER statements in directive 1
    Evidence: .sisyphus/evidence/task-2-enforcement-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): implement directive 1 - separation of concerns`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 3. Implement DIRECTIVE 2 - IRONCLAD UI PURITY & ELEVATED MD3 DICTATORSHIP

  **What to do**:
  - Enforce zero tolerance for inline styles with explicit examples
  - Require design tokens even in global components (no hardcoded colors)
  - Strengthen Elevated MD3 rules with Surface + TouchableRipple patterns
  - Add NitroImage wrapper enforcement with proper error handling
  - Include Typography and Spacing rules with concrete examples

  **Must NOT do**:
  - Allow any inline styles (style={{ margin: 10 }})
  - Permit hardcoded colors, spacing, or typography values
  - Use raw Image from react-native or NitroImage directly

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring clear UI/UX guidance
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Tasks 4, 5, 6, 7
  - **Blocked By**: Task 2

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/mobile.md:38-67` - Existing Design System section
  - `@.agents/rules/mobile.md:69-171` - Existing Elevated MD3 section
  - `academyhub-mobile/src/features/_global/components/StandardCard.tsx` - Proper elevated component pattern
  - `academyhub-mobile/src/features/_global/components/StandardListItem.tsx` - List item pattern (needs color fix)

  **WHY Each Reference Matters**:
  - Existing sections provide the foundation to enhance
  - StandardCard shows proper elevated component implementation
  - StandardListItem demonstrates the pattern but needs color token enforcement

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify UI Purity directive content
    Tool: Bash (grep)
    Preconditions: Directive 2 section added to mobile.md
    Steps:
      1. grep -A 60 "## DIRECTIVE 2" .sisyphus/drafts/mobile.md.temp
      2. Verify ✅ CORRECT and ❌ WRONG examples for inline styles
      3. Verify design token usage examples for all properties
      4. Verify NitroImage wrapper usage examples
    Expected Result: All required content present with proper examples
    Failure Indicators: Missing examples, no design token enforcement, missing image wrapper rules
    Evidence: .sisyphus/evidence/task-3-ui-purity-verification.txt

  Scenario: Verify no hardcoded values in examples
    Tool: Bash (grep)
    Preconditions: Directive 2 section added
    Steps:
      1. grep -E "\{.*[0-9]+\}" .sisyphus/drafts/mobile.md.temp | grep -v "❌ WRONG"
      2. Check for hardcoded numbers in positive examples
    Expected Result: No hardcoded values in ✅ CORRECT examples
    Evidence: .sisyphus/evidence/task-3-no-hardcoded-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): implement directive 2 - ui purity and elevated md3`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 4. Implement DIRECTIVE 3 - PERFORMANCE & RE-RENDER SHIELDS (CRITICAL)

  **What to do**:
  - Enforce FlashList with zero tolerance policy (NEVER use FlatList)
  - Add React.memo requirements for all list item components
  - Include useCallback requirements for functions passed as props
  - Specify estimatedItemSize mandatory requirement for FlashList
  - Add useEffect cleanup discipline with AbortController patterns

  **Must NOT do**:
  - Allow FlatList usage in any scenario
  - Permit non-memoized list item components
  - Allow non-callback functions passed as props to children

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring clear performance guidance
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Tasks 5, 6, 7
  - **Blocked By**: Task 3

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/mobile.md:328-340` - Existing FlashList section
  - `@.agents/rules/mobile.md:342-354` - Existing React.memo section
  - `academyhub-mobile/src/features/student/components/student-list-item.tsx` - Good memoized component example

  **WHY Each Reference Matters**:
  - Existing sections provide foundation to strengthen with stricter enforcement
  - StudentListItem shows proper memoization pattern

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify Performance directive content
    Tool: Bash (grep)
    Preconditions: Directive 3 section added to mobile.md
    Steps:
      1. grep -A 50 "## DIRECTIVE 3" .sisyphus/drafts/mobile.md.temp
      2. Verify ✅ CORRECT and ❌ WRONG examples for FlashList vs FlatList
      3. Verify React.memo and useCallback examples
      4. Verify estimatedItemSize requirement documented
    Expected Result: All required content present with proper examples
    Failure Indicators: Missing examples, no FlashList enforcement, missing memoization rules
    Evidence: .sisyphus/evidence/task-4-performance-verification.txt

  Scenario: Verify zero tolerance for FlatList
    Tool: Bash (grep)
    Preconditions: Directive 3 section added
    Steps:
      1. grep -A 20 "NEVER use FlatList" .sisyphus/drafts/mobile.md.temp
      2. Verify strong enforcement language
    Expected Result: Clear "NEVER" statement with explanation
    Evidence: .sisyphus/evidence/task-4-flatlist-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): implement directive 3 - performance and re-render shields`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 5. Implement DIRECTIVE 4 - API MAPPING & TYPE SAFETY

  **What to do**:
  - Enforce atomWithQuery pattern for TanStack Query + Jotai integration
  - Add strict `any` ban with proper type alternatives
  - Include API response formatting requirements in Feature Hooks
  - Specify proper model usage from @core/models
  - Add type guard patterns for dynamic data

  **Must NOT do**:
  - Allow raw API JSON responses directly in UI
  - Permit `any` type usage
  - Allow direct service calls from screens

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring clear type safety guidance
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Tasks 6, 7
  - **Blocked By**: Task 4

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/mobile.md:427-448` - Existing TypeScript rules section
  - `academyhub-mobile/src/core/states/queries/student.ts` - Good query hook pattern
  - `academyhub-mobile/src/core/states/atoms/preferences.atom.ts` - Good atom pattern

  **WHY Each Reference Matters**:
  - Existing TypeScript rules provide foundation to strengthen
  - Query and atom patterns show proper integration approach

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify API Mapping directive content
    Tool: Bash (grep)
    Preconditions: Directive 4 section added to mobile.md
    Steps:
      1. grep -A 40 "## DIRECTIVE 4" .sisyphus/drafts/mobile.md.temp
      2. Verify ✅ CORRECT and ❌ WRONG examples for atomWithQuery vs useQuery
      3. Verify `any` ban with proper alternatives
      4. Verify API response formatting requirements
    Expected Result: All required content present with proper examples
    Failure Indicators: Missing examples, no type safety enforcement, missing formatting rules
    Evidence: .sisyphus/evidence/task-5-api-mapping-verification.txt

  Scenario: Verify strict any ban
    Tool: Bash (grep)
    Preconditions: Directive 4 section added
    Steps:
      1. grep -A 10 "NO \`any\` Type - EVER" .sisyphus/drafts/mobile.md.temp
      2. Verify strong enforcement language
    Expected Result: Clear prohibition with proper alternatives shown
    Evidence: .sisyphus/evidence/task-5-any-ban-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): implement directive 4 - api mapping and type safety`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 6. Implement DIRECTIVE 5 - TERMINAL COMMAND DISCIPLINE

  **What to do**:
  - Enforce `rtk` prefix for all verbose terminal commands
  - Specify yarn-only commands (no npm)
  - Add command examples for common development tasks
  - Include build and quality commands with proper prefixes

  **Must NOT do**:
  - Allow terminal commands without `rtk` prefix
  - Use npm commands instead of yarn
  - Include verbose commands without proper context

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring clear command guidance
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Task 7
  - **Blocked By**: Task 5

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `academyhub-mobile/AGENTS.md` - Existing terminal command examples
  - `academyhub-mobile/package.json:6-26` - Available yarn scripts

  **WHY Each Reference Matters**:
  - AGENTS.md shows the existing rtk command pattern
  - package.json provides the actual available commands

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify Terminal Command directive content
    Tool: Bash (grep)
    Preconditions: Directive 5 section added to mobile.md
    Steps:
      1. grep -A 20 "## DIRECTIVE 5" .sisyphus/drafts/mobile.md.temp
      2. Verify ✅ CORRECT and ❌ WRONG examples for rtk commands
      3. Verify yarn-only command examples
      4. Verify all commands have proper rtk prefix
    Expected Result: All required content present with proper examples
    Failure Indicators: Missing examples, no rtk prefix enforcement, npm commands present
    Evidence: .sisyphus/evidence/task-6-terminal-verification.txt

  Scenario: Verify rtk prefix usage
    Tool: Bash (grep)
    Preconditions: Directive 5 section added
    Steps:
      1. grep -c "rtk " .sisyphus/drafts/mobile.md.temp
      2. Verify count is at least 5
    Expected Result: At least 5 rtk-prefixed commands documented
    Evidence: .sisyphus/evidence/task-6-rtk-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): implement directive 5 - terminal command discipline`
  - Files: `.sisyphus/drafts/mobile.md.temp`
  - Pre-commit: `none`

- [ ] 7. Add Migration Guidance and Final Touches

  **What to do**:
  - Add migration guidance section for existing codebase violations
  - Include prioritized refactoring targets (unified-dashboard-sections.tsx, UnifiedDashboardScreen.tsx, etc.)
  - Add file size limits enforcement with specific numbers
  - Finalize document structure and ensure all sections flow properly
  - Move draft file to final location and clean up

  **Must NOT do**:
  - Exceed 800 lines total file size
  - Remove or alter existing good content
  - Create conflicting rules with backend.md

  **Recommended Agent Profile**:
  > Select category + skills based on task domain. Justify each choice.
  - **Category**: `writing`
    - Reason: Documentation task requiring comprehensive finalization
  - **Skills**: [`git-master`]
    - `git-master`: Needed for proper file handling and final commit
  - **Skills Evaluated but Omitted**:
    - `frontend-ui-ux`: Not needed for documentation writing

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Sequential
  - **Blocks**: Final Verification Wave
  - **Blocked By**: Task 6

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `@.agents/rules/backend.md` - Complete document structure
  - Current mobile.md file for existing good content to preserve
  - Metis findings for specific violation files to target

  **WHY Each Reference Matters**:
  - backend.md shows complete, well-structured rule file
  - Current mobile.md contains the content that must be preserved
  - Metis provided specific files with violations needing migration guidance

  **Acceptance Criteria**:

  **QA Scenarios (MANDATORY — task is INCOMPLETE without these):**

  ```
  Scenario: Verify migration guidance and final structure
    Tool: Bash (grep)
    Preconditions: Final mobile.md file created
    Steps:
      1. grep -A 30 "## Migration Guidance" .sisyphus/drafts/mobile.md.temp
      2. Verify specific file mentions (unified-dashboard-sections.tsx, etc.)
      3. Verify file size limits clearly specified
      4. Check total file size < 800 lines
    Expected Result: Migration guidance present with specific targets, file size compliant
    Failure Indicators: Missing migration guidance, no specific files mentioned, file size > 800
    Evidence: .sisyphus/evidence/task-7-migration-verification.txt

  Scenario: Verify final file completeness
    Tool: Bash (grep)
    Preconditions: Final mobile.md file created
    Steps:
      1. grep -c "## DIRECTIVE [1-5]" .sisyphus/drafts/mobile.md.temp
      2. grep -c "✅ CORRECT" .sisyphus/drafts/mobile.md.temp
      3. grep -c "❌ WRONG" .sisyphus/drafts/mobile.md.temp
    Expected Result: 5 directives, multiple correct/wrong examples present
    Evidence: .sisyphus/evidence/task-7-completeness-verification.txt
  ```

  **Evidence to Capture**:
  - [ ] Each evidence file named: task-{N}-{scenario-slug}.{ext}

  **Commit**: YES
  - Message: `docs(mobile): complete mobile rules with migration guidance and final touches`
  - Files: `@.agents/rules/mobile.md`
  - Pre-commit: `none`

---

## Final Verification Wave (MANDATORY — after ALL implementation tasks)

> 4 review agents run in PARALLEL. ALL must APPROVE. Rejection → fix → re-run.

- [ ] F1. **Plan Compliance Audit** — `oracle`
  Read the plan end-to-end. For each "Must Have": verify implementation exists (read file, curl endpoint, run command). For each "Must NOT Have": search codebase for forbidden patterns — reject with file:line if found. Check evidence files exist in .sisyphus/evidence/. Compare deliverables against plan.
  Output: `Must Have [N/N] | Must NOT Have [N/N] | Tasks [N/N] | VERDICT: APPROVE/REJECT`

- [ ] F2. **Code Quality Review** — `unspecified-high`
  Run `tsc --noEmit` + linter + `bun test`. Review all changed files for: `as any`/`@ts-ignore`, empty catches, console.log in prod, commented-out code, unused imports. Check AI slop: excessive comments, over-abstraction, generic names (data/result/item/temp).
  Output: `Build [PASS/FAIL] | Lint [PASS/FAIL] | Tests [N pass/N fail] | Files [N clean/N issues] | VERDICT`

- [ ] F3. **Real Manual QA** — `unspecified-high` (+ `playwright` skill if UI)
  Start from clean state. Execute EVERY QA scenario from EVERY task — follow exact steps, capture evidence. Test cross-task integration (features working together, not isolation). Test edge cases: empty state, invalid input, rapid actions. Save to `.sisyphus/evidence/final-qa/`.
  Output: `Scenarios [N/N pass] | Integration [N/N] | Edge Cases [N tested] | VERDICT`

- [ ] F4. **Scope Fidelity Check** — `deep`
  For each task: read "What to do", read actual diff (git log/diff). Verify 1:1 — everything in spec was built (no missing), nothing beyond spec was built (no creep). Check "Must NOT do" compliance. Detect cross-task contamination: Task N touching Task M's files. Flag unaccounted changes.
  Output: `Tasks [N/N compliant] | Contamination [CLEAN/N issues] | Unaccounted [CLEAN/N files] | VERDICT`

---

## Commit Strategy

- **1**: `docs(mobile): upgrade mobile rules with strict architectural guardrails`
  - Files: `@.agents/rules/mobile.md`
  - Pre-commit: `none`

---

## Success Criteria

### Verification Commands
```bash
# Verify structure and 5 directives exist
grep -c "## DIRECTIVE [1-5]" @.agents/rules/mobile.md
# Expected: 5

# Verify Import Organization section preserved exactly
diff -q <(sed -n '13,36p' @.agents/rules/mobile.md.original) <(grep -A 25 "## Import Organization (STRICT)" @.agents/rules/mobile.md)
# Expected: Files identical

# Verify no FlatList in examples
grep -c "FlatList" @.agents/rules/mobile.md
# Expected: 0 (in positive examples, can mention in anti-patterns)

# Verify enforcement language count
grep -c "MUST:" @.agents/rules/mobile.md
# Expected: > 10

# Verify file size
wc -l @.agents/rules/mobile.md
# Expected: < 800
```

### Final Checklist
- [ ] All "Must Have" present
- [ ] All "Must NOT Have" absent
- [ ] All 5 directives implemented with proper examples
- [ ] Existing good rules preserved exactly
- [ ] File size < 800 lines