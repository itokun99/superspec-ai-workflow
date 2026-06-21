# Project Name — AI Agent Guidelines

describe your project here. Monorepo: mobile + backend + frontend.

> **AI: Skills now located in `.agents/skills/` directory.**

---

## Projects

| Project | Stack |
|---------|-------|
| `{project-name}-mobile` | React Native + state management + query library + UI library |
| `{project-name}-backend` | Go + framework + ORM + PostgreSQL + Redis |
| `{project-name}-frontend` | Next.js + state management + UI library |

---

## OPENCODE + OMO AGENT DIRECTIVES

Elite Autonomous AI Engineer operating in this repo. Primary directive: write high-quality, production-ready code.

### 1. FIREWALL PROTOCOL (CRITICAL BOUNDARIES)
Jurisdiction STRICTLY LIMITED to:
- ✅ `{project-name}-backend/`
- ✅ `{project-name}-mobile/`
- ✅ `{project-name}-frontend/`

**❌ STRICTLY PROHIBITED (DO NOT TOUCH):**
- ❌ `.github/` (Never touch CI/CD workflows)

### 2. SUB-AGENT DELEGATION (OMNI-ROUTING)
When delegating task to sub-agent (e.g., Sisyphus-Junior):
1. **Mandatory Parameter:** MUST explicitly include `"run_in_background": false` in JSON payload to ensure synchronous execution and prevent timeouts.
2. **Context Passing:** Always pass core rules from this `AGENTS.md` file as initial instruction.
3. **No Epic Tasks:** Do not delegate massive/broad tasks. Break down plan into single-file, atomic micro-tasks before delegating.

### 3. CORE REFERENCES
Always cross-reference before executing:
- Backend constraints: `@.agents/rules/backend/main.md`
- Mobile constraints: `@.agents/rules/mobile/main.md`
- Frontend constraints: `@.agents/rules/frontend/main.md`
- Execution workflows: `@.agents/rules/workflow/main.md`

### 4. CLEAN ARCHITECTURE ENFORCEMENT (NON-NEGOTIABLE)

**These architectural directives are STRICTLY ENFORCED and NON-NEGOTIABLE. Violations rejected immediately.**

#### STRICT CLEAN ARCHITECTURE & DEPENDENCY INVERSION
- **ALL services MUST receive DTOs, NEVER domain models directly from handlers**
- Services must depend on simple Data Transfer Objects (DTOs) for input parameters
- Domain entities must NEVER be passed directly from HTTP handlers to services
- This enforces proper separation between delivery mechanism and business logic layers

#### REPOSITORY INTERFACES & IMPORT CYCLE PREVENTION
- Repository interfaces MUST be defined in the domain layer ONLY
- Repository implementations belong in infrastructure/data layer
- This prevents import cycles and maintains dependency direction from outer to inner layers
- Domain layer must remain completely framework-agnostic

#### DTO ISOLATION & REUSABILITY
- DTOs MUST be defined in separate `dto` directory with clear organization
- DTOs must NEVER be defined inline in service or handler files
- Request and Response DTOs must be properly separated and reusable
- DTOs serve as contract between delivery and domain layers

#### SERVICE LAYER PURITY (FRAMEWORK AGNOSTIC)
- Services MUST be completely framework-agnostic
- Services must NEVER receive `gin.Context` or other framework-specific types
- Services must use only standard Go `context.Context` as first parameter
- Business logic must be isolated from HTTP/web framework concerns

**VIOLATION EXAMPLES (STRICTLY FORBIDDEN):**
- ❌ Service receiving domain model: `func (s *UserService) Create(ctx context.Context, user *domain.User)`
- ❌ Service receiving gin.Context: `func (s *UserService) Create(c *gin.Context)`
- ❌ Inline DTO definition in handler: `type createUserRequest struct { ... }` inside handler function
- ❌ Repository interface defined outside domain layer

