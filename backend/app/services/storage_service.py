from pathlib import Path

from app.core.config import settings


class StorageService:
    def __init__(self) -> None:
        self.base_dir = Path(settings.STORAGE_DIR)
        self.base_dir.mkdir(parents=True, exist_ok=True)
