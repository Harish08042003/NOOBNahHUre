from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NOOBNahHUre"
    environment: str = "development"
    database_url: str = "sqlite:///./noobnahure.db"
    cors_origins: list[str] = ["http://localhost:3000"]
    upload_dir: str = "./uploads"
    max_upload_bytes: int = 2 * 1024 * 1024 * 1024
    secret_key: str = "change-me-in-production"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
