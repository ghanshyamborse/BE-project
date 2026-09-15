"""
Smart Traffic and Public Space Management Platform
===================================================
Application configuration using pydantic-settings.
Loads values from environment variables or .env file.
"""

from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parent.parent.parent / "config" / ".env.example"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Database ---
    database_url: str = "postgresql://postgres:postgres@localhost:5432/smart_traffic_db"
    database_echo: bool = False

    # --- JWT Authentication ---
    jwt_secret_key: str = "your-secret-key-change-this-in-production"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60

    # --- Application ---
    app_name: str = "Smart Traffic and Public Space Management Platform"
    app_version: str = "1.0.0"
    app_debug: bool = True
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    # --- CORS ---
    cors_origins: str = "http://localhost:5173,http://localhost:3000"

    # --- Weather API ---
    weather_api_base_url: str = "https://api.open-meteo.com/v1"

    # --- Nashik City Coordinates ---
    nashik_latitude: float = 20.0063
    nashik_longitude: float = 73.7910

    # --- AI Engine ---
    yolo_model_path: str = "yolo11n.pt"
    yolo_confidence_threshold: float = 0.5
    bytetrack_config_path: str = "ai_engine/config/bytetrack_config.yaml"
    video_frame_rate: int = 5

    # --- ML Models ---
    traffic_model_path: str = "ml/models/traffic_model.joblib"
    crowd_model_path: str = "ml/models/crowd_model.joblib"

    # --- File Storage ---
    upload_dir: str = "data/uploads"
    max_video_size_mb: int = 500

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse CORS origins from comma-separated string."""
        return [origin.strip() for origin in self.cors_origins.split(",")]


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance — loaded once per application lifetime."""
    return Settings()
