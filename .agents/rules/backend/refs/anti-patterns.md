## ANTI-PATTERNS (STRICTLY FORBIDDEN)

### ❌ SERVICES RECEIVING DOMAIN MODELS
**Problem**: Tight coupling between delivery and domain layers
**Example**: 
```go
// VIOLATION: Service receiving domain model
func (s *StudentService) CreateStudent(ctx context.Context, student *domain.Student) error
```
**Impact**: Handlers must know domain model structure, validation becomes scattered, impossible to evolve domain independently

### ❌ REPOSITORY INTERFACES OUTSIDE DOMAIN LAYER
**Problem**: Import cycles and dependency direction violations
**Example**:
```go
// VIOLATION: Repository interface in service layer
// File: internal/service/student_repository.go
type StudentRepository interface { ... }
```
**Impact**: Breaks Clean Architecture dependency rule, creates circular imports

### ❌ INLINE DTO DEFINITIONS
**Problem**: Scattered data contracts, poor reusability
**Example**:
```go
// VIOLATION: DTO defined inline in handler
func (h *UserHandler) Create(c *gin.Context) {
    type createUserRequest struct {  // VIOLATION!
        Name  string `json:"name"`
        Email string `json:"email"`
    }
    var req createUserRequest
    // ...
}
```
**Impact**: Cannot reuse DTOs, inconsistent validation, duplicated code

### ❌ FRAMEWORK DEPENDENCIES IN SERVICES
**Problem**: Service layer contaminated with web framework concerns
**Example**:
```go
// VIOLATION: Service receiving gin.Context
func (s *UserService) Create(c *gin.Context) error {
    // Business logic mixed with HTTP concerns
    userID := c.Param("id")  // VIOLATION!
    // ...
}
```
**Impact**: Impossible to test service without HTTP context, cannot reuse service in other contexts

### ❌ FAT HANDLERS & MISSING MAPPER PATTERN
**Problem**: Handlers contain extensive inline mapping logic, creating Fat Handlers that are hard to test and maintain
**Example**:
```go
// VIOLATION: Fat Handler with inline mapping logic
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
**Impact**: Handler becomes bloated with business logic, mapping logic is not reusable, prone to panics from nil-pointer dereferences, violates single responsibility principle