## Import Organization (STRICT)

```go
// 1. Standard library
import (
    "context"
    "fmt"
    "net/http"
)

// 2. Third-party packages (alphabetical)
import (
    "github.com/gin-gonic/gin"
    "go.uber.org/zap"
    "gorm.io/gorm"
)

// 3. Internal packages - platform (alphabetical)
import (
    "github.com/example-org/academyhub-backend/internal/platform/database"
    "github.com/example-org/academyhub-backend/internal/platform/redis"
)

// 4. Internal packages - domain/services (alphabetical)
import (
    "github.com/example-org/academyhub-backend/internal/domain"
    "github.com/example-org/academyhub-backend/internal/dto"
    "github.com/example-org/academyhub-backend/internal/repository"
    "github.com/example-org/academyhub-backend/internal/service"
)

// 5. Internal packages - handlers (alphabetical)
import (
    "github.com/example-org/academyhub-backend/internal/handler"
    "github.com/example-org/academyhub-backend/internal/middleware"
)

// 6. Local imports
import (
    "github.com/example-org/academyhub-backend/pkg/customerror"
    "github.com/example-org/academyhub-backend/utils"
)
```