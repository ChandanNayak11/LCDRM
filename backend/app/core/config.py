"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed environment settings for LCDRM backend."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # Application
    APP_NAME: str = "LCDRM API"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: list[str] = ["http://localhost:5173"]

    # Database (PostgreSQL 16)
    DATABASE_URL: str = "postgresql+psycopg://postgres:postgres@localhost:5432/lcdrm_db"
    TEST_DATABASE_URL: str = "postgresql+psycopg://postgres:test@localhost:5432/lcdrm_test"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # JWT & Security
    JWT_ALGORITHM: str = "HS256"
    JWT_SECRET_KEY: str = "change-me-in-env"
    JWT_PRIVATE_KEY_PATH: str = ""
    JWT_PUBLIC_KEY_PATH: str = ""
    JWT_ISSUER: str = "lcdrm-api"
    JWT_AUDIENCE: str = "lcdrm-web"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Refresh Cookie
    REFRESH_COOKIE_NAME: str = "refresh_token"
    COOKIE_SECURE: bool = False
    COOKIE_SAMESITE: str = "strict"

    # Firebase
    FIREBASE_CREDENTIALS_PATH: str = "./firebase-service-account.json"
    FIREBASE_STORAGE_BUCKET: str = ""
    FIREBASE_SIGNED_URL_EXPIRE_MINUTES: int = 5

    # Uploads
    MAX_UPLOAD_SIZE_MB: int = 10


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()


settings = get_settings()
