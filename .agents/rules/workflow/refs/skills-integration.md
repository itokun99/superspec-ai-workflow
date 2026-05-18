# 🎯 SKILLS INTEGRATION MASTER MAP

> **Supreme Rule: Rules > Skills**
>
> When any skill's generic advice conflicts with AcademyHub architectural rules, **RULES ALWAYS WIN**. Skills MUST adapt to project rules, never the reverse.
>
> **Config hierarchy:** `.agents/rules/*/` > `AGENTS.md` > `.agents/skills/` > `.github/`

---

## 📋 Skill Registry by Category

### Backend Skills (Go + Gin + GORM)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `golang-gin-api` | Creating REST endpoints | MUST yield to Clean Architecture: Handler→DTO→Service→Repo. Never pass `gin.Context` to services. Use `c.Error(err)` for errors, never direct `c.JSON()`. |
| `golang-error-handling` | Error creation/wrapping/logging | MUST use `customerror` types (`NewBadRequestWithData`, `NewNotFound`, etc.) + `c.Error()` middleware pattern. Never return errors via `utils.HandleResponse`. |
| `golang-context` | `context.Context` usage | MUST extract JWT claims securely from context. Never trust request body for auth data. Always pass `context.Context` as first parameter to services. |
| `golang-security` | Security review/audit | MUST automatically generate RBAC permission seed data in `/internal/seeder/data/rbac-data.json` when securing endpoints. Tie to existing RBAC rules. |
| `golang-concurrency` | Goroutines, channels, sync | MUST obey 300-line file limit. Extract complex concurrency logic into `utils/` or `helper/` packages within same module. |
| `golang-lint` | Linting/golangci-lint | Use for quality assurance but MUST NOT override AcademyHub architectural rules. Run `rtk golangci-lint run ./...` before commits. |
| `golang-documentation` | Godoc/README writing | Use for documentation quality but MUST NOT override architectural rules. Follow existing godoc comment patterns. |
| `golang-naming` | Go naming conventions | Yield to existing AcademyHub naming patterns: `*_handler.go`, `*_service.go`, `*_repository.go`, `dto/*.go`. |
| `golang-patterns` | Design patterns | MUST yield to Clean Architecture. Never suggest bypassing DTO/service layers. Never suggest passing domain models to services. |
| `golang-pro` | Microservices/gRPC/CLI | Context extraction per AcademyHub auth patterns. 300-line limit applies. Use constructor injection for dependencies. |
| `golang-dependency-injection` | DI patterns | MUST use manual constructor injection (e.g., `NewUserService(repo domain.UserRepository)`). Wire/fx/dig NOT used. |
| `golang-data-structures` | Slice/map/pointer choices | GORM model patterns take precedence. 300-line limit applies. Prefer slices package for Go 1.21+. |
| `golang-code-style` | Formatting/conventions | Yield to existing AcademyHub import organization (std → third-party → internal platform → internal domain → internal handler → pkg). |

### Mobile Skills (React Native + Paper v5)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `react-native-best-practices` | RN performance optimization | MUST use FlashList (never FlatList). MUST use design tokens from `@core/styles` (never hardcoded values). MUST set `mode="flat"` on ALL Surface components. 300-line file limit enforced. |
| `react-native-standard-list` | List item rendering | MUST use `StandardListItem` from `@features/_global`. Never create custom list items (`StudentListItem`, `ProductListItem`, etc.). Use appropriate specialized props (`studentInfo`, `productInfo`, `infoItems`, `actionButtons`). |
| `vercel-react-native-skills` | RN patterns | AcademyHub uses React Native CLI (NOT Expo). Yield to AcademyHub component hierarchy: Surface + TouchableRipple + borderless. Use NitroImage (not raw Image). |
| `academyhub-component` | Creating UI components | MUST follow `.agents/rules/mobile/refs/ui-purity.md`. Surface `mode="flat"`, design tokens only, TouchableRipple `borderless`, 300-line limit. Use `@features/_global/components/image` wrapper. |
| `academyhub-service` | Creating API services | MUST use `/api/mobile/v1/` endpoints (NOT `/api/v1/`). MUST follow `atomWithQuery` pattern in `@core/states/queries/` (keys.ts + query.ts + index.ts). NEVER call services directly from screens. |
| `academyhub-crud` | Full CRUD features | MUST follow 5-layer clean arch (handler→dto→service→repo→domain). RBAC seeding required. 2-Step Upload Protocol for files. Bruno sync required. |
| `academyhub-screen` | Creating screens | MUST be <300 lines. Logic extracted to `useFeature` hooks in separate files. Use `GlobalDetailScreen` for detail views. Use `FormLayout` for forms. FlashList for lists. |
| `academyhub-debug` | Debugging RN issues | MUST use `react-native-debugger-mcp` BEFORE fixing. Never guess-fix. Follow systematic debug protocol. |

