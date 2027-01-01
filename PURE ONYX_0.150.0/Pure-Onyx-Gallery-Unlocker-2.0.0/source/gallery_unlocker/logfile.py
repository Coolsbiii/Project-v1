from __future__ import annotations

import logging
import os
import platform
import re
from datetime import datetime
from pathlib import Path

from . import __version__

KEEP = 10
_current: Path | None = None


def _profile_patterns() -> list[re.Pattern]:
    profile = os.environ.get("USERPROFILE") or str(Path.home())
    variants = {profile, profile.replace("\\", "/")}
    return [re.compile(re.escape(v), re.IGNORECASE) for v in variants if len(v) > 3]


def redact(text: str) -> str:
    for pattern in _profile_patterns():
        text = pattern.sub(lambda _m: "%USERPROFILE%", text)
    return text


class _RedactingFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return redact(super().format(record))


def _prune(log_dir: Path) -> None:
    for old in sorted(log_dir.glob("unlocker-*.log"), reverse=True)[KEEP:]:
        try:
            old.unlink()
        except OSError:
            pass


def start_logging(log_dir: Path, stamp: str | None = None) -> Path | None:
    global _current
    stamp = stamp or datetime.now().strftime("%Y%m%d-%H%M%S")
    try:
        log_dir.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(log_dir / f"unlocker-{stamp}.log", encoding="utf-8")
    except OSError:
        return None
    handler.setFormatter(_RedactingFormatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s"))
    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.addHandler(handler)
    _current = Path(handler.baseFilename)
    _prune(log_dir)
    logging.getLogger(__name__).info(
        "Gallery Unlocker %s | Python %s | %s | compiled exe: %s",
        __version__, platform.python_version(), platform.platform(), "__compiled__" in globals(),
    )
    return _current


def current_log_text() -> str:
    if _current is None:
        return "No log file was created for this run."
    for handler in logging.getLogger().handlers:
        handler.flush()
    try:
        return _current.read_text("utf-8", "replace")
    except OSError as exc:
        return f"The log file couldn't be read ({exc.strerror})."


def stop_logging() -> None:
    global _current
    root = logging.getLogger()
    for handler in list(root.handlers):
        if isinstance(handler, logging.FileHandler) and _current and Path(handler.baseFilename) == _current:
            root.removeHandler(handler)
            handler.close()
    _current = None
