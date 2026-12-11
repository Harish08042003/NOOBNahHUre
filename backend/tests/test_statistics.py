from app.statistics import calculate_player_metrics, safe_ratio


def test_safe_ratio_handles_zero_denominator():
    assert safe_ratio(10, 0) is None


def test_metrics_distinguish_kd_and_kills_per_match():
    events = [
        {"event_type": "kill", "match_id": 1, "metadata_json": {"damage": 250, "headshot": True}},
        {"event_type": "kill", "match_id": 1, "metadata_json": {"damage": 300}},
        {"event_type": "death", "match_id": 1, "metadata_json": {}},
        {"event_type": "assist", "match_id": 1, "metadata_json": {}},
    ]
    metrics = calculate_player_metrics(events, matches_played=2)
    assert metrics.kd_ratio == 2
    assert metrics.kills_per_match == 1
    assert metrics.kda_ratio == 3
    assert metrics.headshot_percentage == 50
    assert metrics.completeness == "partial"


def test_missing_observations_are_not_zero():
    metrics = calculate_player_metrics([], matches_played=0)
    assert metrics.kills == 0
    assert metrics.kd_ratio is None
    assert metrics.kills_per_match is None
