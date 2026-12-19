from pydantic import BaseModel, Field
from typing import Optional


class ProjectCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None
    source_language: Optional[str] = None
    target_language: Optional[str] = None


class ProjectOut(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    source_language: Optional[str] = None
    target_language: Optional[str] = None
    status: str
