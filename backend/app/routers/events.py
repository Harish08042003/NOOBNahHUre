from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import GameEvent, Player, Team, Video
from app.schemas import EventCreate, EventOut

router = APIRouter(prefix="/api", tags=["events"])


@router.post("/events", response_model=EventOut, status_code=201)
def create_event(payload: EventCreate, db: Session = Depends(get_db)) -> GameEvent:
    if db.get(Video, payload.video_id) is None:
        raise HTTPException(status_code=404, detail="Video not found")

    player = None
    if payload.player_name:
        player = db.query(Player).filter(Player.display_name == payload.player_name).first()
        if player is None:
            player = Player(display_name=payload.player_name)
            db.add(player)
            db.flush()

    team = None
    if payload.team_name:
        team = db.query(Team).filter(Team.name == payload.team_name).first()
        if team is None:
            team = Team(name=payload.team_name)
            db.add(team)
            db.flush()

    event = GameEvent(
        video_id=payload.video_id,
        match_id=payload.match_id,
        player_id=player.id if player else None,
        team_id=team.id if team else None,
        external_event_id=payload.external_event_id,
        timestamp_seconds=payload.timestamp_seconds,
        event_type=payload.event_type,
        opponent_identifier=payload.opponent_identifier,
        evidence_reference=payload.evidence_reference,
        extraction_method=payload.extraction_method,
        confidence=payload.confidence,
        evidence_level=payload.evidence_level,
        verification_status=payload.verification_status,
        metadata_json=payload.metadata_json,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.get("/events", response_model=list[EventOut])
def list_events(
    video_id: int | None = Query(default=None),
    player_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[GameEvent]:
    query = db.query(GameEvent)
    if video_id is not None:
        query = query.filter(GameEvent.video_id == video_id)
    if player_id is not None:
        query = query.filter(GameEvent.player_id == player_id)
    return query.order_by(GameEvent.timestamp_seconds).all()
