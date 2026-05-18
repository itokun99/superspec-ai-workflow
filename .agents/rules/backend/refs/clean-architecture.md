## 🧱 CLEAN ARCHITECTURE ENFORCEMENT (NON-NEGOTIABLE)

**These architectural directives are STRICTLY ENFORCED and NON-NEGOTIABLE. Violations will be rejected immediately.**

### STRICT CLEAN ARCHITECTURE & DEPENDENCY INVERSION (UNCLE BOB'S PRINCIPLES)
- **You MUST strictly adhere to Uncle Bob's Clean Code principles.**
- **High-level modules (Services) must not depend on low-level modules (Repositories). Both must depend on abstractions (Interfaces).**
- **Always use Dependency Injection via constructor functions (e.g., `NewUserService(repo domain.UserRepository)`).**
- **ALL services MUST receive DTOs, NEVER domain models directly from handlers**
- Services must depend on simple Data Transfer Objects (DTOs) for input parameters
- Domain entities must NEVER be passed directly from HTTP handlers to services
- This enforces proper separation between delivery mechanism and business logic layers

#### ✅ CORRECT PATTERN EXAMPLE
```go
// Service interface receives DTOs
type ViolationService interface {
    Create(ctx context.Context, req *dto.CreateViolationRequest, academyhubID uint, reporterID uint) (*dto.ViolationResponse, error)
}

// Service implementation receives DTOs
func (s *violationService) Create(ctx context.Context, req *dto.CreateViolationRequest, academyhubID uint, reporterID uint) (*dto.ViolationResponse, error) {
    // Parse and validate DTO
    date, err := time.Parse("2006-01-02", req.Date)
    if err != nil {
        return nil, fmt.Errorf("invalid date format: %w", err)
    }
    
    // Create domain entity from DTO
    violation := &domain.Violation{
        Date:        date,
        Description: req.Description,
        StudentID:   req.StudentID,
        AcademyHubID:    academyhubID,
        ReporterID:  reporterID,
        Status:      "pending",
    }
    
    // Pass domain entity to repository
    err = s.repo.Create(ctx, violation)
    if err != nil {
        return nil, fmt.Errorf("failed to create violation: %w", err)
    }
    
    // Return response DTO
    return &dto.ViolationResponse{
        ID:          violation.ID,
        Date:        violation.Date.Format("2006-01-02"),
        Description: violation.Description,
        StudentID:   violation.StudentID,
        Status:      violation.Status,
    }, nil
}
```

#### ❌ INCORRECT PATTERN EXAMPLE
```go
// WRONG: Service receiving domain model directly from handler
type StudentServiceInterface interface {
    CreateStudent(ctx context.Context, student *domain.Student) error  // VIOLATION!
}

// WRONG: Handler passes domain model directly to service
func (h *StudentHandler) Create(c *gin.Context) {
    var student domain.Student  // VIOLATION: Creating domain model in handler
    if err := c.ShouldBindJSON(&student); err != nil {
        // handle error
    }
    
    // VIOLATION: Passing domain model directly to service
    err := h.service.CreateStudent(c.Request.Context(), &student)
    // ...
}
```

### REPOSITORY INTERFACES & IMPORT CYCLE PREVENTION (CRITICAL)
- **ALL Repository interfaces MUST be declared in the Domain layer (e.g., `/domain/repository.go` or `/domain/{feature}.go`).**
- **NEVER declare repository interfaces inside the delivery, service, or repository implementation folders. This explicitly prevents Golang's fatal `import cycle not allowed` error when other layers need to mock or call the repository.**
- Repository interfaces MUST be defined in the domain layer ONLY
- Repository implementations belong in infrastructure/data layer
- This prevents import cycles and maintains dependency direction from outer to inner layers
- Domain layer must remain completely framework-agnostic

#### ✅ CORRECT PATTERN EXAMPLE
```go
// File: internal/domain/student_repository.go
package domain

import "context"

type StudentRepository interface {
    FindByID(ctx context.Context, id uint) (*Student, error)
    Create(ctx context.Context, student *Student) error
    Update(ctx context.Context, student *Student) error
    Delete(ctx context.Context, id uint) error
}

// File: internal/repository/student_repository.go  
package repository

import (
    "context"
    "gorm.io/gorm"
    "github.com/example-org/academyhub-backend/internal/domain"
)

type studentRepository struct {
    db *gorm.DB
}

func NewStudentRepository(db *gorm.DB) domain.StudentRepository {
    return &studentRepository{db: db}
}

func (r *studentRepository) FindByID(ctx context.Context, id uint) (*domain.Student, error) {
    var student domain.Student
    err := r.db.WithContext(ctx).Where("id = ?", id).First(&student).Error
    return &student, err
}
```

### DTO ISOLATION & REUSABILITY
- DTOs MUST be defined in separate `dto` directory with clear organization
- DTOs must NEVER be defined inline in service or handler files
- Request and Response DTOs must be properly separated and reusable
- DTOs serve as the contract between delivery and domain layers

