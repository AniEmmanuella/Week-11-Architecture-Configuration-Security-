import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    database_path: str
    api_key: str
    environment: str

def load_settings() -> Settings:
    """Load configuration from environment; never commit real secrets."""
    return Settings(
        database_path=os.getenv("DATABASE_PATH", "data/tasks.db"),
        api_key=os.getenv("SERVICE_API_KEY", ""),
        environment=os.getenv("APP_ENV", "development"),
    )
