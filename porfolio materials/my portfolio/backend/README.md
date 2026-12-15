# Portfolio FastAPI Backend

FastAPI and PostgreSQL backend for the portfolio.

## Run with Docker

```sh
cd database
docker compose up --build
```

API documentation: http://localhost:8000/docs

## Run locally

```sh
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Set `DATABASE_URL` to a PostgreSQL connection string before starting.