#### ✅ CORRECT PATTERN EXAMPLE
```go
// File: internal/dto/violation.go
package dto

// Request DTOs
type CreateViolationRequest struct {
    Date        string `json:"date" validate:"required,datetime=2006-01-02"`
    Description string `json:"description" validate:"required,min=5"`
    StudentID   uint   `json:"student_id" validate:"required"`
}

// Mapper Pattern - Request to Domain
func (req *CreateViolationRequest) ToDomain(academyhubID uint, reporterID uint) *domain.Violation {
    // Parse date safely
    date, _ := time.Parse("2006-01-02", req.Date)
    
    return &domain.Violation{
        Date:        date,
        Description: req.Description,
        StudentID:   req.StudentID,
        AcademyHubID:    academyhubID,
        ReporterID:  reporterID,
        Status:      "pending",
    }
}

// Mapper Pattern - Domain to Response  
func ToViolationResponse(v *domain.Violation) *ViolationResponse {
    if v == nil {
        return nil
    }
    
    return &ViolationResponse{
        ID:          v.ID,
        Date:        v.Date.Format("2006-01-02"),
        Description: v.Description,
        StudentID:   v.StudentID,
        Status:      v.Status,
    }
}

// Response DTOs  
type ViolationResponse struct {
    ID          uint   `json:"id"`
    Date        string `json:"date"`
    Description string `json:"description"`
    StudentID   uint   `json:"student_id"`
    Status      string `json:"status"`
}

type ViolationListResponse struct {
    Data       []ViolationResponse `json:"data"`
    Total      int64               `json:"total"`
    Page       int                 `json:"page"`
    PageSize   int                 `json:"page_size"`
    TotalPages int                 `json:"total_pages"`
}
```

### MAPPER PATTERN (PREVENTING FAT HANDLERS)
- **The Mapper Pattern**: To prevent "Fat Handlers", DO NOT write long, inline field-by-field mapping logic inside the HTTP handler functions. All mapping logic MUST reside in the `dto/{feature_name}.go` file.
- **Strict Naming & Implementation Convention:**
  - For Request -> Domain: Use methods attached to the struct (e.g., `func (req *CreateUserReq) ToDomain() *domain.User`).
  - For Domain -> Response: Use standalone functions (e.g., `func ToUserResponse(d *domain.User) *UserResponse`).
- **Formatting & Safety**: View-specific formatting (like converting `time.Time` to `time.RFC3339` strings) MUST be done inside the Mapper function. Always perform Nil-Pointer checks (`if d.Relation != nil`) before mapping nested objects to prevent panics.

#### ✅ CORRECT MAPPER PATTERN EXAMPLE
```go
// Request -> Domain: Method on request struct
func (req *CreateUserRequest) ToDomain() *domain.User {
    // Handle date/time formatting
    createdAt, _ := time.Parse(time.RFC3339, req.CreatedAt)
    
    return &domain.User{
        Name:      req.Name,
        Email:     req.Email,
        CreatedAt: createdAt,
        // ... other fields
    }
}

// Domain -> Response: Standalone function
func ToUserResponse(d *domain.User) *UserResponse {
    // Nil-pointer safety check
    if d == nil {
        return nil
    }
    
    // Handle nested relationships safely
    var parentName string
    if d.Parent != nil {
        parentName = d.Parent.Name
    }
    
    return &UserResponse{
        ID:         d.ID,
        Name:       d.Name,
        Email:      d.Email,
        ParentName: parentName,
        CreatedAt:  d.CreatedAt.Format(time.RFC3339),
        // ... other fields
    }
}
```

#### ❌ INCORRECT PATTERN EXAMPLE
```go
// WRONG: Fat Handler with inline mapping logic
func (h *UserHandler) CreateUser(c *gin.Context) {
    var req CreateUserRequest
    if err := c.ShouldBindJSON(&req); err != nil {
        // handle error
    }
    
    // VIOLATION: Inline mapping logic in handler creates Fat Handler
    user := &domain.User{
        Name:      req.Name,
        Email:     req.Email,
        CreatedAt: time.Now(),
        // ... many more fields
    }
    
    // VIOLATION: No nil-pointer safety for nested objects
    parentName := user.Parent.Name  // PANIC if user.Parent is nil!
    
    result, err := h.service.Create(c.Request.Context(), user)
    // ...
}
```

### REQUEST VALIDATION & ERROR HANDLING (MANDATORY)
**For request body validation using `c.ShouldBindJSON`, you MUST use `customerror.NewBadRequestWithData` to handle binding errors with detailed validation information.**

#### ✅ CORRECT VALIDATION PATTERN
```go
// Handler with proper validation error handling
func (h *StudentHandler) Create(c *gin.Context) {
    var req dto.CreateStudentRequest
    if err := c.ShouldBindJSON(&req); err != nil {
        // ✅ CORRECT: Use NewBadRequestWithData for validation errors
        _ = c.Error(customerror.NewBadRequestWithData("Invalid request data", err, validation.GetValidationErrors(err)))
        return
    }
    
    // Continue with business logic...
    student, err := h.service.Create(c.Request.Context(), &req)
    if err != nil {
        _ = c.Error(err)
        return
    }
    
    utils.HandleResponse(c, http.StatusCreated, "Student created successfully", "CREATE_SUCCESS", student)
}
```

