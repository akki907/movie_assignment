"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the Movie Explorer API."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str = "postgresql+asyncpg://movieuser:moviepass@db:5432/moviedb"
    SYNC_DATABASE_URL: str = "postgresql+psycopg2://movieuser:moviepass@db:5432/moviedb"


settings = Settings()
