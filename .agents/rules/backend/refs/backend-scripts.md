## Backend Scripts (@academyhub-backend/scripts/)

The `scripts/` directory contains essential development and deployment scripts for managing the backend application.

### Available Scripts

| Script | Platform | Purpose |
|--------|----------|---------|
| `migrate-local.sh` | Linux/macOS | Run Goose SQL migrations locally |
| `migrate-local.ps1` | Windows | PowerShell equivalent of migrate-local.sh |
| `run-local.sh` | Linux/macOS | Run migrations then start server |
| `run-local.ps1` | Windows | PowerShell equivalent of run-local.sh |
| `rollback-local.sh` | Linux/macOS | Rollback last Goose migration |
| `rbac-parser.go` | Go | RBAC data parser utility |
| `rbac-data.json` | JSON | RBAC configuration data |

### Script Usage

#### Local Development Setup
```bash
# Copy environment configuration
cp env.example .env
# Edit .env with your database credentials

# Run migrations and start server
./scripts/run-local.sh

# Or run migrations separately
./scripts/migrate-local.sh
go run ./cmd/server/main.go

# Rollback last migration (if needed)
./scripts/rollback-local.sh
```

#### Windows PowerShell
```powershell
# Run migrations
.\scripts\migrate-local.ps1

# Run server
.\scripts\run-local.ps1
```

### Script Requirements
- `.env` file must exist with proper database configuration
- PostgreSQL client tools (for backup functionality in production)
- Go installed (scripts will auto-install goose if not present)