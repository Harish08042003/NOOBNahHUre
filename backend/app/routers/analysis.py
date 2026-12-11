from fastapi import APIRouter, BackgroundTasks, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AnalysisJob, JobStatus, Video
from app.schemas import JobOut, VideoOut
from app.services.analysis import process_job, save_upload, validate_source_url

router = APIRouter(prefix="/api", tags=["analysis"])


@router.post("/videos", response_model=VideoOut, status_code=201)
async def create_video(
    source_url: str | None = Form(default=None),
    game: str | None = Form(default=None),
    file: UploadFile | None = File(default=None),
    db: Session = Depends(get_db),
) -> Video:
    if source_url and file:
        raise HTTPException(status_code=400, detail="Provide either a source URL or a file")
    if not source_url and not file:
        raise HTTPException(status_code=400, detail="A source URL or file is required")
    if source_url:
        validate_source_url(source_url)

    storage_path = None
    filename = None
    if file:
        path, _ = await save_upload(file)
        storage_path = str(path)
        filename = file.filename

    video = Video(source_url=source_url, filename=filename, storage_path=storage_path, game=game)
    db.add(video)
    db.commit()
    db.refresh(video)
    return video


@router.post("/videos/{video_id}/jobs", response_model=JobOut, status_code=201)
def create_analysis_job(
    video_id: int,
    background_tasks: BackgroundTasks,
    mode: str = "quick",
    db: Session = Depends(get_db),
) -> AnalysisJob:
    if mode not in {"quick", "detailed", "tournament"}:
        raise HTTPException(status_code=400, detail="Unsupported analysis mode")
    video = db.get(Video, video_id)
    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")
    job = AnalysisJob(video_id=video.id, mode=mode, status=JobStatus.QUEUED)
    db.add(job)
    db.commit()
    db.refresh(job)
    background_tasks.add_task(process_job, job.id)
    return job


@router.get("/jobs/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: Session = Depends(get_db)) -> AnalysisJob:
    job = db.get(AnalysisJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.post("/jobs/{job_id}/cancel", response_model=JobOut)
def cancel_job(job_id: int, db: Session = Depends(get_db)) -> AnalysisJob:
    job = db.get(AnalysisJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    if job.status in {JobStatus.COMPLETED, JobStatus.FAILED}:
        raise HTTPException(status_code=409, detail="Finished jobs cannot be cancelled")
    job.status = JobStatus.CANCELLED
    job.message = "Cancelled by user"
    db.commit()
    db.refresh(job)
    return job
