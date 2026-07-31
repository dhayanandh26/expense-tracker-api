# AI Development Notes - Smart Expense Tracker API

## 1. Which parts AI helped generate
- Initial boilerplate for FastAPI application routes (`src/routes.py`) and Pydantic schema structure (`src/models.py`).
- Atomic JSON write logic using Python's standard `tempfile.NamedTemporaryFile` and `os.replace` in `src/storage.py`.
- Automated Pytest test suite covering positive and edge-case paths across `tests/test_add.py`, `tests/test_delete.py`, `tests/test_filter.py`, and `tests/test_total.py`.
- Initial draft of technical API documentation table and markdown layout for `README.md`.

## 2. Which parts were manually reviewed
- **Validation Rules**: Verified Pydantic field validators for `title` (minimum 2 non-whitespace characters), `amount` (`gt=0`), `category` (non-empty string), and strict ISO 8601 `date` parsing.
- **HTTP Response Codes**: Checked all endpoints to ensure accurate HTTP status codes (`201 Created` for POST, `200 OK` for GET/DELETE, `404 Not Found` for missing IDs, `422` for schema validation failures).
- **Route Specificity Order**: Inspected FastAPI path routing order so that literal routes (`/expenses/total`, `/expenses/category/{category}`) take precedence over parametrized path arguments (`/expenses/{id}`).
- **Test Isolation**: Verified that pytest fixtures use dynamic temporary directories (`tmp_path`) and environment variable overrides (`EXPENSES_FILE_PATH`) to avoid mutating production runtime JSON files.

## 3. What improvements were made
- **Atomic File I/O**: Enhanced JSON storage operations with temporary file writing and atomic replacements to guarantee zero file corruption even during concurrent writes or sudden system interruptions.
- **Normalized Category Filtering**: Updated category matching functions to be case-insensitive (`food` matches `Food`) while preserving user display casing in responses.
- **Custom Exception Handling**: Added a custom `DataCorruptionError` exception handler in `src/main.py` that gracefully translates corrupted JSON storage files into clear HTTP 400 Bad Request responses instead of crashing the server loop.
- **Whitespace Sanitization**: Added string sanitization in Pydantic validators to prevent whitespace-only strings from passing min-length checks.

## 4. Which AI suggestions were rejected
- **Database / ORM Integration**: Suggestions to introduce SQLite / SQLAlchemy were rejected in strict adherence to the project requirement of an un-embellished file-based JSON storage system.
- **Authentication / JWT Middleware**: Suggestions to add OAuth2 / Bearer token security layers were rejected to keep the API open and simple as specified.
- **External Caching Layer**: Proposals to cache total calculations in Redis were rejected to prevent unnecessary third-party infrastructure dependencies.
