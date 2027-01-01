from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from . import save, winapi
from .errors import SaveError

COMPANY = "Eromancer"
PRODUCT = "pure-onyx"
BUNDLE_SUBDIR = Path("StreamingAssets") / "aa" / "StandaloneWindows64"
MAX_LEVELS_UP = 6
MAX_CHILDREN = 500
LOG_BYTES = 64 * 1024

_ABSOLUTE_PATH = re.compile(r"[A-Za-z]:[\\/][^'\"\r\n]+")


@dataclass(frozen=True)
class GameInstall:
    root: Path
    data_dir: Path
    company: str
    product: str

    @property
    def exe_name(self) -> str:
        return self.data_dir.name[: -len("_Data")] + ".exe"

    @property
    def bundle_dir(self) -> Path:
        return self.data_dir / BUNDLE_SUBDIR


@dataclass(frozen=True)
class Found:
    install: GameInstall
    source: str


def read_app_info(data_dir: Path) -> tuple[str, str] | None:
    try:
        lines = [l.strip() for l in (data_dir / "app.info").read_text("utf-8", "replace").splitlines()]
    except OSError:
        return None
    lines = [l for l in lines if l]
    return (lines[0], lines[1]) if len(lines) >= 2 else None


def inspect_install(folder: Path) -> GameInstall | None:
    try:
        data_dirs = [p for p in folder.glob("*_Data") if p.is_dir()]
    except OSError:
        return None
    for data_dir in data_dirs:
        ident = read_app_info(data_dir)
        if ident and (ident[0].casefold(), ident[1].casefold()) == (COMPANY.casefold(), PRODUCT.casefold()):
            return GameInstall(folder, data_dir, *ident)
    return None


def _version_key(install: GameInstall) -> tuple[int, ...]:
    return tuple(int(n) for n in re.findall(r"\d+", install.root.name))


def _child_dirs(folder: Path) -> list[Path]:
    try:
        entries = sorted(folder.iterdir())[:MAX_CHILDREN]
    except OSError:
        return []
    kids = []
    for entry in entries:
        try:
            if entry.is_dir():
                kids.append(entry)
        except OSError:
            continue
    return kids


def _search_children(folder: Path, depth: int = 2) -> GameInstall | None:
    kids = _child_dirs(folder)
    hits = [hit for hit in map(inspect_install, kids) if hit]
    if hits:
        return max(hits, key=_version_key)
    if depth > 1:
        for kid in kids:
            if "onyx" in kid.name.lower() and (hit := _search_children(kid, depth - 1)):
                return hit
    return None


def clean_user_path(text: str) -> Path | None:
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] == "'":
        text = text[1:-1]
    text = text.lstrip('"').split('"')[0].strip()
    text = os.path.expandvars(text).rstrip("\\/")
    if not text:
        return None
    if re.fullmatch(r"[A-Za-z]:", text):
        text += "\\"
    return Path(text).expanduser()


def resolve_install(path: Path) -> GameInstall | None:
    start = path if path.is_dir() else path.parent
    for folder in [start, *start.parents]:
        if hit := inspect_install(folder):
            return hit
    return _search_children(start)


def install_paths_from_logs(log_dir: Path) -> list[Path]:
    roots: list[Path] = []
    for name in ("Player.log", "Player-prev.log"):
        try:
            with open(log_dir / name, encoding="utf-8", errors="replace") as f:
                head = f.read(LOG_BYTES)
        except OSError:
            continue
        for token in _ABSOLUTE_PATH.findall(head):
            parts = re.split(r"[\\/]", token.strip())
            data_idx = [i for i, part in enumerate(parts) if part.endswith("_Data")]
            if data_idx:
                root = Path(parts[0] + "\\", *parts[1:data_idx[-1]])
                if root not in roots:
                    roots.append(root)
    return roots


def default_places() -> list[Path]:
    places = [winapi.known_folder(f) for f in (winapi.DOWNLOADS, winapi.DESKTOP, winapi.DOCUMENTS)]
    for drive in winapi.fixed_drives():
        places += [
            drive / "Games",
            drive / "SteamLibrary" / "steamapps" / "common",
            drive / "Program Files (x86)" / "Steam" / "steamapps" / "common",
            drive / "Program Files" / "Steam" / "steamapps" / "common",
            drive / "Program Files (x86)" / "GOG Galaxy" / "Games",
            drive,
        ]
    return [p for p in dict.fromkeys(places) if p is not None]


def find_game(app_dir: Path, saved: Path | None = None, log_dir: Path | None = None,
              places: list[Path] | None = None) -> Found | None:
    if saved and (hit := inspect_install(saved)):
        return Found(hit, "saved")
    for root in install_paths_from_logs(log_dir) if log_dir else []:
        if hit := inspect_install(root):
            return Found(hit, "player-log")
    for folder in [app_dir, *app_dir.parents][:MAX_LEVELS_UP]:
        if hit := inspect_install(folder) or _search_children(folder):
            return Found(hit, "near-app")
    for place in default_places() if places is None else places:
        if hit := _search_children(place):
            return Found(hit, "search")
    return None


def game_data_folder(company: str = COMPANY, product: str = PRODUCT) -> Path | None:
    low = winapi.known_folder(winapi.LOCAL_APPDATA_LOW)
    if low is None:
        profile = os.environ.get("USERPROFILE")
        if not profile:
            return None
        low = Path(profile) / "AppData" / "LocalLow"
    return low / company / product


def _save_number(path: Path) -> int:
    digits = re.findall(r"\d+", path.stem)
    return int(digits[-1]) if digits else 0


def find_save(game_data: Path) -> Path | None:
    candidates = sorted((game_data / "Saves").glob("Persistent*.save"), key=_save_number, reverse=True)
    for candidate in candidates:
        try:
            save.gallery_key(save.read_save(candidate))
            return candidate
        except SaveError:
            continue
    return candidates[0] if candidates else None
