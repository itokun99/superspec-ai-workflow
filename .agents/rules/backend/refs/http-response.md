## HTTP Response Format

### SUCCESS RESPONSES (USE utils.HandleResponse)
For successful responses, use the standardized `utils.HandleResponse` utility:

```go
// Success response
utils.HandleResponse(c, http.StatusOK, "Operation completed successfully", "SUCCESS_CODE", data)
```

### PAGINATED RESPONSES (USE utils.HandleResponseWithPagination)
For paginated responses, use the specialized `utils.HandleResponseWithPagination` utility:

```go
// Paginated response  
utils.HandleResponseWithPagination(c, http.StatusOK, "Data retrieved successfully", "LIST_SUCCESS", students, total, page, pageSize)
```

This utility automatically calculates and includes the proper pagination metadata in the response.

### ERROR RESPONSES (USE c.Error() - MANDATORY)
**You are STRICTLY FORBIDDEN from using `utils.HandleResponse` or inline `c.JSON()` for error cases.**

All errors MUST be passed to the global error middleware using `c.Error()`:

```go
// ✅ CORRECT - Error handling through global middleware
if err := c.ShouldBindJSON(&req); err != nil {
    _ = c.Error(customerror.NewBadRequest("Invalid request data", err))
    return
}

student, err := h.service.Create(c.Request.Context(), &req)
if err != nil {
    _ = c.Error(err) // All service errors go through middleware
    return
}

// Only success uses HandleResponse
utils.HandleResponse(c, http.StatusCreated, "Student created successfully", "CREATE_SUCCESS", student)
```

### CUSTOM ERROR TYPES (RECOMMENDED)
Use custom error types from `pkg/customerror` for consistent error handling:

```go
_ = c.Error(customerror.NewBadRequest("Invalid email format", validationErr))
_ = c.Error(customerror.NewNotFound("Student not found", dbErr))  
_ = c.Error(customerror.NewInternalServerError("Database connection failed", connErr))
_ = c.Error(customerror.NewUnauthorized("Insufficient permissions", permErr))
_ = c.Error(customerror.NewForbidden("Access denied", authErr))
```

### VIOLATION EXAMPLES (STRICTLY FORBIDDEN):
```go
// ❌ WRONG - Direct c.JSON error responses
c.JSON(http.StatusBadRequest, gin.H{
    "success": false,
    "error": gin.H{
        "code": "VALIDATION_ERROR",
        "message": "Invalid input data",
    },
})

// ❌ WRONG - Using HandleResponse for errors
utils.HandleResponse(c, http.StatusBadRequest, "Invalid request", "VALIDATION_ERROR", nil)

// ❌ WRONG - Mixed success/error handling
if err != nil {
    utils.HandleResponse(c, http.StatusInternalServerError, "Server error", "SERVER_ERROR", nil)
    return
}
utils.HandleResponse(c, http.StatusOK, "Success", "SUCCESS", data)
```

### ENFORCEMENT PROTOCOL:
- **ALL ERRORS** → `c.Error(err)`
- **SIMPLE SUCCESS** → `utils.HandleResponse()`
- **PAGINATED SUCCESS** → `utils.HandleResponseWithPagination()`
- **NEVER MIX** → Don't use the same function for both success and error cases
- **CENTRALIZED HANDLING** → Let the global error middleware handle all error formatting

This ensures consistent, maintainable error handling across the entire application.