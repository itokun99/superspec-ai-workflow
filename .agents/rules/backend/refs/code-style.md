## Code Style Rules

### Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Packages | lowercase, single word | `service`, `handler`, `domain` |
| Files | snake_case | `student_service.go` |
| Interfaces | -er suffix | `StudentRepository`, `AuthService` |
| Structs | PascalCase | `Student`, `UserService` |
| Functions/Methods | PascalCase (exported), camelCase (private) | `GetStudent`, `validateInput` |
| Constants | PascalCase or UPPER_SNAKE_CASE | `StatusActive`, `MAX_RETRY` |
| Errors | ErrPrefix | `ErrStudentNotFound`, `ErrInvalidInput` |

### Error Handling

**ALWAYS handle errors explicitly:**

```go
// ✅ CORRECT
func (s *StudentService) GetByID(ctx context.Context, id uint) (*domain.Student, error) {
    student, err := s.repo.FindByID(ctx, id)
    if err != nil {
        return nil, fmt.Errorf("failed to find student: %w", err)
    }
    return student, nil
}

// ❌ WRONG - Ignoring error
func (s *StudentService) GetByID(ctx context.Context, id uint) (*domain.Student, error) {
    student, _ := s.repo.FindByID(ctx, id) // DON'T DO THIS
    return student, nil
}
```

### Context Usage

**ALWAYS pass context as first parameter:**

```go
// ✅ CORRECT
func (s *StudentService) Create(ctx context.Context, req *dto.CreateStudentRequest) (*domain.Student, error)

// ❌ WRONG
func (s *StudentService) Create(req *dto.CreateStudentRequest) (*domain.Student, error)
```

### Repository Pattern

```go
// Repository interface
type StudentRepository interface {
    FindByID(ctx context.Context, id uint) (*domain.Student, error)
    FindAll(ctx context.Context, filter *dto.StudentFilter) ([]domain.Student, int64, error)
    Create(ctx context.Context, student *domain.Student) error
    Update(ctx context.Context, student *domain.Student) error
    Delete(ctx context.Context, id uint) error
}

// Repository implementation
type studentRepository struct {
    db *gorm.DB
}

func NewStudentRepository(db *gorm.DB) StudentRepository {
    return &studentRepository{db: db}
}
```

### Service Layer Pattern

```go
type StudentService interface {
    GetByID(ctx context.Context, id uint) (*dto.StudentResponse, error)
    GetAll(ctx context.Context, filter *dto.StudentFilter) (*dto.StudentListResponse, error)
    Create(ctx context.Context, req *dto.CreateStudentRequest) (*dto.StudentResponse, error)
    Update(ctx context.Context, id uint, req *dto.UpdateStudentRequest) (*dto.StudentResponse, error)
    Delete(ctx context.Context, id uint) error
}

type studentService struct {
    repo   StudentRepository
    cache  cache.Repository
    logger *zap.Logger
}

func NewStudentService(repo StudentRepository, cache cache.Repository, logger *zap.Logger) StudentService {
    return &studentService{
        repo:   repo,
        cache:  cache,
        logger: logger,
    }
}
```

### Handler Pattern

```go
type StudentHandler struct {
    service StudentService
    logger  *zap.Logger
}

func NewStudentHandler(service StudentService, logger *zap.Logger) *StudentHandler {
    return &StudentHandler{
        service: service,
        logger:  logger,
    }
}

func (h *StudentHandler) RegisterRoutes(rg *gin.RouterGroup, authMiddleware gin.HandlerFunc) {
    students := rg.Group("/students")
    students.Use(authMiddleware)
    {
        students.GET("", h.GetAll)
        students.GET("/:id", h.GetByID)
        students.POST("", h.Create)
        students.PUT("/:id", h.Update)
        students.DELETE("/:.id", h.Delete)
    }
}
```

### DTO Pattern

```go
// Request DTO
type CreateStudentRequest struct {
    Name        string `json:"name" validate:"required,min=3"`
    Email       string `json:"email" validate:"required,email"`
    Phone       string `json:"phone" validate:"required"`
    ClassID     uint   `json:"class_id" validate:"required"`
    AcademyHubID    uint   `json:"academyhub_id" validate:"required"`
}

// Response DTO
type StudentResponse struct {
    ID        uint   `json:"id"`
    Name      string `json:"name"`
    Email     string `json:"email"`
    Phone     string `json:"phone"`
    ClassID   uint   `json:"class_id"`
    ClassName string `json:"class_name,omitempty"`
    AcademyHubID  uint   `json:"academyhub_id"`
    AcademyHubName string `json:"academyhub_name,omitempty"`
    CreatedAt string `json:"created_at"`
    UpdatedAt string `json:"updated_at"`
}

// List Response
type StudentListResponse struct {
    Data       []StudentResponse `json:"data"`
    Total      int64             `json:"total"`
    Page       int               `json:"page"`
    PageSize   int               `json:"page_size"`
    TotalPages int               `json:"total_pages"`
}
```

### Domain Model Pattern

```go
type Student struct {
    gorm.Model
    Name     string `gorm:"size:255;not null" json:"name"`
    Email    string `gorm:"size:255;not null;uniqueIndex" json:"email"`
    Phone    string `gorm:"size:20" json:"phone"`
    ClassID  uint   `gorm:"index" json:"class_id"`
    AcademyHubID uint   `gorm:"index" json:"academyhub_id"`
    
    // Relations
    Class  *Class  `gorm:"foreignKey:ClassID" json:"class,omitempty"`
    AcademyHub *AcademyHub `gorm:"foreignKey:AcademyHubID" json:"academyhub,omitempty"`
    Parent *Parent `gorm:"foreignKey:StudentID" json:"parent,omitempty"`
}

func (Student) TableName() string {
    return "students"
}
```