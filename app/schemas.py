from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)


class GenerateResponse(BaseModel):
    response: str


class ResearchRequest(BaseModel):
    question: str = Field(min_length=5, max_length=4000)


class ResearchJobResponse(BaseModel):
    id: UUID
    question: str
    status: str
    report: str | None = None
    error: str | None = None
    created_at: datetime
    updated_at: datetime
