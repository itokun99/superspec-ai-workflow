# Evidence-Based Verification Process

## Overview

Every task must include concrete evidence files for verification. Claims of completion alone are insufficient. Evidence provides:

- **Audit trail** for code review
- **Regression detection** through automated comparison
- **Accountability** for quality standards
- **Documentation** of actual vs expected behavior

Verification without evidence is speculation. Evidence transforms subjective claims into objective proof.

## Required Evidence File Locations

### Directory Structure

```
.sisyphus/evidence/
├── task-{N}-{description}.log      # For tasks from project plans
├── r{N}-{verification-type}.log    # For remediation tasks
├── feature-{name}-{check}.log      # For feature work
└── session-{date}-{topic}.log      # For session-specific verification
```

### Naming Conventions

| Task Type | Pattern | Example |
|-----------|---------|---------|
| Plan task | `task-{N}-{brief-desc}.log` | `task-5-endpoint-fix.log` |
| Remediation | `r{N}-{check-name}.log` | `r10-no-hardcoded-colors.log` |
| Code pattern | `r{N}-{pattern-name}.log` | `r11-debounce-useeffect.log` |
| Feature work | `feature-{name}-{check}.log` | `feature-finance-api-verification.log` |
| TypeScript | `tsc-{before|after}-{task}.log` | `tsc-before-refactor.log` |

### File Location Rules

- All evidence files live in `.sisyphus/evidence/`
- Use kebab-case for filenames
- Include task number when applicable
- Keep descriptions under 40 characters

## Evidence File Template

```markdown
# Task {N}: {Task Title}

**Date:** YYYY-MM-DD
**File Modified:** {relative/path/to/File.tsx}
**Author:** {name}

## Verification Command

```bash
{actual command that was run}
```

## Expected Result

{description of what should happen}

## Actual Result

{description of what actually happened}

## Evidence Output

```
{complete command output}
```

## Result: PASS / FAIL

## Notes

{additional context, caveats, or follow-up actions}
```

## Common Verification Patterns

### 1. Line Count Verification

Ensure files stay under the 300-line limit:

```bash
# Check single file
wc -l < src/features/screen/Screen.tsx
# Expected: ≤300 lines

# Check all screen files
find src/features -name "*Screen.tsx" -exec wc -l {} \; | grep -E "^\s*[3-9][0-9]{2}\s"
# Expected: empty output (no files over 300 lines)
```

### 2. TypeScript Error Verification

Verify zero errors in modified files:

```bash
# Check specific file
yarn tsc --noEmit 2>&1 | grep "Screen.tsx" | grep -c "error"
# Expected: 0

# Full type check with count
yarn tsc --noEmit 2>&1 | tee .sisyphus/evidence/tsc-{task}.log
grep -c "error TS" .sisyphus/evidence/tsc-{task}.log
# Expected: ≤73 (baseline)
```

### 3. Anti-pattern Detection

Check for prohibited code patterns:

```bash
# Check for hardcoded colors
grep -E "#[0-9a-fA-F]{6}" src/features/**/*.tsx
# Expected: empty

# Check for console.log statements
grep -rn "console.log" src/features/screen/
# Expected: empty (or only in development guards)

# Check for 'as any' type bypasses
grep -rn "as any" src/features/screen/
# Expected: empty

# Check for inline styles (should use design tokens)
grep -rn "style={{" src/features/screen/
# Expected: empty
```

### 4. API Endpoint Verification

Verify endpoint structure and prefixes:

```bash
# Verify endpoint uses correct prefix
grep -E "api/mobile/v1/endpoint" service.ts | grep -v "/module/"
# Expected: empty (all use module prefix)

# Count endpoint definitions
grep -c "export const.*Endpoint" service.ts
# Expected: matches number of endpoints

# Verify no hardcoded URLs
grep -E "http[s]?://" service.ts | grep -v "BASE_URL"
# Expected: empty
```

### 5. Import Verification

Check for correct import patterns:

```bash
# Check for direct nitro imports (should use wrapper)
grep -rn "from 'react-native-nitro-modules'" --include="*.tsx" src/
# Expected: only in core/libs/nitro-image.ts

# Check for proper design token imports
grep -L "from '@core/styles'" src/features/*/screens/*Screen.tsx
# Expected: empty (all screens import from core styles)
```

### 6. Test Verification

