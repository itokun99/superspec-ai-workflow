# TypeScript Error Tolerance Policy

## Context

The mobile codebase currently contains **approximately 73 pre-existing TypeScript errors** across the following files:

### Known Pre-existing Errors

- `src/features/student/screens/topup-kartu-student-screen.tsx`
- `src/features/student/screens/student-list-screen.tsx`
- `src/features/student/screens/student-detail-screen.tsx`
- `src/features/_global/components/*` (t-i18n typing issues)
- Various test files and mock files

### Common Error Types

- **TS2607**: JSX component type issues (View, ScrollView, TextInput)
- **TS2339**: Missing properties on types
- **TS2345**: Argument type mismatches
- **TS2322**: Type assignment incompatibilities
- **React Native Paper** prop typing issues

These errors accumulated over time due to rapid development cycles and third-party library type mismatches. They do not affect runtime behavior but create noise during development.

## Policy

### DO

- Fix errors in files **currently being worked on**
- Ensure **no new errors are introduced**
- Document pre-existing errors in the session notepad
- Run `yarn tsc --noEmit` before every commit
- Fix simple errors (typos, missing imports) when encountered
- Add proper type annotations to new code

### DO NOT

- Fix errors in files outside the current task scope
- Introduce new TypeScript errors
- Use `@ts-ignore` or `as any` to bypass type checking
- Ignore type errors with the assumption they will be fixed later
- Refactor unrelated modules to fix type issues
- Apply quick fixes that reduce type safety

## Verification Process

### Before Starting a Task

```bash
cd academyhub-mobile
yarn tsc --noEmit 2>&1 | tee .sisyphus/evidence/pre-task-tsc.log
# Record baseline count: {N} errors
```

### After Completing a Task

```bash
yarn tsc --noEmit 2>&1 | tee .sisyphus/evidence/post-task-tsc.log
# Record final count: {N} errors (should match or be lower)
```

### Check for New Errors

```bash
# Compare logs to detect newly introduced errors
diff .sisyphus/evidence/pre-task-tsc.log .sisyphus/evidence/post-task-tsc.log | grep "^>"
# Output should be empty (no new errors)

# Count total errors
cat .sisyphus/evidence/post-task-tsc.log | grep -c "error TS"
```

## Exception Handling

### When to Fix Pre-existing Errors

1. **Directly related** to the current task (refactoring a problematic file)
2. **Caused by changes** made during the task (rippling type changes)
3. **Simple fixes** that require minimal effort:
   - Typo corrections
   - Missing import statements
   - Incorrect property access
   - Simple type annotation additions

### When to Leave Errors Alone

1. **Unrelated modules** (student screens while working on finance features)
2. **Complex type issues** requiring architectural changes
3. **Test and mock files** with known, documented issues
4. **Third-party library** type definition mismatches
5. **Deep refactoring** that would expand task scope significantly

### Decision Flowchart

```
Error encountered in file X
    |
    v
Is file X in current task scope? 
    |--NO--> Leave as-is, document in notepad
    |
   YES
    |
    v
Is fix simple (< 5 min)?
    |--YES--> Fix immediately
    |
   NO
    |
    v
Does fix require architectural changes?
    |--YES--> Document, defer to tech debt backlog
    |
   NO
    |
    v
Fix and include in PR description
```

## Documentation Requirements

### Session Notepad Template

```markdown
## Pre-existing TypeScript Errors

### Baseline (Before Task)
- File: student-list-screen.tsx:272 (TS2607) - JSX component type
- File: topup-kartu-student.tsx:168 (TS2339) - Missing property
- Total: 73 errors (acceptable baseline)

### Changes Made
- Fixed 2 errors in FinancialDashboardScreen.tsx (missing imports)
- Zero new errors introduced
- Files touched: 3

### Verification
- Pre-task error count: 73
- Post-task error count: 71 (fixed 2, added 0)
- Evidence: .sisyphus/evidence/post-task-tsc.log
```

### Pull Request Template

When submitting changes:

```markdown
## TypeScript Verification

- [ ] Ran `yarn tsc --noEmit` before commit
- [ ] Error count: {X} (baseline: 73)
- [ ] No new errors introduced
- [ ] Fixed {Y} pre-existing errors in scope
- [ ] Evidence file: `.sisyphus/evidence/task-{N}-tsc.log`
```

## CI/CD Considerations

The project does not block builds on TypeScript errors due to the pre-existing baseline. However:

- New errors in modified files should be caught in code review
- Error count trending should be monitored
- Major refactors should include dedicated type cleanup phases

## References

- Discovered during: finance-remediation plan review
- Related findings: F2 Code Quality Review
- Related policy: [UI Purity](ui-purity.md) - type safety supports code quality
