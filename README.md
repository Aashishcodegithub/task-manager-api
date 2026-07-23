# Task Manager API

A RESTful API for managing tasks, built with FastAPI and SQLAlchemy.

## Overview
This is a learning project focused on backend fundamentals — REST API design, database modeling, authentication, and containerization.

## Tech Stack
- **Framework:** FastAPI
- **Database:** MySQL (via SQLAlchemy ORM)
- **Authentication:** JWT (planned)
- **Package Manager:** uv

## Project Structure
app/
init.py
main.py          # FastAPI app entry point
database.py      # Database connection setup
model.py          # SQLAlchemy models (User, Task)
requirements.txt
## Setup

1. Create virtual environment:
```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies:
```bash
uv pip install -r requirements.txt
```

3. Configure database connection in `app/database.py`

4. Run the server:
```bash
uvicorn app.main:app --reload
```

5. Visit `http://localhost:8000`

## Current Status
🔨 In Development — Basic server setup complete

## Roadmap
- [x] FastAPI server setup
- [x] Database connection (SQLAlchemy)
- [x] User & Task models
- [ ] Pydantic schemas
- [ ] CRUD endpoints for tasks
- [ ] JWT authentication
- [ ] Password hashing
- [ ] Unit tests (pytest)
- [ ] Docker containerization

## Learning Goals
Building this project to strengthen backend fundamentals — REST APIs, database design, authentication, and deployment practices for production-ready systems.