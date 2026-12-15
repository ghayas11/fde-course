from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.main import create_app


def test_portfolio_api(tmp_path):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'test.db'}",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(engine)

    with TestClient(create_app(engine)) as client:
        health = client.get("/api/v1/health")
        assert health.status_code == 200
        assert health.json() == {"status": "ok", "database": "connected"}

        projects = client.get("/api/v1/projects")
        assert projects.status_code == 200
        assert len(projects.json()) == 3

        skills = client.get("/api/v1/skills")
        assert skills.status_code == 200
        assert len(skills.json()) == 9

        likes = client.post("/api/v1/likes")
        assert likes.status_code == 200
        assert likes.json() == {"count": 1}

        contact = client.post(
            "/api/v1/contact",
            json={
                "name": "Test User",
                "email": "test@example.com",
                "message": "I would like to discuss a project.",
            },
        )
        assert contact.status_code == 201