Verify test execution:

```bash
# Run tests and capture output
yarn test --coverage 2>&1 | tee .sisyphus/evidence/test-{task}.log

# Check for failures
grep -E "FAIL|failed" .sisyphus/evidence/test-{task}.log
# Expected: empty

# Verify coverage threshold
 grep "All files" .sisyphus/evidence/test-{task}.log
```

## Checklist by Task Type

### Screen Component Tasks

- [ ] Line count ≤300 (evidence: `wc -l` output)
- [ ] Zero hardcoded colors (evidence: `grep` for hex codes)
- [ ] Uses design tokens (evidence: imports from `@core/styles`)
- [ ] TypeScript clean in modified file (evidence: `tsc` output)
- [ ] No `console.log` (evidence: `grep` output)
- [ ] Proper debounce if search present (evidence: `grep useEffect`)

### API Service Tasks

- [ ] Correct endpoint prefix (evidence: `grep` output)
- [ ] Proper error handling (evidence: code review)
- [ ] No hardcoded URLs (evidence: `grep` output)
- [ ] TypeScript interfaces defined (evidence: file content)

### Refactoring Tasks

- [ ] Before state documented (evidence: `before-*.log`)
- [ ] After state verified (evidence: `after-*.log`)
- [ ] No regression in TypeScript errors (evidence: diff)
- [ ] Functionality preserved (evidence: test output)

### New Feature Tasks

- [ ] All new files ≤300 lines (evidence: `wc -l`)
- [ ] Zero anti-patterns (evidence: `grep` checks)
- [ ] Proper imports (evidence: import audit)
- [ ] Tests passing (evidence: test output)

## Automation Examples

### Pre-commit Hook

```bash
#!/bin/bash
# .git/hooks/pre-commit

# Check evidence directory exists
if [ ! -d ".sisyphus/evidence" ]; then
  echo "Error: No evidence directory found"
  exit 1
fi

# Check for recent evidence files (within last commit)
if ! find .sisyphus/evidence -name "*.log" -mtime -1 | grep -q .; then
  echo "Warning: No recent evidence files found"
fi

# Verify TypeScript
yarn tsc --noEmit || exit 1
```

### CI Pipeline Check

```bash
# Verify all remediation evidence exists
for i in {1..18}; do
  if [ ! -f ".sisyphus/evidence/r${i}-*.log" ]; then
    echo "Missing evidence: R${i}"
    exit 1
  fi
done

echo "All remediation evidence files present"
```

### Evidence Collection Script

```bash
#!/bin/bash
# scripts/collect-evidence.sh

TASK=$1
mkdir -p .sisyphus/evidence

# TypeScript check
yarn tsc --noEmit 2>&1 > ".sisyphus/evidence/${TASK}-tsc.log"

# Line count check  
find src/features -name "*Screen.tsx" -exec wc -l {} \; > ".sisyphus/evidence/${TASK}-lines.log"

# Anti-pattern check
grep -rn "console.log" src/features/ > ".sisyphus/evidence/${TASK}-console.log" 2>/dev/null || true

echo "Evidence collected in .sisyphus/evidence/${TASK}-*.log"
```

## Quality Standards

### Good Evidence

```markdown
# Task R11: Debounce Pattern Fix

**Date:** 2024-01-15
**File:** src/features/finance/screens/billing-list-screen.tsx

## Verification Command

```bash
grep -A5 "useEffect.*keyword" src/features/finance/screens/billing-list-screen.tsx
```

## Expected Result
useEffect with setTimeout and cleanup

## Actual Result
Pattern found with proper cleanup

## Evidence Output

```
useEffect(() => {
  const timer = setTimeout(() => {
    fetchData(keyword);
  }, 300);
  return () => clearTimeout(timer);
}, [keyword]);
```

## Result: PASS

## Notes
Fixed broken pattern where cleanup was returned from event handler.
```

### Bad Evidence

```markdown
Done. Fixed the debounce.
```

**Problems:**
- No date or file reference
- No command or output
- No verification of expected vs actual
- No proof the fix works

## References

- Pattern established in: finance-remediation plan (all waves)
- Precedent: 22 evidence files created during remediation
- Related: [Evidence-Based Verification](../evidence-based-verification.md) workflow
- See also: [Terminal Discipline](../../mobile/refs/terminal-discipline.md) for command logging
