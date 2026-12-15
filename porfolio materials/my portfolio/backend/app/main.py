import os
from collections.abc import Iterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.database import Base, build_engine
from app.models import ContactSubmission, LikeCounter, Project, Skill
from app.schemas import (
    ContactCreate,
    ContactCreated,
    LikeOut,
    ProjectOut,
    SkillOut,
)


def create_app(engine: Engine | None = None) -> FastAPI:
    database_engine = engine or build_engine()
    session_factory = sessionmaker(
        bind=database_engine,
        autoflush=False,
        expire_on_commit=False,
    )

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> Iterator[None]:
        Base.metadata.create_all(bind=database_engine)
        with session_factory.begin() as session:
            if session.scalar(select(LikeCounter).limit(1)) is None:
                session.add(LikeCounter(count=0))

            projects = [
                ("Fire and Smart Detector", "Sensor-based fire and safety detection system.", "/projects/fire-and-smart-detector.png"),
                ("Intelligent Energy Management System", "Data-driven intelligent energy management system.", "/projects/intelligent-energy-management.png"),
                ("Smart Gardening System", "Automated smart gardening and monitoring system.", "/projects/smart-gardening-system.png"),
            ]
            for title, description, image in projects:
                if session.scalar(select(Project).where(Project.title == title)) is None:
                    session.add(
                        Project(
                            title=title,
                            description=description,
                            image=image,
                            repository_url=None,
                            preview_url=None,
                            status="Completed",
                        )
                    )

            skills = [
                ("Languages", "C++"),
                ("Automation", "n8n"),
                ("Tools", "Microsoft Office"),
                ("Tools", "Git"),
                ("Soft skills", "Communication"),
                ("Soft skills", "Teamwork"),
                ("Soft skills", "Problem-solving"),
                ("Soft skills", "Time management"),
                ("Certifications", "Google Cybersecurity Certificate (Coursera)"),
            ]
            for category, name in skills:
                if session.scalar(select(Skill).where(Skill.name == name)) is None:
                    session.add(Skill(category=category, name=name))

        yield

    app = FastAPI(
        title="Ghayas Ali Portfolio API",
        version="1.0.0",
        description="Portfolio projects, skills, contact submissions, and likes.",
        lifespan=lifespan,
    )

    origins = [
        origin.strip()
        for origin in os.getenv(
            "CORS_ORIGINS",
            "http://localhost:4321,http://127.0.0.1:4321",
        ).split(",")
        if origin.strip()
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

    def get_session() -> Iterator[Session]:
        with session_factory() as session:
            yield session

    SessionDep = Annotated[Session, Depends(get_session)]

    @app.get("/api/v1/health", tags=["system"])
    def health(session: SessionDep) -> dict[str, str]:
        session.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}

    @app.get("/api/v1/projects", response_model=list[ProjectOut], tags=["portfolio"])
    def list_projects(session: SessionDep) -> list[Project]:
        return list(
            session.scalars(
                select(Project).where(Project.is_active.is_(True)).order_by(Project.id)
            ).all()
        )

    @app.get("/api/v1/skills", response_model=list[SkillOut], tags=["portfolio"])
    def list_skills(session: SessionDep) -> list[Skill]:
        return list(session.scalars(select(Skill).order_by(Skill.category, Skill.name)).all())

    @app.post(
        "/api/v1/contact",
        response_model=ContactCreated,
        status_code=status.HTTP_201_CREATED,
        tags=["contact"],
    )
    def create_contact(payload: ContactCreate, session: SessionDep) -> ContactCreated:
        submission = ContactSubmission(
            name=payload.name.strip(),
            email=str(payload.email).strip().lower(),
            message=payload.message.strip(),
        )
        session.add(submission)
        session.commit()
        session.refresh(submission)
        return ContactCreated(
            id=submission.id,
            name=submission.name,
            email=submission.email,
            created_at=submission.created_at,
        )

    @app.get("/api/v1/likes", response_model=LikeOut, tags=["likes"])
    def get_likes(session: SessionDep) -> LikeOut:
        counter = session.scalar(select(LikeCounter).order_by(LikeCounter.id).limit(1))
        if counter is None:
            raise HTTPException(status_code=404, detail="Like counter not initialized")
        return LikeOut(count=counter.count)

    @app.post("/api/v1/likes", response_model=LikeOut, tags=["likes"])
    def increment_likes(session: SessionDep) -> LikeOut:
        counter = session.scalar(select(LikeCounter).order_by(LikeCounter.id).limit(1))
        if counter is None:
            counter = LikeCounter(count=0)
            session.add(counter)
            session.flush()
        counter.count += 1
        session.commit()
        session.refresh(counter)
        return LikeOut(count=counter.count)

    return app


app = create_app()