### Database Skills (PostgreSQL)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `postgresql-optimization` | PG-specific features | Use `pg-academyhub-local` for development queries. `pg-academyhub-dev` ONLY when explicitly commanded with "Check Dev DB". Never write to production without explicit authorization. |
| `postgresql-expert` | PG admin/tuning | Same guardrails as above. Never modify schema directly — use Goose migrations. Prefer `pg-academyhub-local` for all exploration. |
| `database-migrations` | Schema changes | MUST follow `.agents/rules/backend/refs/database-migrations.md`. Goose single-file format only. Use Expand→Migrate→Contract pattern. Idempotent with `IF NOT EXISTS`. |

### General Skills

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `refactor` | Code refactoring | MUST preserve Clean Architecture layers. Never flatten handler→dto→service→repo. 300-line limit applies. Use `rtk golangci-lint run ./...` after changes. |
| `frontend-design` | UI design generation | For `@academyhub-frontend` reference ONLY (READ-ONLY). Never modify frontend files. Use to understand UI workflows and API payload structures. |
| `enhance-prompt` | Structuring complex tasks | Use BEFORE writing code for complex features (ACID transactions, multi-entity flows, camera integration). |
| `prompt-builder` | Prompt engineering | Use for planning multi-step implementations. Structure logical sub-plans before coding. |
| `documentation-writer` | Documentation | MUST follow existing project terminology. Use `.agents/rules/backend/refs/code-style.md` naming conventions. Bilingual (EN + ID) for user-facing docs. |
| `find-skills` | Discovering new skills | No project-specific overrides. Use to find additional capabilities. |
| `bruno-api-testing` | API collection management | MUST follow `.agents/rules/bruno.md`. YAML format (NOT .bru). `/api/mobile/v1/` base URL. Auto JWT token assignment. File names must match Swagger summary text. |

---

## 🔗 Skill Invocation Patterns by Task Type

### Pattern A: Build Backend Endpoint
**Skills to load:** `golang-gin-api`, `golang-error-handling`, `golang-security`
**Cross-reference:**
- `.agents/rules/backend/refs/clean-architecture.md` - DTO isolation, repository interfaces
- `.agents/rules/backend/refs/code-splitting-error-handling.md` - Error handling, RBAC seeding
- `.agents/rules/backend/refs/http-response.md` - utils.HandleResponse usage

**Required outputs:**
- [ ] Handler with DTO binding and `c.Error()` error handling
- [ ] Service receiving DTOs (not domain models), framework-agnostic
- [ ] Repository interface in `internal/domain/`
- [ ] Repository implementation in `internal/repository/`
- [ ] DTOs in `internal/dto/` with validation tags
- [ ] RBAC permission seeds in `rbac-data.json`
- [ ] Bruno collection update in `academyhub-bruno/Mobile App/`

### Pattern B: Build Mobile Screen
**Skills to load:** `academyhub-screen`, `react-native-standard-list`
**Cross-reference:**
- `.agents/rules/mobile/refs/separation-of-concerns.md` - Screen <300 lines, logic in hooks
- `.agents/rules/mobile/refs/ui-purity.md` - Surface mode="flat", design tokens
- `.agents/rules/mobile/refs/standard-list-item.md` - Mandatory StandardListItem usage
- `.agents/rules/mobile/refs/global-components-bilingual.md` - GlobalDetailScreen, translations

**Required outputs:**
- [ ] Screen component <300 lines (UI only)
- [ ] Feature hook in separate `use*.ts` file (logic only)
- [ ] StandardListItem for lists with appropriate props
- [ ] Surface `mode="flat"` + TouchableRipple `borderless`
- [ ] Design tokens from `@core/styles` (no hardcoded values)
- [ ] Translations in both `en/{module}.json` and `id/{module}.json`
- [ ] Query module in `@core/states/queries/{module}/` (keys.ts + query.ts + index.ts)

### Pattern C: Build Mobile API Service
**Skills to load:** `academyhub-service`, `react-native-best-practices`
**Cross-reference:**
- `.agents/rules/mobile/refs/api-mapping.md` - atomWithQuery pattern, type safety
- `.agents/rules/mobile/refs/query-structure.md` - Standardized query module structure
- `.agents/rules/mobile/refs/separation-of-concerns.md` - API endpoint structure

