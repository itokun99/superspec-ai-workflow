## File Structure

### STANDARD CLEAN ARCHITECTURE LAYOUT
```
internal/
├── domain/           # GORM models + repository interfaces + constants
│   ├── student.go
│   ├── constant.go   # Centralized constants (status, access levels, etc.)
│   └── student_repository.go
├── dto/              # Request/Response types (MUST be separate directory)
│   └── student.go
├── repository/       # Data access layer implementations
│   └── student_repository.go
├── service/          # Business logic (framework-agnostic)
│   └── student_service.go
├── handler/          # HTTP handlers (framework-dependent)
│   └── student_handler.go
└── middleware/       # HTTP middleware
    ├── auth.go
    └── permission.go
```

### SUB-DOMAIN SPLITTING FOR LARGE FILES (>300 LINES)
When any file exceeds 300 lines, split it into logically grouped files within the SAME package:

#### Repository Splitting Example:
```
# Before: student_repository.go (500+ lines)
# After:
repository/
├── student_profile_repository.go    # Profile-related operations
├── student_activity_repository.go   # Activity/attendance operations  
├── student_enrollment_repository.go # Enrollment management
└── student_payment_repository.go    # Payment/finance operations
```

#### Service Splitting Example:
```
# Before: canteen_service.go (400+ lines)  
# After:
service/
├── canteen_product_service.go     # Product management
├── canteen_transaction_service.go # Transaction processing
├── canteen_inventory_service.go   # Inventory management
└── canteen_report_service.go      # Reporting functionality
```

#### DTO Splitting Example:
```
# Before: user.go (600+ lines)
# After:
dto/
├── user_profile.go        # Profile-related DTOs
├── user_attendance.go     # Attendance-related DTOs
├── user_permission.go     # Permission-related DTOs  
├── user_payment.go        # Payment-related DTOs
└── user_settings.go       # Settings-related DTOs
```

### ENFORCEMENT RULES:
- **300-LINE HARD LIMIT**: NO file may exceed 300 lines of code
- **SAME PACKAGE**: All split files must remain in the same logical package
- **LOGICAL GROUPING**: Files should be grouped by functional area, not arbitrary splits
- **NO CROSS-DEPENDENCIES**: Avoid creating unnecessary dependencies between split files

This structure ensures maintainable, readable code while preventing monolithic files that become difficult to manage.