from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "RAG Observatory"
    APP_VERSION: str = "0.1.0"
    API_V1_PREFIX: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./rag_observatory.db"
    CELERY_BROKER_URL: str = "redis://redis:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/1"
    STORAGE_DIR: str = "storage/uploads"
    GROQ_API_KEY: str = ""

    model_config = SettingsConfigDict(env_file='.env', case_sensitive=True)


settings = Settings()