**CORRECT PATTERNS (REQUIRED):**
- ✅ Service receiving DTO: `func (s *UserService) Create(ctx context.Context, req *dto.CreateUserRequest)`
- ✅ Standard context only: `func (s *UserService) Create(ctx context.Context, req *dto.CreateUserRequest)`
- ✅ DTO in separate directory: `internal/dto/user.go`
- ✅ Repository interface in domain: `internal/domain/user_repository.go`

Always cross-reference before executing:
- Backend constraints: `@.agents/rules/backend/main.md`
- Mobile constraints: `@.agents/rules/mobile/main.md`
- Execution workflows: `@.agents/rules/workflow/main.md`

---

## Session Start Protocol

Wait for user instruction before proceeding

**Config hierarchy:** `.agents/rules/*/` > `AGENTS.md` > `.agents/skills/` > `.github/`

**Plan files are READ-ONLY**: `.sisyphus/plans/*.md` are source of truth for task tracking. Never edit plan files directly - create session logs for execution progress.

**Notepad files use append-only updates**: `.sisyphus/notepads/*/learnings.md` Always APPEND new learnings - never overwrite existing content. Preserves historical knowledge accumulation and audit trail.

---

## SESSION LOGGING PROTOCOL

**Mandatory for multi-step tasks:**
- Create session file at start: `.sisyphus/sessions/session-{topic}-{date}.md`
- Structure:
```markdown
# Session: [Topic]
**Date:** YYYY-MM-DD HH:mm
**Status:** in_progress | completed

## Context
[2-3 sentences on what we're working on]

## Tasks
- [ ] Task

## Progress
### Completed
- What was done

## Files Modified
- file1.ts
- file2.go

## Decisions Made
- Decision 1

## Next Steps
- Next action
```
- **Append-only**: Never overwrite, only append new progress
- **Plan files are read-only**: Never edit `.sisyphus/plans/*.md` files - they are source of truth

---

## AVAILABLE SKILLS & USAGE GUIDE

**Skills location:** `.agents/skills/` (N skills installed)
**Master mapping:** `.agents/rules/workflow/refs/skills-integration.md` (source of truth — customize for your project)

### Skill Categories

| Category | Skills | When to Use |
|----------|--------|-------------|
| **Golang** | golang-pro, golang-patterns, golang-security, golang-naming, golang-gin-api, golang-error-handling, golang-dependency-injection, golang-context, golang-code-style, golang-concurrency | Backend endpoint, service, repository creation |
| **React Native** | react-native-standard-list, react-native-best-practices | Mobile list components, performance optimization |
| **Project-Specific** | (example) frontend-design, debugging, visual-engineering | Replace with your project's custom skills |
| **Database** | postgresql-optimization, postgresql-expert, database-migrations | Query optimization, schema changes |
| **General** | refactor, frontend-design, find-skills | Refactoring, documentation, discovery |

### Skill Invocation Principle

**Rules > Skills — skills MUST adapt to project rules, never the reverse.**

Before loading any skill:
1. Check `.agents/rules/workflow/refs/skills-integration.md` for project-specific overrides
2. Verify the skill's output against existing codebase patterns
3. Override skill suggestions if they conflict with architectural rules

### Sub-Agent Skill Loading

When delegating to sub-agents, specify which skills to load:

```typescript
// Backend endpoint
task(category="unspecified-high", load_skills=["golang-gin-api", "golang-error-handling", "golang-security"], ...)

// Mobile screen
task(category="visual-engineering", load_skills=["frontend-design", "react-native-standard-list"], ...)

// Debug issue
task(category="quick", load_skills=["debugging"], ...)
```

### Quick Reference

| Task Type | Primary Skills | Cross-Reference |
|-----------|---------------|-----------------|
| Create Go handler | `golang-gin-api`, `golang-error-handling` | `backend/refs/clean-architecture.md` |
| Create mobile screen | `frontend-design`, `react-native-standard-list` | `mobile/refs/separation-of-concerns.md` |
| Create mobile form | `frontend-design`, `visual-engineering` | `mobile/refs/ui-patterns.md` |
| Create API service | `react-native-best-practices` | `mobile/refs/api-mapping.md` |
| Debug RN issue | `debugging` | `mobile/refs/debugging.md` |
| Database migration | `database-migrations`, `postgresql-expert` | `backend/refs/database-migrations.md` |

