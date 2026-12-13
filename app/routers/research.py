from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_database_session
from app.models import ResearchJob
from app.schemas import ResearchJobResponse, ResearchRequest

router = APIRouter(prefix="/research", tags=["research"])


@router.get("", response_model=list[ResearchJobResponse])
async def list_research_jobs(
    session: Annotated[AsyncSession, Depends(get_database_session)],
) -> list[ResearchJob]:
    result = await session.execute(
        select(ResearchJob).order_by(ResearchJob.created_at.desc()).limit(100)
    )
    return list(result.scalars().all())


@router.post("", response_model=ResearchJobResponse, status_code=201)
async def create_research_job(
    request: ResearchRequest,
    session: Annotated[AsyncSession, Depends(get_database_session)],
) -> ResearchJob:
    job = ResearchJob(question=request.question)
    session.add(job)
    await session.commit()
    await session.refresh(job)
    return job
