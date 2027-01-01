from __future__ import annotations

import json
import logging
import os
from dataclasses import asdict, dataclass
from pathlib import Path

log = logging.getLogger(__name__)

APP_FOLDER = "PureOnyxGalleryUnlocker"


@dataclass(frozen=True)
class Settings:
    game_dir: str | None = None
    save_file: str | None = None


def app_data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(base) / APP_FOLDER


def load(path: Path) -> Settings:
    try:
        data = json.loads(path.read_text("utf-8"))
        return Settings(
            game_dir=data.get("game_dir") if isinstance(data.get("game_dir"), str) else None,
            save_file=data.get("save_file") if isinstance(data.get("save_file"), str) else None,
        )
    except (OSError, ValueError, AttributeError):
        return Settings()


def store(path: Path, settings: Settings) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(asdict(settings), indent=2), "utf-8")
        os.replace(tmp, path)
    except OSError as exc:
        log.warning("Couldn't save settings to %s: %s", path, exc)
