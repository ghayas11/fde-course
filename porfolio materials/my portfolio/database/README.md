# Portfolio Database

PostgreSQL is managed through `docker-compose.yml`.

The API container connects to PostgreSQL using `DATABASE_URL`.

```sh
docker compose up --build
```

Local SQLite testing data is stored as `portfolio.db`.
