"""
Application Configuration
Environment-based settings with Pydantic Settings (v1)
"""

from typing import List
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings"""

    # Project
    PROJECT_NAME: str = "Forest Ecosystem Monitoring Platform"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # API
    API_V1_PREFIX: str = "/api/v1"
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
    ]

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./forest_monitor.db"
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_CACHE_TTL: int = 3600  # 1 hour

    # JWT Authentication
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # MQTT
    MQTT_BROKER_URL: str = "mqtt://localhost:1883"
    MQTT_USERNAME: str = "mqtt_user"
    MQTT_PASSWORD: str = "mqtt_password"
    MQTT_TOPIC_PREFIX: str = "forest/sensors"

    # LLM / Chatbot - first configured provider wins
    # Priority: OpenAI -> xAI (Grok) -> Groq -> Gemini -> Ollama(local)
    LLM_PROVIDER: str = ""  # auto if empty
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    XAI_API_KEY: str = ""
    XAI_MODEL: str = "grok-beta"
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-1.5-flash"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.1"
    LLM_TEMPERATURE: float = 0.7

    # ML Models
    MODEL_PATH: str = "./models"
    MODEL_RETRAIN_INTERVAL_HOURS: int = 24
    PREDICTION_THRESHOLD: float = 0.7

    # Alert Thresholds
    TEMPERATURE_CRITICAL: float = 45.0  # Celsius
    HUMIDITY_CRITICAL_LOW: float = 10.0  # %
    HUMIDITY_CRITICAL_HIGH: float = 95.0  # %
    SMOKE_CRITICAL: float = 500  # PPM

    # Mapbox
    MAPBOX_TOKEN: str = ""

    # Pagination
    DEFAULT_PAGE_SIZE: int = 20
    MAX_PAGE_SIZE: int = 100

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )

    @model_validator(mode="after")
    def _check_production_secrets(self):
        """Refuse to start in production with default/insecure secrets"""
        if self.ENVIRONMENT == "production":
            if self.SECRET_KEY == "your-secret-key-change-in-production":
                raise ValueError(
                    "SECRET_KEY must be set to a strong random value in production"
                )
            if self.DEBUG:
                raise ValueError("DEBUG must be False in production")
        return self


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()


settings = get_settings()