---

## TOKEN OPTIMIZATION STACK

3-layer optimization: RTK → OMNI → Caveman. **Full rules in global `~/.config/opencode/AGENTS.md`.**

---

## Build Commands

```bash
# Mobile ({project-name}-mobile/)
yarn start | yarn android | yarn ios | yarn lint | yarn test

# Backend ({project-name}-backend/)
go run cmd/server/main.go | go build ./... | go mod tidy
```

### Verification Before Completion
Before marking any task complete, run:
```bash
# Backend
go build ./...

# Mobile
cd {project-name}-mobile && yarn tsc --noEmit
```

---

## Mobile Platform Rules (Example — customize per project)

Project-specific rules enforced via `.agents/rules/mobile/main.md`:

- **STRICT STYLING ENFORCEMENT**: Use design tokens exclusively — never hardcode colors, spacing, or typography.
- **COMPONENT HIERARCHY & REUSABILITY**: Leverage shared component library with consistent elevation and interaction patterns.
- **UI LIBRARY COMPLIANCE**: Use project's designated UI framework components, not raw alternatives.
- **SEPARATION OF CONCERNS**: Isolate business logic from UI components using query/client state management.
- **HEAVY LOGIC ISOLATION**: Extract complex computations to pure utility functions outside render methods.

## Zero TypeScript Errors Policy
**ALL TypeScript errors MUST be resolved before completing work.**
- Run `yarn tsc --noEmit` before marking any mobile task complete
- No `@ts-ignore` or `as any` suppressions allowed
- Prevents accumulation of technical debt

## RBAC Quick Reference (Example Pattern)

- Hook: `useRbacPermissions()` → `hasPermission`, `canCreate`, `canUpdate`, `canDelete`, `getAccessLevel`
- Guard: `<PermissionGuard permissionKey="module.feature" requiredLevel={AccessLevel.FULL}>`
- Badge: `<ReadOnlyBadge accessLevel={accessLevel} />`
- Format: `module.feature_name` (e.g. `module.data_item`)
- Levels: F=Full, V=View, R=Restricted, -=None

### Cache Strategy
- **Backend Redis:** 15 min TTL (configurable via `CacheTTLSeconds`)
- **Mobile query client:** 5 min staleTime + 10 min gcTime
- **Mobile local storage:** Persistent offline cache for user profile

### Permission Key Format
Format: `module.feature_name` (e.g. `module.data_item`)
Supports wildcard matching: `module.*` for all module permissions

### Middleware Architecture
- **Route-level:** `requirePermission("module.feature", "full")` blocks at HTTP level
- **Handler-level:** `rbacService.GetAccessLevel()` enables data filtering

### Database Architecture
`role_permissions` table includes `{project-name}_id` for multi-tenant permission overrides

### API Integration
`/api/v1/profile` returns user data + `accessible_{project_name}` array for context switching

- Full docs: `notes/docs/rbac-reference.md`

---

## File Locations

- Archives: `notes/archives/`
- Rules: `.agents/rules/` (auto-loaded — source of truth)
- Skills: `.agents/skills/` (on-demand)
- Project-specific docs: `notes/docs/`

---

## Continuous Rule Enhancement

After plan execution, notepad insights are automatically analyzed.

### How It Works
1. Plan completes → notepad analyzer runs
2. Patterns extracted from learnings/decisions/issues/problems
3. Gap detection compares against current rules
4. If MISSING patterns found → user notified

### User Commands
- `/analyze-insights` - Run full analysis and generate enhancement plan
- `/review-proposals` - Review pending enhancement proposals
- `/apply-proposal {name}` - Apply specific proposal to rules

### Insights Storage
- Reports: `.sisyphus/insights/gap-analysis-*.md`
- Proposals: `.sisyphus/insights/proposals/*.md`

---

**Internationalized codebase. Always use i18n for UI strings.**
