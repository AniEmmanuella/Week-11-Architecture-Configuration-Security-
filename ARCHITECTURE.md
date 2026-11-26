# Architecture and data flow

```text
HTTP Client
    |
    v
FastAPI route layer (app/main.py)
    |  request parsing, authentication, HTTP status codes
    v
TaskService (app/service.py)
    |  business validation and orchestration
    v
TaskRepository (app/repository.py)
    |  parameterised SQL; persistence only
    v
SQLite database (path from environment)
```

## Separation of concerns
- Routes handle HTTP concerns and API-key authentication.
- Service owns business rules and input validation.
- Repository owns SQL and database access.
- Configuration is loaded from environment variables, not hard-coded credentials.
