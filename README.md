# NOOBNahHUre

**Turn Gameplay into Intelligence.**

NOOBNahHUre is an evidence-first esports analytics starter that exposes a responsive Next.js interface and a FastAPI service for BGMI, PUBG Mobile, and PUBG: Battlegrounds analysis.

## What works in this release

- Upload validation for MP4, Matroska, WebM, and QuickTime media.
- Public HTTP(S) source validation with SSRF protections.
- Persistent video, match, player, team, event, and job records.
- Verified event ingestion with evidence level, confidence, extraction method, and timestamp.
- Deterministic K/D, KDA, kills-per-match, damage, and headshot calculations.
- Explicit `partial` versus `complete` coverage.
- Background job lifecycle with cancellation and transparent failure handling.
- Responsive pages for analysis, players, teams, comparison, leaderboards, chat, coach, history, profile, admin, and legal content.
- Docker Compose, Render, Vercel, GitHub Actions, and setup assets.

## Important boundaries

This release deliberately does not fabricate game events, player statistics, AI coaching, OCR, computer vision, or tournament rankings. A video can be accepted and queued, but statistics are calculated only from manually or programmatically supplied verified events. Production-grade extraction requires trained game-specific models and authorized media processing; those components are not represented as complete.

The local source URL check rejects private and non-public addresses. Downloading third-party media remains subject to the source platform's terms and DRM restrictions.

## Quick start

Prerequisites: Node.js 22+, Python 3.13+, and optionally Docker.

```powershell
.\setup.ps1
docker compose up --build
```

- Web: http://localhost:3000
- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

For development without Docker:

```powershell
cd backend
..\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --reload

cd ..\frontend
npm.cmd run dev
```

Copy `.env.example` to `.env` and replace secrets before deployment.

## API workflow

1. `POST /api/videos` with `source_url` or a supported `file`.
2. `POST /api/videos/{video_id}/jobs` to queue processing.
3. `GET /api/jobs/{job_id}` to read progress.
4. `POST /api/events` to add verified evidence-backed events.
5. `GET /api/players/{player_id}/stats` to calculate metrics.

## Testing

```powershell
cd backend
python -m pytest -q

cd ..\frontend
npm.cmd run lint
npm.cmd test
npm.cmd run build
```

## Production

- Use managed PostgreSQL and set `DATABASE_URL`.
- Set a strong `SECRET_KEY` and an exact production `CORS_ORIGINS` JSON array.
- Put uploads on durable object storage and process jobs with a durable worker queue.
- Add authentication, authorization, quotas, and audit logging before accepting real users.
- Validate legal terms, privacy, retention, and consent for the target jurisdiction.
- Deploy the API through `render.yaml`; deploy `frontend/` through Vercel.

## Security

The API rejects credentials in source URLs, local-network destinations, unsupported file types, oversized uploads, and unsafe filenames. Treat all media, OCR output, commentary, and external data as untrusted input.
