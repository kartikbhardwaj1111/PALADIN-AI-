
import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

def _ensure_dir(path: Path, data_dir: str) -> Path:
    """Create a storage folder, failing with an actionable message if DATA_DIR is unusable."""
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise RuntimeError(
            f"Cannot create storage folder under DATA_DIR='{data_dir}' ({e}). "
            "DATA_DIR=/data is only for Docker/Render. For local development set "
            "DATA_DIR=../data in backend/.env and restart the server."
        ) from e
    return path

class Settings(BaseSettings):
    LLM_PROVIDER: str = "groq"  # "gemini", "openai", or "groq"
    # Optional model override. Providers retire models regularly; set this env var to
    # switch models without a code change. Empty = use the provider default in core/sql.py.
    LLM_MODEL: Optional[str] = None
    EMBEDDING_PROVIDER: str = "cohere"  # "gemini", "openai", "huggingface", or "cohere"
    GOOGLE_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    COHERE_API_KEY: Optional[str] = None
    GROQ_API_KEY: Optional[str] = None
    HF_API_KEY: Optional[str] = None

    # Storage paths
    DATA_DIR: str = "../data"

    # Server configurations
    ENV: str = "development"
    PORT: int = 8000
    HOST: str = "0.0.0.0"

    # Automatically load from a .env file if it exists
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def data_path(self) -> Path:
        return Path(self.DATA_DIR).resolve()

    @property
    def documents_dir(self) -> Path:
        return _ensure_dir(self.data_path / "documents", self.DATA_DIR)

    @property
    def sqlite_dir(self) -> Path:
        return _ensure_dir(self.data_path / "sqlite", self.DATA_DIR)

    @property
    def chroma_dir(self) -> Path:
        return _ensure_dir(self.data_path / "chroma", self.DATA_DIR)

    @property
    def logs_dir(self) -> Path:
        return _ensure_dir(self.data_path / "logs", self.DATA_DIR)

    @property
    def sqlite_db_path(self) -> str:
        return str(self.sqlite_dir / "analyst.db")

settings = Settings()
