# CodeInSight

AI-powered code review and improvement system built from scratch with Python.

## What you get

- FastAPI backend for review APIs
- Streamlit frontend for interactive reviews
- Rule-based static analysis engine
- Optional OpenAI augmentation (`OPENAI_API_KEY`)
- PostgreSQL persistence for review history
- Starter test suite

## Project structure

```text
CodeInSight/
  backend/
    db.py
    entities.py
    main.py
    models.py
    repository.py
    providers.py
    review_engine.py
  frontend/
    app.py
  tests/
    test_review_engine.py
  requirements.txt
  .env.example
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

## Example API call

```bash
curl -X POST "http://127.0.0.1:8000/review" ^
  -H "Content-Type: application/json" ^
  -d "{\"code\":\"print('hello')\",\"language\":\"python\",\"use_llm\":false}"
```

## Review history API

```bash
curl "http://127.0.0.1:8000/reviews?limit=10"
```

## Next upgrades

- Add repo ingestion (GitHub URL -> file fetch -> batch review)
- Add language-specific linters (ruff, eslint, bandit, semgrep)
- Add auth + team dashboards + review history
- Add CI checks and PR comment bot
