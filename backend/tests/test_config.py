from app.config import Settings


def test_normalizes_render_postgresql_url():
    settings = Settings(database_url="postgresql://user:pass@host/db")
    assert settings.normalized_database_url == "postgresql+psycopg://user:pass@host/db"


def test_normalizes_legacy_postgres_url():
    settings = Settings(database_url="postgres://user:pass@host/db")
    assert settings.normalized_database_url == "postgresql+psycopg://user:pass@host/db"
