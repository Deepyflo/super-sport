from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration centralisée de l'application."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="SUPERSPORT_", extra="ignore")

    app_name: str = "Super SPORT API"
    api_prefix: str = "/api"
    environment: str = "development"
    debug: bool = True

    database_url: str = "postgresql+psycopg://supersport:supersport@localhost:5432/supersport"
    cors_origins: list[str] = ["http://localhost:4200", "http://localhost:8080"]

    jwt_secret: str = "super-sport-dev-secret-change-me"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    seed_demo_data: bool = True


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
