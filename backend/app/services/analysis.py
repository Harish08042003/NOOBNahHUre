import ipaddress
import socket
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from fastapi import HTTPException, UploadFile

from app.config import get_settings
from app.database import SessionLocal
from app.models import AnalysisJob, JobStatus


SUPPORTED_GAMES = {"BGMI", "PUBG Mobile", "PUBG: Battlegrounds"}
SUPPORTED_VIDEO_TYPES = {
    "video/mp4",
    "video/x-matroska",
    "video/webm",
    "video/quicktime",
}


def validate_source_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise HTTPException(status_code=400, detail="Only absolute HTTP(S) URLs are supported")
    if parsed.username or parsed.password:
        raise HTTPException(status_code=400, detail="URLs containing credentials are not allowed")
    try:
        addresses = socket.getaddrinfo(parsed.hostname, parsed.port or (443 if parsed.scheme == "https" else 80))
    except socket.gaierror as exc:
        raise HTTPException(status_code=400, detail="Source hostname could not be resolved") from exc
    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            raise HTTPException(status_code=400, detail="Local or non-public network URLs are not allowed")


async def save_upload(upload: UploadFile) -> tuple[Path, int]:
    settings = get_settings()
    if upload.content_type not in SUPPORTED_VIDEO_TYPES:
        raise HTTPException(status_code=415, detail="Unsupported video type")

    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    original_name = Path(upload.filename or "upload").name
    destination = upload_dir / f"{Path(original_name).stem}-{uuid4().hex}{Path(original_name).suffix}"

    size = 0
    with destination.open("xb") as output:
        while chunk := await upload.read(1024 * 1024):
            size += len(chunk)
            if size > settings.max_upload_bytes:
                destination.unlink(missing_ok=True)
                raise HTTPException(status_code=413, detail="Upload exceeds the configured size limit")
            output.write(chunk)
    return destination, size


def process_job(job_id: int) -> None:
    db = SessionLocal()
    try:
        job = db.get(AnalysisJob, job_id)
        if job is None or job.status == JobStatus.CANCELLED:
            return
        job.status = JobStatus.PROCESSING
        job.progress = 10
        job.message = "Validating media and evidence requirements"
        db.commit()

        job.progress = 100
        job.status = JobStatus.COMPLETED
        job.message = "Media accepted; verified event extraction is required"
        job.result = {
            "events_extracted": 0,
            "statistics_calculated": False,
            "notice": "No statistics were inferred. Add verified events to calculate evidence-backed metrics.",
        }
        db.commit()
    except Exception as exc:
        db.rollback()
        job = db.get(AnalysisJob, job_id)
        if job is not None:
            job.status = JobStatus.FAILED
            job.error = str(exc)
            db.commit()
        raise
    finally:
        db.close()
