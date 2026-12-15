from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class ProjectOut(BaseModel):
    id: int
    title: str
    description: str
    image: str
    repository_url: str | None
    preview_url: str | None
    status: str

    model_config = {"from_attributes": True}


class SkillOut(BaseModel):
    id: int
    category: str
    name: str

    model_config = {"from_attributes": True}


class ContactCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    message: str = Field(min_length=10, max_length=5000)


class ContactCreated(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime


class LikeOut(BaseModel):
    count: int
