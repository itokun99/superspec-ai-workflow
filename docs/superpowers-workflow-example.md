# Example: Superpowers Workflow Output

> **This is a DEMONSTRATION** of the AI agent workflow output when executing a task through the OpenCode + OMO + OpenSpec + Superpowers stack.

---

## Task Input

**User Request:** *"Add a new Finance > Expenditure category management feature to the mobile app"*

**Agent:** Sisyphus (OpenCode with OMO framework)
**Mode:** Ultrawork Mode
**Skills Loaded:** `academyhub-screen`, `academyhub-service`, `react-native-best-practices`, `golang-gin-api`, `golang-error-handling`

---

## Step 1: Intent Classification & Skill Loading

```
[INTENT GATE]
Surface Form: "Add feature X"
True Intent: Implementation (explicit)
Routing: plan → delegate

Skill Check (mandatory):
✅ academyhub-screen — applies (mobile screen creation)
✅ academyhub-service — applies (API service creation)
✅ golang-gin-api — applies (backend handler)
✅ golang-error-handling — applies (error patterns)

Loading skills... DONE
```

---

## Step 2: OpenSpec Propose Phase

```yaml
# /opsx:propose output (excerpt)
change:
  id: "change-002"
  title: "Finance Expenditure Category Management"
  layers: ["backend", "mobile"]
  
  proposal:
    overview: "CRUD for expenditure categories in Finance module"
    rbac:
      - role: admin
        permission: finance.expenditure_category
        level: full
      - role: finance_staff
        permission: finance.expenditure_category
        level: full
    
  specs:
    added:
      - endpoint: POST /api/mobile/v1/finance/expenditure-categories
        dto: CreateExpenditureCategoryRequest
        fields: [name, code, description, is_active]
      
      - endpoint: GET /api/mobile/v1/finance/expenditure-categories
        response: PaginatedExpenditureCategoryResponse
      
      - endpoint: PUT /api/mobile/v1/finance/expenditure-categories/:id
        dto: UpdateExpenditureCategoryRequest
      
      - endpoint: DELETE /api/mobile/v1/finance/expenditure-categories/:id
        rbac: finance.expenditure_category (full only)
    
    mobile:
      - screen: ExpenditureCategoryListScreen
        component: FlashList + StandardListItem
        features: [search, filter by status, add button]
      
      - screen: ExpenditureCategoryFormScreen
        component: FormLayout + TextInput + Switch
        mode: [create, edit]
      
      - hook: useExpenditureCategoriesQuery
        pattern: atomWithQuery
        keys: ["finance", "expenditure-categories"]
      
      - service: expenditureCategoryService.ts
        functions: [create, list, update, delete]
```

---

## Step 3: Parallel Exploration (Background Agents)

```
[BACKGROUND TASKS LAUNCHED]

Task 1: explore
  Goal: Find existing finance module patterns
  Search: finance service files, query patterns, list screens
  Result: Found 4 matching patterns in academyhub-mobile/src/features/finance/

Task 2: explore
  Goal: Find backend DTO patterns
  Search: existing category DTOs, handler structures
  Result: Found CategoryDTO pattern in dto/product.go

Task 3: librarian
  Goal: Verify TanStack Query v5 patterns
  Search: atomWithQuery latest patterns, query key conventions
  Result: Confirmed pattern matches AcademyHub conventions

Duration: 1m 52s (all parallel)
```

---

## Step 4: Plan Agent Analysis

```
[PROMETHEUS — Plan Builder]

Task Graph (parallel execution):
┌─────────────────────────────────────────────────────┐
│ Wave 1 (Independent)                                │
│ ├── Backend: Domain + DTO + Repo + Service + Handler│
│ └── Mobile: Query atom + Service + Screens          │
├─────────────────────────────────────────────────────┤
│ Wave 2 (Depends on Wave 1)                          │
│ ├── Bruno: API collection update                    │
│ └── Verification: Build + Type check + Manual QA    │
└─────────────────────────────────────────────────────┘

Skills per Task:
- Backend: golang-gin-api, golang-error-handling, golang-security
- Mobile: academyhub-screen, academyhub-service, react-native-best-practices
- Bruno: bruno-api-testing

Estimated Duration: 22-28 minutes
```

---

## Step 5: Delegated Execution (Parallel Sub-agents)

