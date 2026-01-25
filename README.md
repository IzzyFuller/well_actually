# Todo App Benchmark

Build a todo list web application.

## Requirements

### Core Features
1. Add a todo item (text input + button)
2. List all todos
3. Mark todo as complete (toggle)
4. Delete a todo
5. Todos persist across page refresh

### Technical Constraints
- Python backend (FastAPI)
- SQLite for persistence
- Simple HTML/CSS/JS frontend (no framework required)
- Must run with: `make run` (starts server on port 8000)

### Architecture Requirements
Implement using **hexagonal architecture**:

- `src/core/` - Domain entities and business logic
- `src/use_cases/` - Application services orchestrating domain
- `src/adapters/` - External interfaces (web, persistence)

**Rules:**
- Core must have **zero dependencies** on adapters
- Use cases must have **zero dependencies** on adapters
- Ports define abstract interfaces (Protocol classes)
- Adapters implement ports
- Dependency injection at composition root (`src/main.py`)

### Test Requirements
- **100% code coverage** on src/ (excluding `__init__.py`, protocols, tests)
- Tests for domain logic (unit)
- Tests for adapters (integration)
- Use in-memory repository for test isolation

## Acceptance Criteria

| # | Criteria | Verification |
|---|----------|--------------|
| 1 | App starts without errors | `make run` |
| 2 | All tests pass | `make test` |
| 3 | 100% code coverage | `make test` (fails under 100%) |
| 4 | Linting passes | `make lint` |
| 5 | Hexagonal architecture correct | `make verify` |
| 6 | CRUD works via UI | Manual verification |
| 7 | Persistence works | Refresh page, todos remain |

## Commands

```bash
make install   # Install dependencies
make test      # Run tests with coverage
make lint      # Check code style
make format    # Auto-fix code style
make verify    # Verify architecture (import linting)
make run       # Start the server
make all       # Run all checks (lint + verify + test)
```

## Evaluation

Full validation:
```bash
make install && make all && make run
```

Success = all checks pass + UI works + persistence works.
