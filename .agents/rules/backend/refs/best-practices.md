## Best Practices

### DO:
- ✅ Use interfaces for repositories and services
- ✅ Pass context as first parameter
- ✅ Wrap errors with context
- ✅ Use dependency injection
- ✅ Validate input with `validator` package
- ✅ Use structured logging (zap)
- ✅ Handle pagination in list endpoints
- ✅ Use transactions for multiple DB operations
- ✅ Follow Clean Architecture principles strictly

### DON'T:
- ❌ Ignore errors
- ❌ Use global variables
- ❌ Hardcode configuration values
- ❌ Use `interface{}` without type assertion
- ❌ Skip input validation
- ❌ Use panic for error handling
- ❌ Violate Clean Architecture principles