### Backend Agent (Sisyphus-Junior)
```
[DELEGATION] category="unspecified-high"
Skills: ["golang-gin-api", "golang-error-handling", "golang-security"]

Files Created:
✅ internal/domain/expenditure_category.go
✅ internal/dto/expenditure_category.go
✅ internal/repository/expenditure_category_repository.go
✅ internal/service/expenditure_category_service.go
✅ internal/handler/expenditure_category_handler.go
✅ migrations/20260118_add_expenditure_categories.sql

Verification:
✅ go build ./... — PASS (exit 0)
✅ golangci-lint run ./... — PASS (0 issues)
✅ go test ./internal/service/... — PASS (12/12)

Duration: 8m 34s
```

### Mobile Agent (Sisyphus-Junior)
```
[DELEGATION] category="visual-engineering"
Skills: ["academyhub-screen", "academyhub-service", "react-native-best-practices"]

Files Created:
✅ src/features/finance/screens/ExpenditureCategoryListScreen.tsx
✅ src/features/finance/screens/ExpenditureCategoryFormScreen.tsx
✅ src/features/finance/hooks/useExpenditureCategoryForm.ts
✅ src/features/finance/services/expenditureCategoryService.ts
✅ src/features/finance/states/queries/keys.ts
✅ src/features/finance/states/queries/query.ts
✅ src/features/finance/states/queries/index.ts

Verification:
✅ yarn tsc --noEmit — PASS (0 errors)
✅ StandardListItem usage — CONFIRMED
✅ Design tokens only — CONFIRMED
✅ atomWithQuery pattern — CONFIRMED
✅ <300 lines per screen — CONFIRMED (List: 187 lines, Form: 234 lines)

Duration: 14m 12s
```

### Bruno Agent (Sisyphus-Junior)
```
[DELEGATION] category="quick"
Skills: ["bruno-api-testing"]

Files Updated:
✅ academyhub-bruno/Mobile App/finance/expenditure-categories/
  ├── list.bru
  ├── create.bru
  ├── update.bru
  └── delete.bru

Verification:
✅ Collection opens in Bruno — PASS
✅ All endpoints have JWT auth — PASS
✅ YAML format valid — PASS

Duration: 3m 45s
```

---

## Step 6: Evidence Collection

```
[VERIFICATION — Evidence-Based]

Evidence Files Created:
📁 .sisyphus/evidence/change-002/
  ├── task-1-backend-build.log           (go build output)
  ├── task-1-backend-lint.json           (golangci-lint results)
  ├── task-1-backend-test.log            (go test -v output)
  ├── task-2-mobile-tsc.log              (tsc --noEmit output)
  ├── task-2-mobile-screenshot-ios.png   (manual QA)
  ├── task-2-mobile-screenshot-android.png (manual QA)
  ├── task-3-bruno-validation.txt        (collection check)
  └── verification-summary.md            (aggregated report)

All checks PASSED
```

---

## Step 7: Final Verification & Completion

```
[FINAL CHECKS]

Build Verification:
  Backend:  ✅ go build ./... (0 errors)
  Mobile:   ✅ yarn tsc --noEmit (0 errors)
  Frontend: N/A (no frontend changes)

Test Verification:
  Backend:  ✅ go test ./... (all pass)
  Mobile:   ✅ jest src/features/finance/ (all pass)

Manual QA:
  iOS:      ✅ List renders, search works, form submits
  Android:  ✅ Same as iOS
  RBAC:     ✅ Admin sees all, non-admin sees 403 on delete

Security Review:
  ✅ No SQL injection (parameterized queries)
  ✅ No XSS (all inputs validated)
  ✅ Proper RBAC checks on all endpoints
  ✅ No secrets committed

Code Quality:
  ✅ No hardcoded colors/spacing (mobile)
  ✅ Clean Architecture followed (backend)
  ✅ DTOs in separate files
  ✅ <300 lines per file
  ✅ Proper error wrapping (%w)

STATUS: ✅ ALL CHECKS PASSED
```

---

## Step 8: OpenSpec Archive

```bash
# /opsx:archive
Change change-002 archived successfully
  Location: openspec/changes/archive/change-002-finance-expenditure-category.md
  Duration: 24m 18s (total)
  Evidence: .sisyphus/evidence/change-002/
```

---

## Metrics Summary

