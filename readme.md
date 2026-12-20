# TaskFlow – FastAPI Task Manager

A beginner-friendly task management application built with Python, FastAPI, SQLite, HTML, CSS, and JavaScript. Use the web interface to create, view, edit, complete, filter, and delete tasks.

## Requirements

- Python 3.10 or newer
- `pip` (included with most Python installations)

## Run locally

Open a terminal in the project directory (the directory containing `requirements.txt`) and follow the instructions for your operating system.

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload
```

If PowerShell blocks virtual environment activation, you can run the commands without activating it by using `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe -m uvicorn app.main:app --reload`.

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The development server runs at <http://127.0.0.1:8000>. Open that address in your browser to use TaskFlow. Stop the server with **Ctrl+C** in the terminal.

## API documentation

FastAPI provides interactive API documentation while the server is running:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

The task endpoints are under `/api/tasks`. For example, `GET /api/tasks` lists tasks, and `GET /api/tasks?completed=true` lists completed tasks. The interactive docs show the request fields and let you try each endpoint.

## Testing

The API tests use [pytest](https://pytest.org/) with FastAPI's `TestClient` and an isolated in-memory SQLite database. SQLAlchemy manages the test database, and `StaticPool` keeps the shared database connection available while tests run.

Install the project dependencies first, then run the complete test suite from the project root:

```powershell
py -m pytest
```

On macOS or Linux, use:

```bash
python -m pytest
```

To stop after the first failure, run `pytest -x`. To run a specific test file or test, use `pytest tests/test_tasks.py` or `pytest tests/test_tasks.py::test_create_task`.

The shared `client` fixture in `tests/conftest.py`:

- creates a fresh set of database tables before each test,
- replaces the application's database dependency with a SQLAlchemy test session,
- provides a FastAPI `TestClient`,
- removes the dependency override and drops the tables after each test.

The test suite currently covers:

- creating tasks,
- retrieving all tasks and a single task,
- updating task fields while preserving omitted fields,
- deleting tasks,
- returning `404` responses for missing tasks,
- rejecting empty or missing task titles with `422` validation responses,
- filtering tasks by completion status.

## Data storage

SQLite tables are created automatically when the app starts. The database file, `tasks.db`, is stored in the current working directory. Keep running the app from the project directory so it uses the expected database location. The database is ignored by Git and is not included in a fresh checkout.

## Project layout

```text
app/        FastAPI routes, database setup, models, and schemas
static/     Browser interface (HTML, CSS, and JavaScript)
tests/      pytest fixtures and API test cases
requirements.txt
            Python dependencies
```
