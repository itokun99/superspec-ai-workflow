# 🗄️ BACKEND DIRECTIVES (@academyhub-backend/)

### 🏛️ SUPREME LAW OVERRIDE (MANDATORY)
**The AcademyHub Architectural Rules ALWAYS OVERRIDE any generic advice or code patterns suggested by AI skills, including the 9 newly added skills.** If a skill suggests standard patterns that conflict with AcademyHub Clean Architecture, the agent MUST follow AcademyHub rules exclusively.

### 1. ARCHITECTURE & STANDARDS
- All backend work must be confined to the `@academyhub-backend/` directory.
- Follow the established Separation of Concerns (e.g., Handlers, Services, Repositories).
- **Context Cancellation:** Ensure all external calls (DB, APIs) implement strict `context.WithCancel` or timeouts. ALWAYS `defer cancel()`.

### 2. DATA VALIDATION
- Never trust client input. Implement strict validation at the DTO/Request layer.
- Ensure correct JSON mapping and struct tags.

### 3. PORT RESOURCE MANAGEMENT DURING TESTING
- When running tests or build processes that utilize network ports (e.g., `go test`, `go run`, integration tests), always implement automatic sleep intervals to ensure proper resource cleanup.
- Include 2-5 second `time.Sleep()` delays after test completion to allow ports to properly close before reuse.
- Never require manual process killing - tests should self-manage resource release to enable continuous execution.
- This prevents "address already in use" errors during automated testing and development workflows.

### 🧠 INTEGRATED AI SKILL DIRECTIVES (ACADEMYHUB-SPECIFIC ADAPTATIONS)
**The following AI skills have been integrated with AcademyHub-specific adaptations:**

#### **GOLANG SKILLS INTEGRATION**
- **`golang-gin-api` & `golang-context`**: When building endpoints, MUST yield to Clean Architecture (Handler → DTO → Service → Repo). Context extraction MUST securely pull JWT claims (Student ID / Partner ID) from context, never trusting request bodies for auth data. Never pass `gin.Context` to services.
- **`golang-error-handling`**: MUST adapt to global middleware pattern. All errors MUST be passed via `_ = c.Error(err)` instead of direct `c.JSON(500)` responses. Use `customerror` types (`NewBadRequestWithData`, `NewNotFound`, etc.).
- **`golang-security`**: MUST automatically generate RBAC permission seed data in `/internal/seeder/data/rbac-data.json` whenever securing endpoints. Tie directly to existing RBAC rules.
- **`golang-concurrency`**: Goroutines/channels MUST strictly obey 300-line file limit. Extract complex concurrency logic into `utils` or `helper` packages within same module.
- **`golang-lint` & `golang-documentation`**: Use for quality assurance but MUST NOT override AcademyHub architectural rules. Run `rtk golangci-lint run ./...` before commits.
- **`golang-naming`**: Yield to existing AcademyHub naming patterns: `*_handler.go`, `*_service.go`, `*_repository.go`, `dto/*.go`.

#### **JSON FIELD NAMING CONVENTION**
- **Use English field names with snake_case JSON tags** (e.g., `birth_date`, `phone_number`, `created_at`)
- **Use camelCase for Go struct field names** (e.g., `BirthDate`, `PhoneNumber`)
- **Indonesian field aliases (deprecated)** should use `omitempty` and be marked with `@deprecated` in comments
- **Backward compatibility**: During API migrations, support BOTH old Indonesian field names AND new English field names via dual JSON tags
- **`golang-patterns`**: MUST yield to Clean Architecture. Never suggest bypassing DTO/service layers. Never suggest passing domain models to services.
- **`golang-pro`**: Context extraction per AcademyHub auth patterns. 300-line limit applies. Use constructor injection for dependencies.
- **`golang-dependency-injection`**: MUST use manual constructor injection (e.g., `NewUserService(repo domain.UserRepository)`). Wire/fx/dig NOT used.
- **`golang-data-structures`**: GORM model patterns take precedence. 300-line limit applies. Prefer slices package for Go 1.21+.
- **`golang-code-style`**: Yield to existing AcademyHub import organization (std → third-party → internal platform → internal domain → internal handler → pkg).