| Metric | Value |
|--------|-------|
| Total Duration | 24m 18s |
| Parallel Agents | 3 (backend, mobile, bruno) |
| Files Created | 12 |
| Files Modified | 3 (navigation, router, rbac seed) |
| Lines of Code | ~1,850 |
| Test Cases | 12 (backend) + 8 (mobile) |
| Build Commands | 4 (all pass) |
| Manual QA Scenarios | 6 (all pass) |
| Retry Count | 1 (mobile screen needed touchRipple fix) |

---

## Key Workflow Patterns Demonstrated

### 1. Intent Gate
Every request goes through intent classification before any work begins:
- Research? → explore/librarian agents
- Implementation? → plan → delegate
- Bug fix? → systematic-debugging first
- Trivial? → direct edit

### 2. Skill Loading
MANDATORY skill check before any response:
- Backend work → `golang-gin-api`, `golang-error-handling`
- Mobile screen → `academyhub-screen`, `react-native-standard-list`
- Mobile service → `academyhub-service`, `react-native-best-practices`

### 3. Parallel Delegation
Independent tasks run simultaneously:
```
Wave 1: [Backend] + [Mobile]  ← parallel
Wave 2: [Bruno]               ← depends on Wave 1
Wave 3: [Verify]              ← depends on all above
```

### 4. Evidence-Based Verification
NO task is "done" without:
- Build output (exit code 0)
- Test results (all pass)
- Manual QA evidence (screenshots/descriptions)
- LSP diagnostics clean

### 5. Session Continuity
Sub-agents preserve context via `session_id`:
```
# First call
task(subagent_type="explore", ...)
→ returns session_id: "ses_abc123"

# Follow-up (preserves all context)
task(session_id="ses_abc123", prompt="Also check...")
```

### 6. Token Optimization
Three-layer optimization active throughout:
- **RTK:** `rtk go build ./...` instead of `go build ./...`
- **OMNI:** Filters verbose build output, keeps only errors
- **Caveman:** Compressed agent communication (~75% token savings)

---

## File Structure (Post-Execution)

```
academyhub/
├── .sisyphus/
│   ├── plans/
│   │   └── change-002-finance-expenditure-category.md
│   └── evidence/
│       └── change-002/
│           ├── task-1-backend-build.log
│           ├── task-2-mobile-tsc.log
│           └── verification-summary.md
│
├── openspec/
│   ├── changes/
│   │   └── change-002-finance-expenditure-category.md
│   └── specs/
│       └── expenditure-category-api.yaml
│
├── academyhub-backend/
│   └── internal/
│       ├── domain/expenditure_category.go
│       ├── dto/expenditure_category.go
│       ├── repository/expenditure_category_repository.go
│       ├── service/expenditure_category_service.go
│       └── handler/expenditure_category_handler.go
│
├── academyhub-mobile/
│   └── src/features/finance/
│       ├── screens/
│       │   ├── ExpenditureCategoryListScreen.tsx
│       │   └── ExpenditureCategoryFormScreen.tsx
│       ├── hooks/
│       │   └── useExpenditureCategoryForm.ts
│       ├── services/
│       │   └── expenditureCategoryService.ts
│       └── states/queries/
│           ├── keys.ts
│           ├── query.ts
│           └── index.ts
│
└── academyhub-bruno/
    └── Mobile App/finance/expenditure-categories/
        ├── list.bru
        ├── create.bru
        ├── update.bru
        └── delete.bru
```

---

## Conclusion

This example demonstrates the complete AI-driven development workflow:

1. **User Request** → Intent classification + skill loading
2. **OpenSpec Propose** → Structured change proposal with specs
3. **Parallel Exploration** → Context gathering via background agents
4. **Plan Agent** → Task decomposition with dependency graph
5. **Delegated Execution** → Domain-optimized sub-agents with skills
6. **Continuous Verification** → Build + test + manual QA at every step
7. **Evidence Collection** → All outputs archived for audit trail
8. **OpenSpec Archive** → Change finalized and documented

**Total human intervention:** 1 prompt ("Add expenditure category feature")
**Total AI execution:** 24 minutes, 12 files, 3 platforms, 0 errors

---

*This is an EXAMPLE output for demonstration purposes. It shows the structure and flow of the AI agent workflow but does not represent actual executed code.*