**Required outputs:**
- [ ] Service in `@core/services/` with `/api/mobile/v1/` endpoints
- [ ] Query keys in `keys.ts` with `as const` assertions
- [ ] Query hooks in `query.ts` with proper staleTime/gcTime
- [ ] Barrel export in `index.ts` (2 lines only)
- [ ] Proper TypeScript interfaces (no `any`)
- [ ] Error handling with `showMessage` from `@features/_global`

### Pattern D: Debug Mobile Issue
**Skills to load:** `academyhub-debug`
**Cross-reference:**
- `.agents/rules/mobile/refs/debugging.md` - Mandatory debugging protocol

**Required protocol:**
1. Connect debugger: `react-native-debugger-mcp_getConnectedApps`
2. Inspect console: `react-native-debugger-mcp_readConsoleLogsFromApp`
3. Analyze state and component tree
4. Fix based on actual evidence, NOT assumptions
5. Never guess-fix without debugger evidence

### Pattern E: Create Bruno Collection
**Skills to load:** `bruno-api-testing`
**Cross-reference:**
- `.agents/rules/bruno.md` - File structure, naming, YAML format

**Required outputs:**
- [ ] YAML format (NOT .bru)
- [ ] Title Case file names matching Swagger summary
- [ ] `{{baseUrl}}/api/mobile/v1/{module}/{endpoint}` URL structure
- [ ] Bearer token auth for protected endpoints
- [ ] Request/response examples (success + error)
- [ ] `folder.yml` in each directory

### Pattern F: Database Migration
**Skills to load:** `database-migrations`, `postgresql-expert`
**Cross-reference:**
- `.agents/rules/backend/refs/database-migrations.md` - Goose format, patterns
- `.agents/rules/backend/refs/database-guardrails.md` - DB usage rules

**Required outputs:**
- [ ] Single-file format: `YYYYMMDDHHMMSS_description.sql`
- [ ] `-- +goose Up` and `-- +goose Down` sections
- [ ] Idempotent with `IF NOT EXISTS`
- [ ] Expand→Migrate→Contract pattern for breaking changes
- [ ] Tested in staging before production

---

## ⚡ Quick Skill Loading Guide

| Task | Primary Skill | Secondary Skills | Run in Background |
|------|--------------|------------------|-------------------|
| Create Go handler | `golang-gin-api` | `golang-error-handling`, `golang-security` | No (sequential) |
| Create Go service | `golang-patterns` | `golang-error-handling` | No |
| Create Go repository | `golang-pro` | `golang-data-structures` | No |
| Create mobile screen | `academyhub-screen` | `react-native-standard-list` | No |
| Create mobile service | `academyhub-service` | `react-native-best-practices` | No |
| Debug RN issue | `academyhub-debug` | - | No |
| Refactor Go code | `refactor` | `golang-lint` | No |
| DB optimization | `postgresql-optimization` | - | Yes |
| Security audit | `golang-security` | - | No |
| Add API docs | `bruno-api-testing` | - | No |

---

## 🛡️ Conflict Resolution Protocol

When a skill suggests code that violates project rules:

1. **Reject the skill's suggestion** — Project rules take precedence
2. **Apply the correct project pattern** — Reference the appropriate `.agents/rules/` file
3. **Document the override** — Note which rule took precedence and why
4. **Report to user** — If the conflict is significant, inform the user

**Common conflicts to watch for:**
- Skill suggests passing `gin.Context` to service → **Override**: Use `context.Context`
- Skill suggests inline DTO in handler → **Override**: Use separate `dto/` directory
- Skill suggests `FlatList` → **Override**: Use `FlashList` from `@shopify/flash-list`
- Skill suggests hardcoded colors → **Override**: Use design tokens from `@core/styles`
- Skill suggests custom list item component → **Override**: Use `StandardListItem`
- Skill suggests `/api/v1/` endpoint in mobile → **Override**: Use `/api/mobile/v1/`

---

## 📁 File Reference Quick Links

### Rules
- Backend: `.agents/rules/backend/main.md`
- Mobile: `.agents/rules/mobile/main.md`
- Workflow: `.agents/rules/workflow.md`
- Bruno: `.agents/rules/bruno.md`

### Skills
- Location: `.agents/skills/`
- Count: 31 skills across 6 categories

### Project Patterns
- Backend handlers: `academyhub-backend/internal/handler/`
- Backend services: `academyhub-backend/internal/service/`
- Mobile screens: `academyhub-mobile/src/features/{module}/screens/`
- Mobile services: `academyhub-mobile/src/core/services/`
- Mobile queries: `academyhub-mobile/src/core/states/queries/`

---

*Last Updated: 2026-04-29*
*Version: 1.0*
