# Canteen Inventory Products (Partner Usaha Canteen) CRUD Implementation Plan

## TL;DR

> **Quick Summary**: Implement complete backend CRUD for Canteen Inventory Products to support the existing mobile app frontend. The mobile client already has comprehensive UI (ProductForm, list screens, services) but the backend API does not exist.
>
> **Deliverables**:
> - Backend Product domain model with Clean Architecture
> - Full CRUD REST API (`POST`, `GET`, `PUT`, `DELETE` `/api/v2/products`)
> - Mobile-backend integration (existing mobile code already calls these endpoints)
>
> **Estimated Effort**: Medium (backend-only, mobile exists)
> **Parallel Execution**: YES - 3 waves
> **Critical Path**: Domain/DTO setup → Repository/Service → Handler/Routes

---

## Context

### Original Request

User requested a comprehensive execution plan to implement CRUD features for "Canteen Inventory Products" (Partner Usaha Canteen) module, following strict Clean Architecture and architectural directives from `@AGENTS.md`, `@.agents/rules/backend.md`, and `@.agents/rules/mobile.md`.

### Reconnaissance Summary

**PHASE 0 FINDINGS:**

#### ✅ What EXISTS:
1. **Mobile Client (COMPLETE)**:
   - Product list, detail, and form screens: `academyhub-mobile/src/features/canteen-partner/screens/`
   - Product service with API calls: `academyhub-mobile/src/core/services/product.service.ts`
   - Product model interface: `academyhub-mobile/src/core/models/product.model.ts`
   - TanStack Query hooks: `academyhub-mobile/src/core/states/queries/product/`
   - ProductForm component with Zod validation (fields: `tipeLayanan`, `kategori`, `nama`, `hargaModal`, `hargaJual`, `satuan`, `stok`)

2. **RBAC Permissions (CONFIGURED)**:
   - `usaha.management_produk_layanan` (Manage Products/Services)
   - `usaha.management_inventori` (Manage Inventory)
   - `usaha.laporan_penjualan_finance` (Sales/Financial Reports)
   - Role: `canteen_partner` with appropriate permissions

3. **Related Backend**:
   - Makan (food tracking) handler exists but is NOT inventory management
   - Clean Architecture patterns established across Student, User, and other entities

#### ❌ What DOES NOT EXIST (MUST BUILD):
1. **Backend Domain**: No `Product` entity in `internal/domain/`
2. **Backend Services**: No product service in `internal/service/`
3. **Backend Handlers**: No product endpoints in `internal/handler/`
4. **Backend Repositories**: No product repository in `internal/repository/`
5. **Backend DTOs**: No product DTOs in `internal/dto/`

**CONCLUSION**: Mobile expects backend API but backend implementation is completely missing. Build backend from scratch following established Clean Architecture patterns.

### Research Findings

**Backend Architecture Patterns** (from Student/User analysis):
- **Domain Layer**: `internal/domain/` - models, repository interfaces
- **DTO Layer**: `internal/dto/` - request/response structs, mapper functions
- **Service Layer**: `internal/service/` - business logic, validation
- **Handler Layer**: `internal/handler/` - HTTP endpoints, request binding
- **Repository Layer**: `internal/repository/` - GORM implementations
- **Route Registration**: `cmd/server/main.go` or handler's `RegisterRoutes` method

**Mobile Architecture Patterns** (from attendance/financial analysis):
- Feature hooks (smart): `useProductList`, `useProductForm` (business logic)
- Screens (dumb): consume hooks, render UI only
- TanStack Query integration: `product.query.ts`, `product.keys.ts`
- StandardListItem with MD3 elevation patterns
- Design tokens from `@core/styles` (NO hardcoded values)

---

## Work Objectives

### Core Objective

Implement backend CRUD API for Canteen Inventory Products that integrates seamlessly with the existing mobile app frontend, following Clean Architecture principles and established codebase patterns.

### Concrete Deliverables

- `internal/domain/product.go` - Product domain model and repository interface
- `internal/dto/product.go` - Product DTOs with mapper functions
- `internal/service/product_service.go` - Product business logic service
- `internal/repository/product_repository.go` - Product GORM repository
- `internal/handler/product_handler.go` - Product HTTP handler
- Route registration in `cmd/server/main.go` under `/api/v2/products`
- Database migration for `products` table

### Definition of Done

- [ ] `curl -X POST http://localhost:8080/api/v2/products -d '{...}' -H "Authorization: Bearer $TOKEN"` → 201 Created
- [ ] `curl -X GET http://localhost:8080/api/v2/products` → 200 OK with product list
- [ ] `curl -X GET http://localhost:8080/api/v2/products/1` → 200 OK with product detail
- [ ] `curl -X PUT http://localhost:8080/api/v2/products/1 -d '{...}'` → 200 OK
- [ ] `curl -X DELETE http://localhost:8080/api/v2/products/1` → 204 No Content
- [ ] All endpoints protected by RBAC middleware (`usaha.management_produk_layanan`)
- [ ] Mobile app successfully fetches and displays products

