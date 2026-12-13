import asyncio
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_database_session, SessionLocal
from app.browser.research import collect_sources_sync
from app.models import ResearchJob
from app.schemas import ResearchJobResponse, ResearchRequest

router = APIRouter(prefix="/research", tags=["research"])


async def run_browser_research(job_id: UUID, question: str) -> None:
    async with SessionLocal() as session:
        job = await session.get(ResearchJob, job_id)
        if job is None:
            return

        job.status = "running"
        await session.commit()

        try:
            job.sources = await asyncio.to_thread(collect_sources_sync, question)
            job.status = "completed"
        except Exception as exc:
            job.status = "failed"
            job.error = f"{type(exc).__name__}: {exc}"

        await session.commit()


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
    background_tasks: BackgroundTasks,
) -> ResearchJob:
    job = ResearchJob(question=request.question, status="pending")
    session.add(job)
    await session.commit()
    await session.refresh(job)
    background_tasks.add_task(run_browser_research, job.id, request.question)
    return job


@router.get("/{job_id}", response_model=ResearchJobResponse)
async def get_research_job(
    job_id: UUID,
    session: Annotated[AsyncSession, Depends(get_database_session)],
) -> ResearchJob:
    job = await session.get(ResearchJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Research job not found")
    return job
