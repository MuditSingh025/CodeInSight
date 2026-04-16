# CodeInSight 

A FastAPI-based backend system that analyzes code and stores review history.

## Overview

CodeInSight is a backend application built using FastAPI that allows users to submit code for analysis and retrieve previous review history. The system processes code input and returns structured feedback, while storing results in a database for future access.

## Features

- Submit code for review via API  
- Process code using a review engine  
- Store review results in a database  
- Retrieve past reviews with history endpoint  
- Health check endpoint for service status

  ## Tech Stack

- FastAPI  
- PostgreSQL  
- SQLAlchemy  
- Python  
  
## Project structure

```text
CodeInSight/
backend/
frontend/
tests/
alembic/
.env.example
.gitignore
README.md
alembic.ini
requirements.txt
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Configure environment:

```bash
copy .env.example .env
```

Then set `OPENAI_API_KEY` in `.env`.
Set `DATABASE_URL` in `.env` (example for your setup):

```env
DATABASE_URL=postgresql+psycopg2://postgres:tiger@localhost:5432/codeinsight
```

4. Create PostgreSQL database:

```sql
CREATE DATABASE codeinsight;
```

5. Run migrations:

```bash
python -m alembic upgrade head
```

## Run backend

```bash
python -m uvicorn backend.main:app --reload
```

API docs: `http://127.0.0.1:8000/docs`

When schema changes in the future:

```bash
python -m alembic revision --autogenerate -m "describe change"
python -m alembic upgrade head
```

## Run frontend

In another terminal:

```bash
python -m streamlit run frontend/app.py
```

## 📊 API Endpoints

### Health Check
GET /health

Response:
```json
{
  "status": "ok"
}
POST /review

Request:
{
  "code": "print('hello')",
  "language": "python",
  "use_llm": false
}

---

## 🔹 Fix Future Improvements

```md
## 🔮 Future Improvements

- Advanced code complexity analysis  
- Better optimization suggestions  
- Multi-language support  
- Authentication system  
- GitHub repository integration  
