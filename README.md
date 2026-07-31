# Smart Expense Tracker API

A production-quality REST API for personal and team expense tracking built with Python 3.12+, FastAPI, Pydantic v2, and a reliable JSON file-based storage engine.

---

## Features

- **CRUD Expense Management**: Create, view, filter, and delete expense entries.
- **Automatic ID Generation**: Unique incremental integer IDs assigned automatically upon entry creation.
- **Category Filtering & Aggregation**: Instant overall totals and category-specific expense aggregations.
- **Robust Data Validation**: Strict type checking and value validation powered by Pydantic models (minimum title length, positive non-zero amounts, ISO 8601 dates).
- **Safe Persistence**: File storage with atomic write swaps preventing data corruption.
- **Automated OpenAPI / Swagger Specs**: Interactive documentation auto-generated at `/docs`.

---

## Project Structure

```text
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── .gitignore
├── requirements.txt
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   ├── utils.py
│   └── __init__.py
│
├── data/
│   └── expenses.json
│
└── tests/
    ├── test_add.py
    ├── test_delete.py
    ├── test_filter.py
    ├── test_total.py
    └── __init__.py
```

---

## Installation

Ensure you have **Python 3.12+** installed.

Clone or download the repository and install the dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Server

To launch the FastAPI development server:

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## Testing

Run the test suite using `pytest`:

```bash
pytest
```

---

## API Endpoints

| Method | Endpoint | Description | Status Code |
| :--- | :--- | :--- | :--- |
| `POST` | `/expenses` | Create a new expense | `201 Created` |
| `GET` | `/expenses` | Retrieve all expenses | `200 OK` |
| `GET` | `/expenses/category/{category}` | Filter expenses by category | `200 OK` |
| `GET` | `/expenses/total` | Calculate overall total sum | `200 OK` |
| `GET` | `/expenses/total/{category}` | Calculate category expense total | `200 OK` |
| `DELETE` | `/expenses/{id}` | Delete an expense by integer ID | `200 OK` / `404 Not Found` |

---

## Example Requests & Responses

### 1. Create Expense (`POST /expenses`)

**Request Payload:**
```json
{
  "title": "Pizza",
  "amount": 250,
  "category": "Food",
  "date": "2026-07-31"
}
```

**Response (`201 Created`):**
```json
{
  "id": 1,
  "title": "Pizza",
  "amount": 250,
  "category": "Food",
  "date": "2026-07-31"
}
```

---

### 2. Get All Expenses (`GET /expenses`)

**Response (`200 OK`):**
```json
[
  {
    "id": 1,
    "title": "Pizza",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
  }
]
```

---

### 3. Filter by Category (`GET /expenses/category/Food`)

**Response (`200 OK`):**
```json
[
  {
    "id": 1,
    "title": "Pizza",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
  }
]
```

---

### 4. Overall Total (`GET /expenses/total`)

**Response (`200 OK`):**
```json
{
  "total": 250
}
```

---

### 5. Category Total (`GET /expenses/total/Food`)

**Response (`200 OK`):**
```json
{
  "category": "Food",
  "total": 250
}
```

---

### 6. Delete Expense (`DELETE /expenses/1`)

**Response (`200 OK`):**
```json
{
  "message": "Expense deleted successfully"
}
```

---

## Swagger Documentation

Interactive API documentation and schema explorer are built-in:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
