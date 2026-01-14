from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/deribit"
    CELERY_BROKER_URL: str = "redis://redis:6379/0"
    DERIBIT_BASE_URL: str = "https://test.deribit.com"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()
