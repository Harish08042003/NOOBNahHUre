from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

from app.models import EvidenceLevel, JobStatus


class VideoCreate(BaseModel):
    source_url: HttpUrl | None = None
    game: str | None = Field(default=None, max_length=64)


class VideoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    source_url: str | None
    filename: str | None
    game: str | None
    duration_seconds: float | None
    created_at: datetime


class JobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    video_id: int
    mode: str
    status: JobStatus
    progress: int
    message: str
    result: dict[str, Any] | None
    error: str | None
    created_at: datetime
    updated_at: datetime


class EventCreate(BaseModel):
    video_id: int
    match_id: int | None = None
    player_name: str | None = Field(default=None, max_length=128)
    team_name: str | None = Field(default=None, max_length=128)
    external_event_id: str = Field(max_length=128)
    timestamp_seconds: float = Field(ge=0)
    event_type: str = Field(max_length=64)
    opponent_identifier: str | None = Field(default=None, max_length=128)
    evidence_reference: str = Field(max_length=1024)
    extraction_method: str = Field(max_length=64)
    confidence: float = Field(ge=0, le=1)
    evidence_level: EvidenceLevel
    verification_status: str = Field(default="pending", pattern="^(pending|verified|rejected|corrected)$")
    metadata_json: dict[str, Any] = Field(default_factory=dict)


class EventOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    video_id: int
    match_id: int | None
    player_id: int | None
    team_id: int | None
    external_event_id: str
    timestamp_seconds: float
    event_type: str
    opponent_identifier: str | None
    evidence_reference: str
    extraction_method: str
    confidence: float
    evidence_level: EvidenceLevel
    verification_status: str
    metadata_json: dict[str, Any]


class PlayerStatsOut(BaseModel):
    player_id: int
    player_name: str
    matches_played: int
    kills: int
    deaths: int
    knocks: int
    assists: int
    damage: float
    revivals: int
    kd_ratio: float | None
    kda_ratio: float | None
    kills_per_match: float | None
    average_damage: float | None
    damage_per_kill: float | None
    headshot_percentage: float | None
    completeness: str
