from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import GameEvent, Match, Player
from app.schemas import PlayerStatsOut
from app.statistics import calculate_player_metrics

router = APIRouter(prefix="/api/players", tags=["players"])


@router.get("/{player_id}/stats", response_model=PlayerStatsOut)
def player_stats(player_id: int, db: Session = Depends(get_db)) -> PlayerStatsOut:
    player = db.get(Player, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    events = db.query(GameEvent).filter(GameEvent.player_id == player_id).all()
    match_ids = {event.match_id for event in events if event.match_id is not None}
    matches_played = db.query(Match).filter(Match.id.in_(match_ids)).count() if match_ids else 0
    payload = [
        {
            "event_type": event.event_type,
            "match_id": event.match_id,
            "metadata_json": event.metadata_json,
        }
        for event in events
    ]
    metrics = calculate_player_metrics(payload, matches_played)
    return PlayerStatsOut(player_id=player.id, player_name=player.display_name, **metrics.__dict__)


@router.get("", response_model=list[dict[str, int | str]])
def search_players(query: str = Query(min_length=1), db: Session = Depends(get_db)):
    players = db.query(Player).filter(Player.display_name.ilike(f"%{query}%")).limit(25).all()
    return [{"id": player.id, "display_name": player.display_name} for player in players]
