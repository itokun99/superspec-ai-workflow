# 🎯 Skills Integration Reference

> **Supreme Rule: Rules > Skills**
>
> When any skill's generic advice conflicts with project architectural rules, **RULES ALWAYS WIN**. Skills MUST adapt to project rules, never the reverse.
>
> **Config hierarchy:** `.agents/rules/` > `AGENTS.md` > `.agents/skills/` > platform config

---

## Skill Registry by Category

### Backend Skills (Go + frameworks)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `golang-gin-api` | Creating REST endpoints | MUST yield to project architecture. Apply Clean Architecture patterns (Handler→DTO→Service→Repo). |
| `golang-error-handling` | Error creation/wrapping/logging | Follow project error handling patterns (custom error types, middleware). |
| `golang-context` | `context.Context` usage | Extract auth claims securely from context. Always pass `context.Context` as first parameter to services. |
| `golang-security` | Security review/audit | Follow project RBAC/auth patterns. |
| `golang-concurrency` | Goroutines, channels, sync | Obey project file limits. Extract complex logic into separate packages. |
| `golang-lint` | Linting/golangci-lint | Run before commits. Follow project lint config. |
| `golang-documentation` | Godoc/README writing | Follow existing godoc comment patterns. |
| `golang-naming` | Go naming conventions | Yield to existing project naming patterns. |
| `golang-patterns` | Design patterns | Yield to project architecture. Never suggest bypassing established layers. |
| `golang-dependency-injection` | DI patterns | Use project's DI approach (manual constructor injection or DI framework). |
| `golang-data-structures` | Slice/map/pointer choices | Follow project patterns. |
| `golang-code-style` | Formatting/conventions | Yield to existing project import organization and formatting. |

### Mobile Skills (React Native / frameworks)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `react-native-best-practices` | RN performance optimization | Use project's component hierarchy and design tokens. No hardcoded values. |
| `vercel-react-native-skills` | RN patterns | Yield to project patterns. Use project's image components, not raw. |

### Database Skills (PostgreSQL)

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `postgresql-optimization` | PG-specific features | Use project-specific database connections for dev/prod queries. |
| `postgresql-expert` | PG admin/tuning | Same guardrails as above. Never modify schema directly — use migrations. |
| `database-migrations` | Schema changes | Follow project migration format. Use expand→migrate→contract pattern for breaking changes. |

### General Skills

| Skill | Trigger | Project Override |
|-------|---------|-----------------|
| `refactor` | Code refactoring | Preserve project architecture layers. Run lint after changes. |
| `frontend-design` | UI design generation | Follow project component library patterns. |
| `enhance-prompt` | Structuring complex tasks | Use BEFORE writing code for complex features. |
| `prompt-builder` | Prompt engineering | Use for planning multi-step implementations. |
| `documentation-writer` | Documentation | Follow existing project terminology. |
| `find-skills` | Discovering new skills | No project-specific overrides. |
| `verification-before-completion` | Final verification | Always run before claiming task complete. |

---

## Skill Invocation Patterns by Task Type

### Pattern A: Build Backend Endpoint
**Skills to load:** `golang-gin-api`, `golang-error-handling`, `golang-security`
**Cross-reference:** Project rules in `.agents/rules/`

**Required outputs:**
- [ ] Handler with DTO binding and appropriate error handling
- [ ] Service receiving DTOs (not domain models), framework-agnostic
- [ ] Repository interface in domain layer
- [ ] Repository implementation in data layer
- [ ] DTOs in dedicated package with validation
- [ ] Auth/RBAC permission setup
- [ ] Verification: `go build ./...` passes

### Pattern B: Build Mobile Screen
**Skills to load:** `frontend-design`, `visual-engineering`
**Cross-reference:** Project component guidelines

**Required outputs:**
- [ ] Screen component within file size limits (UI only)
- [ ] Business logic extracted to separate hooks/files
- [ ] Project design system components used (no raw primitives)
- [ ] Design tokens used (no hardcoded values)
- [ ] i18n strings added (if applicable)

### Pattern C: Database Migration
**Skills to load:** `database-migrations`, relevant DB skill
**Cross-reference:** Project migration conventions

**Required outputs:**
- [ ] Migration in project format (single file, timestamped)
- [ ] Idempotent with `IF NOT EXISTS`
- [ ] Expand→Migrate→Contract pattern for breaking changes
- [ ] Tested locally before committing

---

## Quick Skill Loading Guide

| Task | Primary Skill | Secondary Skills |
|------|--------------|------------------|
| Create Go handler | `golang-gin-api` | `golang-error-handling`, `golang-security` |
| Create Go service | `golang-patterns` | `golang-error-handling` |
| Create Go repository | `golang-pro` | `golang-data-structures` |
| Build UI screen | `frontend-design` | `visual-engineering` |
| Refactor code | `refactor` | Relevant lint skill |
| DB optimization | `postgresql-optimization` | - |
| Security audit | `golang-security` | - |

---

## Conflict Resolution Protocol

When a skill suggests code that violates project rules:

1. **Reject the skill's suggestion** — Project rules take precedence
2. **Apply the correct project pattern** — Reference `.agents/rules/`
3. **Document the override** — Note which rule took precedence and why
4. **Report to user** — If the conflict is significant, inform the user

**Common conflicts to watch for:**
- Skill suggests passing framework context to service → **Override**: Use standard `context.Context`
- Skill suggests inline DTOs → **Override**: Use separate DTO package
- Skill suggests hardcoded values → **Override**: Use design tokens / config
- Skill suggests non-project patterns → **Override**: Follow project conventions

---

## File Reference

- Rules: `.agents/rules/`
- Skills: `.agents/skills/` (on-demand)
- Plans: `.sisyphus/plans/` (READ-ONLY)
- Sessions: `.sisyphus/sessions/` (append-only)
