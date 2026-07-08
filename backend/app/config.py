"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central settings object for the backend."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_temperature: float = 0.2

    # MongoDB Atlas (set MONGO_URI in .env)
    mongo_uri: str = ""
    mongo_db_name: str = "cv_qa_assistant"

    # Vector store
    vector_db_type: str = "faiss"  # "faiss" (chromadb optional, not in requirements)

    # CORS
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    # Uploads
    max_upload_size_mb: int = 5

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()


settings = get_settings()