### Must Have

- Clean Architecture compliance (domain, DTO, service, handler, repository layers)
- Repository interface defined in domain layer
- Services receive DTOs, NOT domain models directly from handlers
- context.Context as first parameter in all service/repository methods
- Proper mapper functions (ToDomain, ToResponse) in DTO layer
- RBAC enforcement for canteen_partner role
- Pagination support for product list
- Validation at DTO layer
- Error handling with structured responses

### Must NOT Have (Guardrails)

- ❌ Services receiving domain models directly from handlers (VIOLATION)
- ❌ Repository interfaces outside domain layer (VIOLATION)
- ❌ Inline DTO definitions in handlers (VIOLATION)
- ❌ gin.Context passed to service layer (VIOLATION)
- ❌ Hardcoded configuration values
- ❌ Missing context cancellation
- ❌ Fat Handlers with inline mapping logic (VIOLATION)
- ❌ any type usage
- ❌ Ignoring errors

---

## Verification Strategy (MANDATORY)

> **ZERO HUMAN INTERVENTION** — ALL verification is agent-executed. No exceptions.

### Test Decision

- **Infrastructure exists**: YES (Go testing framework)
- **Automated tests**: Tests-after (implement after CRUD is functional)
- **Framework**: Go's built-in `testing` package
- **Test Coverage**: Unit tests for service layer, integration tests for handlers

### QA Policy

Every task MUST include agent-executed QA scenarios.
Evidence saved to `.sisyphus/evidence/task-{N}-{scenario-slug}.{ext}`.

- **API/Backend**: Use Bash (curl) — Send requests, assert status + response fields
- **Database**: Use Bash (psql) — Query tables, verify records exist
- **Build**: Use Bash (go build) — Verify compilation succeeds

---

## Execution Strategy

### Parallel Execution Waves

> Maximize throughput by grouping independent tasks into parallel waves.

```
Wave 1 (Start Immediately — foundation):
├── Task 1: Product domain model + repository interface [quick]
├── Task 2: Product DTOs (Request/Response) + Mappers [quick]
└── Task 3: Database migration for products table [quick]

Wave 2 (After Wave 1 — business logic):
├── Task 4: Product repository implementation [unspecified-high]
├── Task 5: Product service implementation [deep]

Wave 3 (After Wave 2 — API layer):
├── Task 6: Product HTTP handler [unspecified-high]
├── Task 7: Route registration + RBAC middleware [quick]
└── Task 8: Integration testing + mobile verification [unspecified-high]

Critical Path: Task 1 → Task 2 → Task 4 → Task 5 → Task 6 → Task 7 → Task 8
Parallel Speedup: ~40% faster than sequential
Max Concurrent: 3 (Wave 1)
```

### Dependency Matrix

| Task | Depends On | Blocks | Wave |
|------|-----------|--------|------|
| 1 | - | 2, 3, 4, 5 | 1 |
| 2 | 1 | 5, 6 | 1 |
| 3 | - | 4 | 1 |
| 4 | 1, 3 | 5 | 2 |
| 5 | 1, 2, 4 | 6 | 2 |
| 6 | 2, 5 | 7, 8 | 3 |
| 7 | 6 | 8 | 3 |
| 8 | 6, 7 | - | 3 |

### Agent Dispatch Summary

- **Wave 1**: 3 tasks — T1 → `quick`, T2 → `quick`, T3 → `quick`
- **Wave 2**: 2 tasks — T4 → `unspecified-high`, T5 → `deep`
- **Wave 3**: 3 tasks — T6 → `unspecified-high`, T7 → `quick`, T8 → `unspecified-high`

---

## TODOs

> Implementation + Test = ONE Task. Never separate.
> EVERY task MUST have: Recommended Agent Profile + Parallelization info + QA Scenarios.

