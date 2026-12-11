from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any


def safe_ratio(numerator: float, denominator: float) -> float | None:
    if denominator <= 0:
        return None
    return round(numerator / denominator, 3)


@dataclass(frozen=True)
class PlayerMetrics:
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


def calculate_player_metrics(events: Iterable[dict[str, Any]], matches_played: int) -> PlayerMetrics:
    event_list = list(events)
    counts = Counter(event["event_type"] for event in event_list)
    damage = sum(float(event.get("metadata_json", {}).get("damage", 0)) for event in event_list)
    headshots = sum(
        1
        for event in event_list
        if event["event_type"] == "kill"
        and event.get("metadata_json", {}).get("headshot") is True
    )
    kills = counts["kill"]
    deaths = counts["death"]
    knocks = counts["knock"]
    assists = counts["assist"]
    revivals = counts["revival"]
    observed_match_ids = {
        event["match_id"] for event in event_list if event.get("match_id") is not None
    }
    observed_matches = max(matches_played, len(observed_match_ids))
    completeness = (
        "complete"
        if matches_played > 0 and len(observed_match_ids) >= matches_played
        else "partial"
    )

    return PlayerMetrics(
        matches_played=observed_matches,
        kills=kills,
        deaths=deaths,
        knocks=knocks,
        assists=assists,
        damage=round(damage, 2),
        revivals=revivals,
        kd_ratio=safe_ratio(kills, deaths),
        kda_ratio=safe_ratio(kills + assists, deaths),
        kills_per_match=safe_ratio(kills, observed_matches),
        average_damage=safe_ratio(damage, observed_matches),
        damage_per_kill=safe_ratio(damage, kills),
        headshot_percentage=safe_ratio(headshots * 100, kills),
        completeness=completeness,
    )