#### ✅ CUSTOM ERROR TYPES FOR VALIDATION
Use appropriate custom error types for different validation scenarios:

```go
// Validation errors with detailed data
_ = c.Error(customerror.NewBadRequestWithData("Invalid email format", validationErr, validationData))

// General bad requests
_ = c.Error(customerror.NewBadRequest("Missing required fields", err))

// Not found errors
_ = c.Error(customerror.NewNotFound("Student not found", dbErr))  

// Internal server errors
_ = c.Error(customerror.NewInternalServerError("Database connection failed", connErr))

// Unauthorized errors  
_ = c.Error(customerror.NewUnauthorized("Insufficient permissions", permErr))

// Forbidden errors
_ = c.Error(customerror.NewForbidden("Access denied", authErr))
```

### SERVICE LAYER PURITY & CONTEXT CANCELLATION (FRAMEWORK AGNOSTIC)
- **Mandatory First Parameter (Context):** ALL Service and Repository layer methods MUST accept standard standard library `context.Context` as their VERY FIRST parameter to support timeout and request cancellation rules. 
- **Service Purity:** The Service layer MUST be 100% clean and agnostic to any web framework. NEVER pass HTTP Contexts (e.g., `echo.Context` or `gin.Context`) into the Service layer.
- **The Flow:** 
  1. **Handler** binds the HTTP Request to a Delivery DTO.
  2. **Handler** calls a mapping method (e.g., `req.ToDomain()`) to map the DTO into a pure `Domain Entity`.
  3. **Handler** extracts the standard context (e.g., `c.Request().Context()`) and passes it as the FIRST parameter, along with the `Domain Entity`, to the **Service** (e.g., `svc.Create(ctx, domainEntity)`).
  4. **Service** executes pure business logic using the context and returns a `Domain Entity`.
  5. **Handler** maps the returned `Domain Entity` into a `Response DTO` and sends the JSON.
- Services MUST be completely framework-agnostic 
- Services must NEVER receive `gin.Context` or other framework-specific types
- Business logic must be isolated from HTTP/web framework concerns

#### ✅ CORRECT PATTERN EXAMPLE
```go
// Service receives only standard context and DTOs
func (s *UserService) Create(ctx context.Context, req *dto.CreateUserRequest) (*dto.UserResponse, error) {
    // Context cancellation - ALWAYS use defer cancel() for database operations
    ctx, cancel := context.WithTimeout(ctx, 5*time.Second)
    defer cancel()

    // Business logic here - no framework dependencies
    // All repository calls use the context with timeout
    user, err := s.repo.Create(ctx, req)
    if err != nil {
        return nil, fmt.Errorf("create user: %w", err)
    }
    return &dto.UserResponse{...}, nil
}

// Repository with context propagation
func (r *userRepository) Create(ctx context.Context, req *dto.CreateUserRequest) (*domain.User, error) {
    var user domain.User
    // WithContext ensures cancellation propagates to database driver
    err := r.db.WithContext(ctx).Create(&domain.User{
        Name:  req.Name,
        Email: req.Email,
    }).Error
    if err != nil {
        return nil, fmt.Errorf("insert user: %w", err)
    }
    return &user, nil
}

// Handler handles framework-specific concerns
func (h *UserHandler) Create(c *gin.Context) {
    var req dto.CreateUserRequest
    if err := c.ShouldBindJSON(&req); err != nil {
        // Handle validation errors through centralized error handling
        _ = c.Error(customerror.NewBadRequestWithData("Invalid request data", err, validation.GetValidationErrors(err)))
        return
    }

    // Pass standard context and DTO to service
    result, err := h.service.Create(c.Request.Context(), &req)
    if err != nil {
        // All errors go through centralized error middleware
        _ = c.Error(err)
        return
    }

    // Only success uses HandleResponse
    utils.HandleResponse(c, http.StatusCreated, "User created successfully", "CREATE_SUCCESS", result)
}
```

#### ❌ INCORRECT - Missing Context Cancellation
```go
// WRONG: No timeout or cancellation handling
func (s *UserService) Create(ctx context.Context, req *dto.CreateUserRequest) (*dto.UserResponse, error) {
    // VIOLATION: No context.WithTimeout - database query could hang indefinitely
    user, err := s.repo.Create(ctx, req)  // No timeout protection
    return &dto.UserResponse{...}, nil
}
```

### FILE SIZE LIMITS & CODE SPLITTING (MANDATORY)
- **ABSOLUTE HARD LIMIT**: NO single Go file is allowed to exceed 300 lines of code.
- **SUB-DOMAIN SPLITTING**: Large files MUST be split into smaller logically grouped files within the SAME package.
- **VIOLATIONS**: Files exceeding limits MUST be refactored immediately - NO EXCEPTIONS.

This rule ensures maintainable, readable code that follows Clean Architecture principles while preventing monolithic files that become difficult to manage.