## 🔥 STRICT CODE SPLITTING & ERROR HANDLING ENFORCEMENT

### A. THE 300-LINE HARD LIMIT & SUB-DOMAIN SPLITTING (CRITICAL)

**NO single Go file is allowed to exceed 300 lines of code. This is an absolute hard limit with ZERO exceptions.**

#### FILE SIZE LIMITS:
- **ALL FILES**: < 300 lines (handlers, services, repositories, domains, DTOs, middleware, etc.)
- **VIOLATIONS**: Files exceeding limits MUST be refactored immediately - NO EXCEPTIONS

#### SUB-DOMAIN SPLITTING PATTERN:
When a file grows beyond 300 lines, split it into smaller logically grouped files within the SAME package:

```go
// ✅ CORRECT - Repository splitting
// Before: student_repository.go (500+ lines)
// After: 
// - student_profile_repository.go (student profile operations)
// - student_activity_repository.go (student activity operations)  
// - student_enrollment_repository.go (enrollment operations)

// ✅ CORRECT - Domain splitting
// Before: kasir.go (400+ lines)
// After:
// - kasir_canteen.go (canteen cashier operations)
// - kasir_pembayaran.go (payment operations)
// - kasir_transaksi.go (transaction operations)

// ✅ CORRECT - DTO splitting  
// Before: user.go (600+ lines)
// After:
// - user_profile.go (profile-related DTOs)
// - user_attendance.go (attendance-related DTOs)
// - user_permission.go (permission-related DTOs)
```

#### ENFORCEMENT PROTOCOL:
- **NEVER** allow monolithic files that violate the 300-line limit
- **ALWAYS** split large files BEFORE they become unmanageable
- **MUST** maintain logical grouping within the same package
- **MUST NOT** create unnecessary cross-package dependencies just to split files

### B. HANDLER LAYER - GLOBAL ERROR HANDLING (MANDATORY)

**You are STRICTLY FORBIDDEN from using `utils.HandleResponse` (or similar utils) to return errors directly in handlers.**

#### CENTRALIZED ERROR MIDDLEWARE PATTERN:
- **ERRORS ONLY**: Use `_ = c.Error(err)` to pass errors down to global error middleware
- **SUCCESS ONLY**: Only use `utils.HandleResponse` for successful HTTP responses
- **NEVER MIX**: Do not handle both success and error cases with the same utility function

```go
// ✅ CORRECT - Centralized error handling
func (h *StudentHandler) Create(c *gin.Context) {
    var req dto.CreateStudentRequest
    if err := c.ShouldBindJSON(&req); err != nil {
        // ❌ WRONG: Don't use HandleResponse for validation errors
        // utils.HandleResponse(c, http.StatusBadRequest, "Invalid request", "VALIDATION_ERROR", nil)
        
        // ✅ CORRECT: Pass to global error middleware
        _ = c.Error(customerror.NewBadRequest("Invalid request data", err))
        return
    }
    
    student, err := h.service.Create(c.Request.Context(), &req)
    if err != nil {
        // ✅ CORRECT: All errors go through c.Error()
        _ = c.Error(err)
        return
    }
    
    // ✅ CORRECT: Only success uses HandleResponse
    utils.HandleResponse(c, http.StatusCreated, "Student created successfully", "CREATE_SUCCESS", student)
}

// ❌ WRONG - Inline error responses
func (h *StudentHandler) Get(c *gin.Context) {
    id := c.Param("id")
    student, err := h.service.FindByID(c.Request.Context(), id)
    if err != nil {
        // ❌ NEVER do this - bypasses global error handling
        c.JSON(http.StatusNotFound, gin.H{
            "success": false,
            "error": gin.H{
                "code": "NOT_FOUND",
                "message": "Student not found",
            },
        })
        return
    }
    
    c.JSON(http.StatusOK, gin.H{"success": true, "data": student})
}
```

#### CUSTOM ERROR TYPES:
Always use custom error types from `pkg/customerror` for consistent error handling:

```go
// ✅ CORRECT - Custom error types
_ = c.Error(customerror.NewBadRequest("Invalid email format", validationErr))
_ = c.Error(customerror.NewNotFound("Student not found", dbErr))  
_ = c.Error(customerror.NewInternalServerError("Database connection failed", connErr))
_ = c.Error(customerror.NewUnauthorized("Insufficient permissions", permErr))
```

### C. HANDLER LAYER - RBAC & PERMISSION SEEDING (MANDATORY)

**Whenever you create or modify a module/feature that touches RBAC (Role-Based Access Control) or requires specific permissions, you MUST automatically generate and provide the corresponding permission seed data.**

#### PERMISSION KEY FORMAT:
- **FORMAT**: `module.feature_name` (e.g., `student.data_student`, `finance.laporan_finance`)
- **PATTERN**: Lowercase with underscores, following existing conventions
- **MODULE**: Must match existing modules or create new ones consistently

