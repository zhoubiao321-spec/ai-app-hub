from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = ""
    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"
    crawler_interval_hours: int = 24

    class Config:
        env_file = ".env"


settings = Settings()

if not settings.database_url:
    db_dir = Path(__file__).resolve().parent.parent.parent / "data"
    db_dir.mkdir(parents=True, exist_ok=True)
    settings.database_url = f"sqlite+aiosqlite:///{db_dir / 'ai_apps.db'}"
