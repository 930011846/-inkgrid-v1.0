import os
from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "墨格 InkGrid API"
    debug: bool = False
    upload_dir: Path = Path(os.environ.get("UPLOAD_DIR", Path.cwd() / "uploads"))
    max_upload_size: int = 50 * 1024 * 1024
    redis_url: str = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    celery_broker_url: str = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    celery_result_backend: str = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    rules_dir: Path = Path(__file__).parent.parent.parent.parent / "engine" / "resources" / "rules"

    model_config = {"env_prefix": "INKGRID_"}


settings = Settings()