#### PERMISSION SEEDING REQUIREMENTS:
1. **ADD TO RBAC DATA**: Update `/internal/seeder/data/rbac-data.json` with new permission entries
2. **ASSIGN TO ROLES**: Provide appropriate role-permission assignments for all 6 roles
3. **ACCESS LEVELS**: Assign correct access levels (F=Full, V=View, R=Restricted, -=None)
4. **MIDDLEWARE USAGE**: Apply appropriate RBAC middleware to routes

```go
// ✅ CORRECT - New feature with proper RBAC seeding
// Step 1: Add to rbac-data.json
{
  "permissions": [
    {
      "key": "library.book_management",
      "name": "Book Management", 
      "description": "Library - Book Management",
      "module": "Library",
      "platform_id": 1
    }
  ],
  "role_permissions": [
    {"role_value": "administrator", "permission_key": "library.book_management", "access_level_value": "F"},
    {"role_value": "teacher", "permission_key": "library.book_management", "access_level_value": "V"},
    {"role_value": "canteen_partner", "permission_key": "library.book_management", "access_level_value": "R"},
    // ... other roles
  ]
}

// Step 2: Apply middleware in handler registration
router.GET("/books", rbacMiddleware.RequirePermissionDB("library.book_management", domain.AccessLevelView), handler.GetBooks)
router.POST("/books", rbacMiddleware.RequireFullAccessDB("library.book_management"), handler.CreateBook)
```

#### NEVER LEAVE FEATURES WITHOUT PERMISSIONS:
- **VIOLATION**: Creating endpoints without corresponding RBAC permissions
- **CONSEQUENCE**: "Insufficient permission" errors for all users
- **MANDATORY**: Every new feature must have complete RBAC coverage before deployment

### D. CONSTANTS MANAGEMENT - DOMAIN LEVEL CENTRALIZATION

**Do not declare magic strings, magic numbers, or constants inline within handlers or services. You MUST place new constants at the domain level.**

#### CENTRALIZED CONSTANTS LOCATION:
- **PRIMARY**: `internal/domain/constant.go`
- **FEATURE-SPECIFIC**: `internal/domain/{feature}_constants.go` (if needed)

#### ACCEPTABLE CONSTANTS:
```go
// ✅ CORRECT - Centralized in domain/constant.go
const (
    StatusActive   = "active"
    StatusInactive = "inactive" 
    StatusPending  = "pending"
    StatusCanceled = "canceled"
    
    AccessLevelFull     = "F"
    AccessLevelView     = "V" 
    AccessLevelRestrict = "R"
    
    DefaultRowLimit = 50
    CacheTTLSeconds = 3600
    RootAcademyHubID    = 1
)
```

#### UNACCEPTABLE MAGIC VALUES:
```go
// ❌ WRONG - Inline magic strings in services/handlers
func (s *canteenService) ProcessOrder(ctx context.Context, order *domain.Order) error {
    if order.Status == "pending" { // ❌ Magic string
        // process order
    }
    
    limit := 50 // ❌ Magic number
    results := s.repo.GetOrders(ctx, limit)
    
    return nil
}

// ✅ CORRECT - Using domain constants
func (s *canteenService) ProcessOrder(ctx context.Context, order *domain.Order) error {
    if order.Status == domain.StatusPending { // ✅ Domain constant
        // process order  
    }
    
    limit := domain.DefaultRowLimit // ✅ Domain constant
    results := s.repo.GetOrders(ctx, limit)
    
    return nil
}
```

### E. REUSABILITY & IMPORT CYCLE PREVENTION

#### EXTRACT TO UTILS:
- **REPEATED LOGIC**: Extract common patterns into reusable helper functions
- **UTILITY FUNCTIONS**: Place in appropriate `utils/` packages based on domain
- **PURE FUNCTIONS**: Keep utility functions pure with no side effects

#### AVOID IMPORT CYCLES:
- **DOMAIN PURITY**: Keep Domain and DTO layers completely independent
- **DEPENDENCY DIRECTION**: Outer layers depend on inner layers, never vice versa
- **INTERFACE DEFINITION**: Repository interfaces MUST be in domain layer only
- **IMPLEMENTATION**: Repository implementations belong in infrastructure layer

```go
// ✅ CORRECT - Import cycle prevention
// internal/domain/student_repository.go
type StudentRepository interface {
    FindByID(ctx context.Context, id uint) (*Student, error)
}

// internal/repository/student_repository.go  
import "github.com/example-org/academyhub-backend/internal/domain"

type studentRepository struct {
    db *gorm.DB
}

func (r *studentRepository) FindByID(ctx context.Context, id uint) (*domain.Student, error) {
    // implementation
}
```

### VIOLATION CHECKLIST (STRICTLY FORBIDDEN):

- ❌ Any file exceeding 300 lines
- ❌ Monolithic files without sub-domain splitting  
- ❌ Direct `utils.HandleResponse` usage for error cases
- ❌ Inline `c.JSON()` error responses in handlers
- ❌ Features without RBAC permission seeds
- ❌ Inline magic strings/numbers instead of domain constants
- ❌ Repository interfaces defined outside domain layer
- ❌ Import cycles between layers

**RULE OF THUMB**: If you find yourself writing code that violates any of these rules, STOP immediately and refactor to comply before proceeding.