#### **DATABASE SKILLS INTEGRATION**
- **`postgresql-optimization`**: Use `pg-academyhub-local` for development queries. `pg-academyhub-dev` ONLY when explicitly commanded with "Check Dev DB". Never write to production without explicit authorization.
- **`postgresql-expert`**: Same guardrails as above. Never modify schema directly — use Goose migrations. Prefer `pg-academyhub-local` for all exploration.
- **`database-migrations`**: MUST follow `refs/database-migrations.md`. Goose single-file format only. Use Expand→Migrate→Contract pattern. Idempotent with `IF NOT EXISTS`.

#### **PROMPT ENGINEERING SKILLS INTEGRATION**
- **`enhance-prompt` & `prompt-builder`**: For complex tasks (like ACID transactions), MUST use these skills to structure logical sub-plans BEFORE writing code.

## 🛡️ RBAC SERVICE LAYER ENFORCEMENT (NON-NEGOTIABLE)

Backend service layer checks permissions, NOT just middleware:
- Middleware handles HTTP-level blocking (401/403)
- Service layer enables DATA-LEVEL filtering (row-level security)

**Pattern:**
```go
accessLevel, err := rbacService.GetAccessLevel(ctx, userID, permissionKey, academyhubID)
if accessLevel == "restricted" {
    // Return limited data only
    students, err = repo.FindByParentID(ctx, userID, academyhubID)
}
```

**Why this matters:**
- Centralized permission logic for reuse
- Enables data-level filtering, not just request blocking
- Service methods work without middleware context
- Testable in isolation

**Service layer MUST:**
- Accept `context.Context` as first parameter (never `gin.Context`)
- Check permissions via `rbacService.GetAccessLevel()`
- Filter query results based on access level (restricted/view)
- Never bypass permission checks for "simplicity"

## 🔒 DISTRIBUTED RATE LIMITING

**REQUIRED for production deployments:**
- Rate limiter MUST use Redis backend (NOT in-memory)
- In-memory rate limiters cannot scale across multiple instances

**Pattern:**
```go
// Use Redis for distributed rate limiting
rl := redisrate.NewLimiter(redisClient)
_, remaining, reset, err := rl.Attempt(ctx, fmt.Sprintf("rate:%s", userID), 100, time.Minute)
```

**Why:**
- Single backend instance: in-memory OK for dev
- Multiple backend instances: MUST use Redis or requests get double-counted
- Rate limit bypass vulnerability if not using shared state

**Configuration:**
- TTL: 60 seconds (sliding window)
- Max requests: 100/minute per user (adjustable)
- Response headers: `X-RateLimit-Remaining`, `X-RateLimit-Reset`

## 🔄 RBAC CACHE INVALIDATION

**Policy:** Permission cache MUST be invalidated when roles/permissions change.

**Invalidation triggers:**
1. Admin updates role permissions → invalidate all cached permissions for affected role
2. User role changed → invalidate user's permission cache
3. AcademyHub-scoped permission changed → invalidate all users in that academyhub

**Implementation:**
```go
// On role permission update
await redis.Del(ctx, fmt.Sprintf("rbac:role:%d:permissions", roleID))

// On user role change
await redis.Del(ctx, fmt.Sprintf("rbac:user:%d:permissions", userID))

// On academyhub permission change (invalidate all users in academyhub)
// Use pub/sub to notify all backend instances
await redis.Publish(ctx, "rbac:invalidate:academyhub", academyhubID)
```

**Anti-pattern (FORBIDDEN):**
```go
// ❌ DON'T rely on app restart for permission updates
// ❌ DON'T cache permissions forever with no invalidation
```

**Real-time requirement:**
Users must see permission changes WITHOUT logging out and back in.
TTL alone is insufficient for admin use cases.

This file serves as the main index for backend directives. Each major section is now maintained in separate reference files for better maintainability and modularity.

## 🔥 DIRECTIVES

- [Clean Architecture Enforcement](refs/clean-architecture.md)
- [Anti-Patterns](refs/anti-patterns.md)
- [Database Guardrails](refs/database-guardrails.md)
- [Project Context](refs/project-context.md)
- [Import Organization](refs/import-organization.md)
- [Code Style Rules](refs/code-style.md)
- [Best Practices](refs/best-practices.md)
- [HTTP Response Format](refs/http-response.md)
- [File Structure](refs/file-structure.md)
- [Backend Scripts](refs/backend-scripts.md)
- [Database Migrations](refs/database-migrations.md)
- [Strict Code Splitting & Error Handling](refs/code-splitting-error-handling.md)