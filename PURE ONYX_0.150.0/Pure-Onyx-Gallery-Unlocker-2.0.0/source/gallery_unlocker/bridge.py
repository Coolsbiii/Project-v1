from __future__ import annotations

import contextlib
import functools
import logging
import os
import re
import threading
from dataclasses import replace
from pathlib import Path
from typing import Callable

from . import __version__, catalog, characters, logfile, paths, save, settings, winapi
from .errors import GameNotFound, GameRunning, SaveError, UnlockerError

log = logging.getLogger(__name__)

DEFAULT_EXE = "pure-onyx.exe"
SAVE_NAME = "Persistent2.save"
MAX_PATH_TEXT = 2000
MAX_CHANGE = 1000
MAX_ID_TEXT = 21
_DISK_ID = re.compile(r"-?[0-9]{1,20}")
NOT_UNDERSTOOD = (
    "That change wasn't understood",
    "The window asked for a change to disks this scan doesn't know.",
    "Nothing was changed. Scan again, then pick the disks again.",
)
UNEXPECTED = {
    "title": "Something unexpected went wrong",
    "message": "The tool ran into a problem it doesn't know how to handle.",
    "hint": 'Your save is backed up before every change. Click "Copy log" and post it in the forum thread.',
}


def endpoint(method):
    @functools.wraps(method)
    def call(self, *args):
        try:
            return {"ok": True, "data": method(self, *args)}
        except UnlockerError as exc:
            log.warning("%s: %s", method.__name__, exc)
            return {"ok": False, "error": exc.to_dict()}
        except Exception:
            log.exception("Unexpected error in %s", method.__name__)
            return {"ok": False, "error": dict(UNEXPECTED)}

    return call


def _text(value) -> str:
    return str(value if value is not None else "")[:MAX_PATH_TEXT]


def _disk_json(disk: catalog.Disk) -> dict:
    return {"id": str(disk.id), "name": disk.name}


def _ids_from_page(values, allowed: set[int]) -> list[int]:
    if not isinstance(values, (list, tuple)) or len(values) > MAX_CHANGE:
        raise UnlockerError(*NOT_UNDERSTOOD)
    ids = []
    for value in values:
        text = str(value) if isinstance(value, (str, int)) and not isinstance(value, bool) else ""
        if len(text) > MAX_ID_TEXT or not _DISK_ID.fullmatch(text) or int(text) not in allowed:
            raise UnlockerError(*NOT_UNDERSTOOD)
        ids.append(int(text))
    return list(dict.fromkeys(ids))


