## Database Migrations (Goose)

The application uses **Goose** for production-safe SQL migrations and **GORM AutoMigrate** for development only.

### Migration Workflow

**Source of Truth**: Goose SQL migrations are the source of truth for schema changes. GORM AutoMigrate is **development-only**.

### Migration File Format

All migrations must be **single-file** format:
```
YYYYMMDDHHMMSS_description.sql
```

File structure:
```sql
-- +goose Up
-- +goose StatementBegin
-- SQL UP statements here
-- +goose StatementEnd

-- +goose Down  
-- +goose StatementBegin
-- SQL DOWN statements here
-- +goose StatementEnd
```

**Do NOT use** separate `.up.sql` / `.down.sql` files.

### Environment Configuration

| Variable | Purpose | Default |
|----------|---------|---------|
| `RUN_GOOSE_MIGRATION` | Run goose on container start | `true` (staging/prod) |
| `RUN_AUTO_MIGRATION` | Run GORM AutoMigrate | `false` |
| `ENV` | Environment label | `production` |
| `ROLLBACK_PREVIOUS_MIGRATION` | Rollback 1 migration on start | `false` |
| `ROLLBACK_MIGRATION_TO` | Rollback to specific version | empty |

### Production Deployment

Dokploy deployment automatically handles migrations via `entrypoint.sh`:

1. **Backup** (production only)
2. **Rollback** (if rollback env vars set)
3. **Goose migrations** (if `RUN_GOOSE_MIGRATION=true`)
4. **AutoMigrate** (only if dev or explicitly enabled)
5. **Start server**

### Migration Best Practices

#### Expand → Migrate → Contract Pattern

**Expand Phase**:
- Add new tables/columns
- Keep old fields (no breaking changes)

**Migrate Phase**:
- Backfill data using SQL
- Implement dual-write if needed

**Contract Phase**:
- Drop old fields in later release

#### Idempotent Migrations

Always use `IF NOT EXISTS` or guard clauses:
```sql
-- +goose Up
-- +goose StatementBegin
ALTER TABLE students ADD COLUMN IF NOT EXISTS parent_id BIGINT NULL;
CREATE INDEX IF NOT EXISTS idx_students_parent_id ON students(parent_id);
DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM information_schema.table_constraints
    WHERE constraint_name = 'fk_students_parent'
      AND table_name = 'students'
  ) THEN
    ALTER TABLE students ADD CONSTRAINT fk_students_parent
      FOREIGN KEY (parent_id) REFERENCES users(id) ON DELETE SET NULL;
  END IF;
END $$;
-- +goose StatementEnd
```

### Migration Checklist

- [ ] SQL migration created in single-file format
- [ ] UP and DOWN sections present and tested
- [ ] Types compatible with GORM models
- [ ] Idempotent where possible (`IF NOT EXISTS`)
- [ ] Tested in staging environment
- [ ] Rollback plan verified

### Common Tools

**Migration Status**:
```bash
# Check current migration status
goose -dir migrations postgres "connection_string" status
```

**Development AutoMigrate**:
```bash
# GORM AutoMigrate (development only)
go run cmd/migrator/main.go
```

**Production Safety**:
- Never use AutoMigrate in production
- Always test migrations in staging first
- Maintain clear rollback paths
- Use expand/migrate/contract for breaking changes

---

## ⚠️ SCHEMA-MODEL SYNCHRONIZATION (CRITICAL)

**Problem**: GORM domain models can have fields that don't exist in SQL migrations (e.g., `academyhub_id` in `kartu_transaksi`). When GORM AutoMigrate is disabled in production, this causes runtime errors: `column "X" of relation "Y" does not exist`.

**Root Cause**:
1. Domain model has `AcademyHubID uint` with GORM tags
2. SQL migration creates table WITHOUT that column
3. Rename migration expects `workspace_id` to exist (but it never did)
4. GORM AutoMigrate adds columns at runtime (dev-only behavior)
5. Production uses only SQL migrations → column is missing

**Prevention Rules**:

| Rule | Description |
|------|-------------|
| **MIGRATION FIRST** | When adding a GORM field with `gorm:"index"`, `gorm:"not null"`, etc., ALWAYS create corresponding SQL migration FIRST |
| **VERIFY SYNC** | Before committing domain model changes, verify ALL columns exist in migration files |
| **NO AUTO-MIGRATE IN PROD** | `RUN_AUTO_MIGRATION=false` in production. SQL migrations are the ONLY source of truth |
| **RENAME MIGRATION AUDIT** | When a rename migration (e.g., `workspace_id` → `academyhub_id`) lists a table, verify the column actually exists in base schema |
| **AUDIT DOMAIN VS SCHEMA** | Periodically audit `internal/domain/*.go` against `migrations/*.sql` for missing columns |

**Detection Query**:
```sql
-- Find domain model fields that might be missing from schema
-- Compare GORM struct tags (AcademyHubID, SaldoSebelum, etc.) against actual table columns
```

**Correct Workflow**:
```
1. Add field to GORM domain model
2. Create SQL migration to add column (UP and DOWN)
3. Test migration in staging
4. Commit both changes together
```

**Anti-pattern (FORBIDDEN)**:
```sql
-- ❌ DON'T rely on GORM AutoMigrate to fix schema gaps in production
-- ❌ DON'T assume columns will be created at runtime
-- ❌ DON'T skip migration for "quick fixes"
```

This rule ensures SQL migrations and GORM domain models stay synchronized, preventing production runtime errors.