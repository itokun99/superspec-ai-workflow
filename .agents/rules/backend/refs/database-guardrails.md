### 3. DATABASE GUARDRAILS (CRITICAL)

#### DEFAULT DATABASE USAGE
- **ALWAYS** use `pg-academyhub-local` for DB schema inspection, debugging, and development queries
- **PREFER** read-only queries (`SELECT`, `\d`) when exploring database structure

#### PRODUCTION DATABASE PROTECTION
- **STRICTLY FORBIDDEN:** Use of `pg-academyhub-dev` UNLESS explicitly commanded with: "Check Dev DB"
- **NEVER** perform write operations on production databases without explicit user authorization
- **ALWAYS** verify you are using the correct database context before executing queries