class Api:
    def __init__(self, *, app_dir: Path, data_dir: Path, game_data: Path | None = None,
                 places: list[Path] | None = None,
                 is_running: Callable[[str], bool] = winapi.is_running,
                 pick_folder: Callable[[], str | None] = lambda: None,
                 pick_file: Callable[[], str | None] = lambda: None,
                 open_path: Callable[[str], None] | None = getattr(os, "startfile", None),
                 close_window: Callable[[], None] = lambda: None,
                 remember_choices: bool = True):
        self._app_dir = app_dir
        self._data_dir = data_dir
        self._game_data = game_data if game_data is not None else paths.game_data_folder()
        self._places = places
        self._is_running = is_running
        self._pick_folder = pick_folder
        self._pick_file = pick_file
        self._open_path = open_path
        self._close_window = close_window
        self._remember_choices = remember_choices
        self._settings_file = data_dir / "settings.json"
        self._settings = settings.load(self._settings_file)
        self._install: paths.GameInstall | None = None
        self._source = ""
        self._save: Path | None = None
        self._detected = False
        self._catalog: catalog.Catalog | None = None
        self._progress = {"done": 0, "total": 0, "stage": ""}
        self._scan_lock = threading.Lock()
        self._write_lock = threading.Lock()


    def _detect(self, force: bool = False) -> None:
        if self._detected and not force:
            return
        self._detected = True
        saved = Path(self._settings.game_dir) if self._settings.game_dir else None
        found = paths.find_game(self._app_dir, saved=saved, log_dir=self._game_data, places=self._places)
        self._install, self._source = (found.install, found.source) if found else (None, "")
        self._save = self._detect_save()
        log.info("Game: %s (%s)", self._install.root if self._install else "not found", self._source or "-")
        log.info("Save: %s", self._save or "not found")

    def _detect_save(self) -> Path | None:
        if self._settings.save_file and Path(self._settings.save_file).is_file():
            return Path(self._settings.save_file)
        return paths.find_save(self._game_data) if self._game_data else None

    def _exe(self) -> str:
        return self._install.exe_name if self._install else DEFAULT_EXE

    def _known_ids(self) -> set[int] | None:
        if self._catalog is None:
            return None
        return {d.id for d in self._catalog.disks + self._catalog.skipped}

    def _owned_hint(self) -> list[int]:
        try:
            return save.unlocked_ids(save.read_save(self._save))
        except SaveError:
            return []

    def _new_save_path(self) -> Path | None:
        return self._game_data / "Saves" / SAVE_NAME if self._game_data else None

    def _save_status(self) -> dict:
        can_create = self._game_data is not None and (self._save is None or not self._save.exists())
        if self._save is None:
            where = self._game_data / "Saves" if self._game_data else "the usual place"
            problem = SaveError(
                "Save file not found",
                f"There's no Pure Onyx save in {where}. The game only writes one after a few minutes of play.",
                "The tool can create a fresh one with nothing unlocked, or you can pick the save file yourself.",
            )
            return {"path": None, "unlocked": None, "problem": problem.to_dict(), "canCreate": can_create}
        try:
            count = len(save.unlocked_ids(save.read_save(self._save), self._known_ids()))
        except SaveError as exc:
            return {"path": str(self._save), "unlocked": None, "problem": exc.to_dict(), "canCreate": can_create}
        return {"path": str(self._save), "unlocked": count, "problem": None, "canCreate": can_create}

    def _status(self) -> dict:
        game = None
        if self._install:
            game = {"path": str(self._install.root), "source": self._source, "exe": self._install.exe_name}
        return {
            "version": __version__,
            "game": game,
            "save": self._save_status(),
            "running": self._is_running(self._exe()),
        }

    def _remember(self, **changes) -> None:
        if not self._remember_choices:
            return
        self._settings = replace(self._settings, **changes)
        settings.store(self._settings_file, self._settings)

    @contextlib.contextmanager
    def _changing(self):
        if not self._write_lock.acquire(blocking=False):
            raise UnlockerError(
                "The save is being changed right now",
                "Another change to your save is still running.",
                "Wait a moment, then try again.",
            )
        try:
            yield
        finally:
            self._write_lock.release()

    def _refuse_if_running(self) -> None:
        if self._is_running(self._exe()):
            raise GameRunning(
                "Pure Onyx is still running",
                "The game rewrites its save when it closes, which would undo this.",
                "Close the game completely, then try again.",
            )


    @endpoint
    def get_status(self, refresh: bool = False):
        self._detect(force=bool(refresh))
        return self._status()

    def _use_game_path(self, text: str) -> dict:
        cleaned = paths.clean_user_path(_text(text))
        install = paths.resolve_install(cleaned) if cleaned else None
        if install is None:
            raise GameNotFound(
                "That isn't the Pure Onyx folder",
                f"No Pure Onyx install was found at {cleaned or 'that location'}.",
                "Pick the folder that has pure-onyx.exe in it.",
            )
        self._install, self._source, self._catalog = install, "picked", None
        self._remember(game_dir=str(install.root))
        log.info("Game picked: %s", install.root)
        return self._status()

    def _use_save_path(self, text: str) -> dict:
        cleaned = paths.clean_user_path(_text(text))
        if cleaned and cleaned.is_dir():
            cleaned = paths.find_save(cleaned) or paths.find_save(cleaned.parent) or cleaned / "Persistent2.save"
        if cleaned is None:
            raise SaveError("Save file not found", "Nothing usable was picked.",
                            "Pick Persistent2.save in the game's Saves folder.")
        save.unlocked_ids(save.read_save(cleaned))
        self._save, self._catalog = cleaned, None
        self._remember(save_file=str(cleaned))
        log.info("Save picked: %s", cleaned)
        return self._status()

    @endpoint
    def set_game_path(self, text):
        self._detect()
        with self._changing():
            return self._use_game_path(text)

    @endpoint
    def choose_game_folder(self):
        self._detect()
        picked = self._pick_folder()
        if not picked:
            return self._status()
        with self._changing():
            return self._use_game_path(picked)

    @endpoint
    def set_save_path(self, text):
        self._detect()
        with self._changing():
            return self._use_save_path(text)

    @endpoint
    def choose_save_file(self):
        self._detect()
        picked = self._pick_file()
        if not picked:
            return self._status()
        with self._changing():
            return self._use_save_path(picked)

    @endpoint
    def create_save(self):
        self._detect()
        with self._changing():
            self._refuse_if_running()
            target = self._new_save_path()
            if target is None:
                raise SaveError(
                    "The save folder wasn't found",
                    "Windows didn't say where the game keeps its saves.",
                    "Start Pure Onyx and play a few minutes. The game then makes its own save.",
                )
            existing = paths.find_save(self._game_data)
            if existing is not None:
                self._save = existing
                log.info("Save appeared on its own: %s", existing)
                return self._status()
            version = catalog.game_version(self._install) if self._install else None
            if version is None:
                log.warning("The game's version couldn't be read. The new save says %s, like the template.",
                            ".".join(map(str, save.TEMPLATE_VERSION)))
            try:
                save.create_save(target, save.fresh_save(version))
            except SaveError:
                existing = paths.find_save(self._game_data)
                if existing is None:
                    raise
                self._save = existing
                log.info("The game wrote its own save while this one was being created: %s", existing)
                return self._status()
            self._save = target
            log.info("Created a fresh save %s for game version %s", target,
                     ".".join(map(str, version or save.TEMPLATE_VERSION)))
            return self._status()


    def _set_progress(self, done: int, total: int, stage: str) -> None:
        self._progress = {"done": done, "total": total, "stage": stage}

    @endpoint
    def scan_progress(self):
        return dict(self._progress)

    @endpoint
    def scan(self):
        self._detect()
        if self._install is None:
            raise GameNotFound(
                "Pick the game folder first",
                "The tool doesn't know where Pure Onyx is installed yet.",
                'Click "Change" next to the game folder and pick the folder that has pure-onyx.exe in it.',
            )
        if self._save is None:
            raise SaveError("Pick the save file first", "The tool doesn't know where your save is yet.",
                            'Click "Change" next to the save file.')
        if not self._scan_lock.acquire(blocking=False):
            raise UnlockerError("Already scanning", "A scan is still running.", "Wait for it to finish.")
        try:
            self._set_progress(0, 0, "Starting")
            self._catalog = catalog.build_catalog(
                self._install, self._data_dir / "disk-cache.json", self._set_progress, self._owned_hint())
        finally:
            self._scan_lock.release()
        return self._diff(self._save, self._catalog)

    def _diff(self, target: Path, found: catalog.Catalog) -> dict:
        known = {d.id for d in found.disks + found.skipped}
        owned = set(save.unlocked_ids(save.read_save(target), known))
        return {
            "total": len(found.disks),
            "owned": sum(d.id in owned for d in found.disks),
            "characters": [
                {"name": name, "disks": [
                    {"id": str(d.id), "name": d.name, "short": characters.short_name(d, name), "owned": d.id in owned}
                    for d in disks
                ]}
                for name, disks in characters.group(found.disks)
            ],
            "skipped": [_disk_json(d) for d in found.skipped],
            "unknownInSave": len(owned - known),
            "fromCache": found.from_cache,
            "unityVersion": found.unity_version,
            "unreadableBundles": len(found.unreadable),
        }

    @staticmethod
    def _require_scan(target: Path | None, found: catalog.Catalog | None) -> None:
        if found is None or target is None:
            raise UnlockerError("Scan first", "The tool hasn't compared the game with your save yet.",
                                'Click "Scan" first.')

    @endpoint
    def apply(self):
        with self._changing():
            target, found = self._save, self._catalog
            self._require_scan(target, found)
            return self._change(target, found, [d.id for d in found.disks], [])

    @endpoint
    def change(self, unlock_ids=(), lock_ids=()):
        with self._changing():
            target, found = self._save, self._catalog
            self._require_scan(target, found)
            unlock = _ids_from_page(unlock_ids, {d.id for d in found.disks})
            lock = _ids_from_page(lock_ids, {d.id for d in found.disks + found.skipped})
            return self._change(target, found, unlock, lock)

    def _change(self, target: Path, found: catalog.Catalog, unlock: list[int], lock: list[int]) -> dict:
        self._refuse_if_running()
        current = save.read_save(target)
        known = {d.id for d in found.disks + found.skipped}
        owned = set(save.unlocked_ids(current, known))
        add = [i for i in unlock if i not in owned]
        remove = [i for i in lock if i in owned]
        backup = None
        if add or remove:
            key = save.gallery_key(current, known)
            updated = save.with_changes(current, add, remove, known)
            backup = save.make_backup(target)
            save.write_save(target, updated)
            current = updated
            log.info("Added %d and removed %d disks in '%s', backup %s", len(add), len(remove), key, backup.name)
        return {"added": len(add), "removed": len(remove), "unlocked": len(save.unlocked_ids(current, known)),
                "backup": backup.name if backup else None, "scan": self._diff(target, found)}


    @endpoint
    def list_backups(self):
        self._detect()
        if self._save is None:
            return []
        return [
            {"file": b.path.name, "created": b.created.isoformat(timespec="seconds"),
             "label": b.label, "disks": save.count_unlocked(b.path)}
            for b in save.list_backups(self._save)
        ]

    @endpoint
    def restore(self, file_name):
        self._detect()
        with self._changing():
            return self._restore(self._save, _text(file_name))

    def _restore(self, target: Path | None, name: str) -> dict:
        self._refuse_if_running()
        backups = save.list_backups(target) if target else []
        match = next((b for b in backups if b.path.name == name), None)
        if match is None:
            raise SaveError("That backup doesn't exist", f"No backup called {name} was found next to the save.",
                            "Refresh the list and pick again.")
        safety = save.restore_backup(match.path, target)
        log.info("Restored %s (safety backup %s)", match.path.name, safety.name if safety else "-")
        return {"restored": match.path.name, "safetyBackup": safety.name if safety else None,
                "unlocked": save.count_unlocked(target)}


    @endpoint
    def get_log(self):
        return logfile.current_log_text()

    @endpoint
    def open_folder(self, which):
        targets = {
            "logs": self._data_dir / "logs",
            "saves": self._save.parent if self._save else None,
            "game": self._install.root if self._install else None,
        }
        target = targets.get(_text(which))
        if target is None or not target.exists() or self._open_path is None:
            raise UnlockerError("That folder isn't available", "There's nothing to open there yet.", "")
        self._open_path(str(target))
        return True

    @endpoint
    def quit(self):
        log.info("Closed from the menu")
        self._close_window()
        return True
