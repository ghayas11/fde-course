# Ghayas Ali — Portfolio

Personal portfolio built with Astro, Tailwind CSS, and React.

## Folder structure

- `frontend/` — Astro, React, Tailwind CSS, public assets, and frontend dependencies
- `backend/` — FastAPI application, API models, schemas, tests, and Python dependencies
- `database/` — PostgreSQL configuration, Docker Compose stack, and local database data

## Run the frontend

```sh
cd frontend
corepack pnpm install
corepack pnpm dev
```

Open `http://127.0.0.1:4321/fde-course`.

Set `PUBLIC_API_URL=http://127.0.0.1:8000/api/v1` in `frontend/.env`.
When this variable is not set, the frontend uses built-in project and skill
fallbacks, hides the API-backed likes control, and opens the user's email client
for contact submissions. For local development, set
`PUBLIC_API_URL=http://127.0.0.1:8000/api/v1`. Start the Docker backend before
starting the frontend so projects, skills, likes, and contact submissions can
use the API.

## Run the backend

```sh
cd backend
py -3.15 -m pip install -r requirements.txt
py -3.15 -m uvicorn app.main:app --reload --port 8000
```

Open `http://127.0.0.1:8000/docs`.

## Run PostgreSQL and the API with Docker

```sh
cd database
docker compose up --build
```

## Deploy

Theme credit: based on the [DarkMinimal theme](https://github.com/Gothsec/dark-minimal) by Andres Hernandez, distributed by ThemeWagon.