- [ ] 1. Create Product Domain Model and Repository Interface

  **What to do**:
  - Create `internal/domain/product.go`
  - Define `Product` struct with GORM tags matching mobile expectations:
    - Fields: `ID`, `TipeLayanan`, `Kategori`, `Nama`, `HargaModal`, `HargaJual`, `Satuan`, `Stok`, `AcademyHubID` (foreign key), `CreatedAt`, `UpdatedAt`, `DeletedAt` (soft delete)
    - GORM tags: `gorm:"..." json:"..."`
    - Table name method: `func (Product) TableName() string { return "products" }`
  - Define `ProductRepository` interface in the SAME file (domain layer):
    - Methods: `Create(ctx context.Context, product *Product) error`, `FindByID(ctx context.Context, id uint) (*Product, error)`, `FindAll(ctx context.Context, academyhubID uint, filter *ProductFilter) ([]Product, int64, error)`, `Update(ctx context.Context, product *Product) error`, `Delete(ctx context.Context, id uint) error`
  - Define `ProductFilter` struct for list queries (pagination, search, filtering)

  **Must NOT do**:
  - Define repository interface outside domain layer (CRITICAL VIOLATION)
  - Include business logic in domain model
  - Use `any` type

  **Recommended Agent Profile**:
  - **Category**: `quick`
    - Reason: Straightforward struct definition following established patterns (Student, User, Class)
  - **Skills**: []
    - No specialized skills needed - standard Go struct definition
  - **Skills Evaluated but Omitted**:
    - `git-master`: Not needed yet (no commit in this task)

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1 (with Tasks 2, 3)
  - **Blocks**: Tasks 2, 3, 4, 5 (all layers depend on domain)
  - **Blocked By**: None (can start immediately)

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `academyhub-backend/internal/domain/student.go:18-64` - Student struct with GORM tags, relationships, TableName method
  - `academyhub-backend/internal/domain/class.go:7-23` - Simpler domain model example with filter struct
  - `academyhub-backend/internal/domain/repository.go` - Repository interface definitions (StudentRepository, ClassRepository) showing method signatures

  **Mobile Contract References** (API expectations):
  - `academyhub-mobile/src/features/canteen-partner/components/ProductForm.tsx:17-25` - Zod schema showing expected fields: `tipeLayanan`, `kategori`, `nama`, `hargaModal`, `hargaJual`, `satuan`, `stok`
  - `academyhub-mobile/src/core/models/product.model.ts:26-38` - Product interface showing mobile expects: `id`, `name`, `sku_code`, `unit`, `category`, `principals`, `barcodes` (extended model, but core fields are name/sku)

  **External References**:
  - GORM docs: https://gorm.io/docs/models.html - Model declaration and tags

  **WHY Each Reference Matters**:
  - `student.go` shows the full pattern: struct tags, soft delete with `gorm.Model`, foreign keys, `TableName()` method
  - `class.go` shows a simpler domain model with filter struct pattern
  - `repository.go` shows where repository interfaces MUST be defined (domain layer, NOT repository layer)
  - Mobile ProductForm shows the exact fields the backend must accept
  - Mobile product.model.ts shows additional fields for future expansion (unit, category as relations)

  **Acceptance Criteria**:

  > **AGENT-EXECUTABLE VERIFICATION ONLY**

  - [ ] File created: `academyhub-backend/internal/domain/product.go`
  - [ ] `go build ./internal/domain` → SUCCESS (no compilation errors)
  - [ ] `grep -q "type Product struct" academyhub-backend/internal/domain/product.go` → EXIT 0
  - [ ] `grep -q "type ProductRepository interface" academyhub-backend/internal/domain/product.go` → EXIT 0
  - [ ] `grep -q "func (Product) TableName()" academyhub-backend/internal/domain/product.go` → EXIT 0

  **QA Scenarios (MANDATORY)**:

  ```
  Scenario: Domain model compiles without errors
    Tool: Bash (go build)
    Preconditions: File created at internal/domain/product.go
    Steps:
      1. cd academyhub-backend && go build ./internal/domain
      2. Assert: Exit code 0 (compilation succeeds)
    Expected Result: No compilation errors, domain model is valid Go code
    Failure Indicators: Compilation error, missing imports, invalid GORM tags
    Evidence: .sisyphus/evidence/task-1-domain-compile.txt (build output)

  Scenario: Repository interface is defined in domain layer
    Tool: Bash (grep)
    Preconditions: File created at internal/domain/product.go
    Steps:
      1. grep -n "type ProductRepository interface" academyhub-backend/internal/domain/product.go
      2. Assert: Match found (interface exists in domain file)
    Expected Result: Repository interface defined in domain layer (Clean Architecture compliance)
    Failure Indicators: Interface not found, or found in wrong layer
    Evidence: .sisyphus/evidence/task-1-repo-interface-location.txt (grep output)
  ```

  **Evidence to Capture**:
  - [ ] task-1-domain-compile.txt (go build output)
  - [ ] task-1-repo-interface-location.txt (grep output showing interface location)

  **Commit**: YES
  - Message: `feat(domain): add Product domain model and repository interface`
  - Files: `internal/domain/product.go`
  - Pre-commit: `cd academyhub-backend && go build ./internal/domain`

