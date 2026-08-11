# Task Manager API

A FastAPI-based task management backend with SQLAlchemy models, MySQL support, and a clean foundation for authentication, CRUD, and deployment work.

## Overview

This project is a backend API built to practice production-style API design with FastAPI, SQLAlchemy, and relational database modeling. The codebase already includes the core application structure, database session management, domain models, and an initial task creation route.

## Highlights

- FastAPI application with a lightweight, modular structure
- SQLAlchemy ORM models for `User` and `Task`
- MySQL-ready database configuration
- Pydantic request and response schemas
- Router-based API structure for scaling endpoints cleanly
- JWT and password-hashing dependencies already included in the project stack

## Tech Stack

- FastAPI
- Uvicorn
- SQLAlchemy
- MySQL
- Pydantic
- python-jose
- passlib
- PyMySQL

## Project Structure

```text
app/
  __init__.py
  database.py      # Database engine, session, and dependency
  main.py          # FastAPI app entry point
  model.py         # SQLAlchemy models: User, Task
  routers/
    __init__.py
    task.py        # Task route scaffold
  schemas.py       # Pydantic schemas
main.py
requirements.txt
README.md
```

## Implemented So Far

- FastAPI app initialized in [`app/main.py`](app/main.py)
- Database connection and session dependency in [`app/database.py`](app/database.py)
- `User` and `Task` SQLAlchemy models in [`app/model.py`](app/model.py)
- Task and user Pydantic schemas in [`app/schemas.py`](app/schemas.py)
- Initial task creation route scaffold in [`app/routers/task.py`](app/routers/task.py)

## Current Status

The project is in active development and already has the core backend foundation in place. The next steps are to finish the remaining task CRUD endpoints, wire in authentication, and harden the API with tests and deployment support.

## Setup

1. Create and activate a virtual environment:

```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
uv pip install -r requirements.txt
```

3. Configure your MySQL connection in [`app/database.py`](app/database.py)

4. Run the app:

```bash
uvicorn app.main:app --reload
```

5. Open the API:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

## Roadmap

- [x] FastAPI foundation
- [x] SQLAlchemy models
- [x] Pydantic schemas
- [ ] Complete task CRUD endpoints
- [ ] Add JWT authentication
- [ ] Protect task routes per user
- [ ] Add filtering and pagination
- [ ] Write automated tests
- [ ] Add Docker support
- [ ] Improve deployment and environment handling

## Why This Project Matters

This repository demonstrates backend fundamentals that recruiters look for:

- REST API design
- ORM-based relational modeling
- Request and response validation
- Modular Python application structure
- Authentication-ready architecture
- Room for testing, containerization, and deployment

## Notes

- The repository is intentionally structured to grow into a production-style backend.
- JWT and password hashing libraries are already included in `requirements.txt`, so authentication can be added without redesigning the stack.