- [ ] 2. Create Product DTOs and Mapper Functions

  **What to do**:
  - Create `internal/dto/product.go`
  - Define Request DTOs:
    - `CreateProductRequest` with validation tags: `tipe_layanan`, `kategori`, `nama`, `harga_modal`, `harga_jual`, `satuan`, `stok`
    - `UpdateProductRequest` (similar fields, all optional for partial updates)
    - `ProductFilter` for list queries (search, pagination, category filter)
  - Define Response DTOs:
    - `ProductResponse` with formatted fields matching mobile expectations
    - `ProductListResponse` with pagination metadata
  - Implement Mapper Methods:
    - `func (req *CreateProductRequest) ToDomain(academyhubID uint) *domain.Product` - Request → Domain
    - `func ToProductResponse(p *domain.Product) *ProductResponse` - Domain → Response (standalone function)
    - `func ToProductListResponse(products []domain.Product, total int64, page, pageSize int) *ProductListResponse`
  - Handle nil-pointer safety for nested objects
  - Format currency fields (rupiah) in response

  **Must NOT do**:
  - Define DTOs inline in handler files (Fat Handler anti-pattern)
  - Skip validation tags
  - Use domain models directly in handlers

  **Recommended Agent Profile**:
  - **Category**: `quick`
    - Reason: Standard DTO creation following established patterns (Student DTO, User DTO)
  - **Skills**: []
    - No specialized skills needed - standard Go struct and function definitions
  - **Skills Evaluated but Omitted**:
    - `git-master`: Not needed yet (no commit in this task)

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1 (with Tasks 1, 3)
  - **Blocks**: Tasks 5, 6 (service and handler need DTOs)
  - **Blocked By**: Task 1 (needs domain.Product type)

  **References** (CRITICAL - Be Exhaustive):

  **Pattern References** (existing code to follow):
  - `academyhub-backend/internal/dto/student.go:15-50` - CreateStudentRequest with validation tags, ToDomain mapper method
  - `academyhub-backend/internal/dto/student.go:125-165` - ToStudentResponse standalone function with nil-pointer safety
  - `academyhub-backend/internal/dto/student.go:200-210` - StudentListResponse with pagination metadata

  **Mobile Contract References**:
  - `academyhub-mobile/src/features/canteen-partner/components/ProductForm.tsx:17-25` - Zod schema showing required fields and validation rules
  - `academyhub-mobile/src/core/services/product.service.ts:5-8` - API call expects `/api/v1/products` endpoint with params
  - `academyhub-mobile/src/core/models/product.model.ts:26-38` - Expected response shape

  **External References**:
  - Go validator docs: https://github.com/go-playground/validator - Validation tags reference

  **WHY Each Reference Matters**:
  - `student.go` DTOs show the complete pattern: request structs with validation, mapper methods, response structs
  - Mobile ProductForm.tsx shows the exact field names and validation rules the backend must implement
  - Mobile product.service.ts shows the API endpoint path and expected response format
  - Validator docs provide tag reference for field validation

  **Acceptance Criteria**:

  > **AGENT-EXECUTABLE VERIFICATION ONLY**

  - [ ] File created: `academyhub-backend/internal/dto/product.go`
  - [ ] `go build ./internal/dto` → SUCCESS
  - [ ] `grep -q "type CreateProductRequest struct" academyhub-backend/internal/dto/product.go` → EXIT 0
  - [ ] `grep -q "func (req \*CreateProductRequest) ToDomain" academyhub-backend/internal/dto/product.go` → EXIT 0
  - [ ] `grep -q "func ToProductResponse" academyhub-backend/internal/dto/product.go` → EXIT 0

  **QA Scenarios (MANDATORY)**:

  ```
  Scenario: DTO layer compiles without errors
    Tool: Bash (go build)
    Preconditions: File created at internal/dto/product.go, domain model exists
    Steps:
      1. cd academyhub-backend && go build ./internal/dto
      2. Assert: Exit code 0
    Expected Result: DTOs compile successfully, imports resolve
    Failure Indicators: Compilation error, missing domain import, invalid struct tags
    Evidence: .sisyphus/evidence/task-2-dto-compile.txt

  Scenario: Mapper functions are correctly named and structured
    Tool: Bash (grep + ast-grep)
    Preconditions: DTO file exists
    Steps:
      1. grep "func (req \*CreateProductRequest) ToDomain" academyhub-backend/internal/dto/product.go
      2. grep "func ToProductResponse(p \*domain.Product)" academyhub-backend/internal/dto/product.go
      3. Assert: Both patterns match (method on request, standalone for response)
    Expected Result: Mapper naming follows established conventions (method vs standalone)
    Failure Indicators: Wrong naming pattern, missing mappers
    Evidence: .sisyphus/evidence/task-2-mapper-naming.txt
  ```

  **Evidence to Capture**:
  - [ ] task-2-dto-compile.txt
  - [ ] task-2-mapper-naming.txt

  **Commit**: YES
  - Message: `feat(dto): add Product DTOs and mapper functions`
  - Files: `internal/dto/product.go`
  - Pre-commit: `cd academyhub-backend && go build ./internal/dto`

