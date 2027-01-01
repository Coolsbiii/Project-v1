from __future__ import annotations

import itertools
import json
import os
import re
import zlib
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Collection, Iterable

from .errors import ASK_FORUM, SaveError

UNLOCK_KEY = "unlockedSurveillance"
RAW_DEFLATE = -zlib.MAX_WBITS
STAMP = "%Y%m%d-%H%M%S"
RESTORE_LABEL = "before-restore"
MANUAL_LABEL = "manual"
MAX_SAVE_SIZE = 16 * 1024 * 1024
TEMPLATE_VERSION = (0, 148, 1)

_BACKUP_TAIL = re.compile(r"\.(?P<stamp>\d{8}-\d{6})(?:-(?P<n>\d+))?(?:\.(?P<label>[a-z-]+))?\.bak")

_now = datetime.now


@dataclass(frozen=True)
class Backup:
    path: Path
    created: datetime
    label: str
    sequence: int = 1


def decode(blob: bytes) -> dict:
    data = json.loads(zlib.decompress(blob, RAW_DEFLATE).decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("the save's top level isn't a JSON object")
    return data


def encode(save: dict) -> bytes:
    packer = zlib.compressobj(9, zlib.DEFLATED, RAW_DEFLATE)
    text = json.dumps(save, separators=(",", ":"))
    return packer.compress(text.encode("utf-8")) + packer.flush()


def _read_small(path: Path) -> bytes:
    size = path.stat().st_size
    if size > MAX_SAVE_SIZE:
        raise SaveError(
            "That isn't a Pure Onyx save",
            f"{path.name} is {size / 2**20:.0f} MB. Pure Onyx saves are about 1 KB.",
            "Pick Persistent2.save in the game's Saves folder.",
        )
    return path.read_bytes()


def read_save(path: Path) -> dict:
    try:
        blob = _read_small(path)
    except FileNotFoundError:
        raise SaveError(
            "Save file not found",
            f"There's no save file at {path}.",
            "Pure Onyx writes its save after a few minutes of play. Play a bit, or let this tool "
            "create a fresh one.",
        ) from None
    except OSError as exc:
        raise SaveError(
            "Couldn't open the save",
            f"Windows refused to open {path} ({exc.strerror}).",
            "Close the game, then try again.",
        ) from exc
    try:
        return decode(blob)
    except (zlib.error, UnicodeDecodeError, ValueError) as exc:
        raise SaveError(
            "The save file couldn't be read",
            f"{path.name} isn't in the format Pure Onyx uses. It may be damaged, "
            "or a game update changed the format.",
            "Nothing was changed. Restore a backup, or post your log in the forum thread.",
        ) from exc


def _id_list(value) -> list[int] | None:
    if not isinstance(value, list) or not value:
        return None
    ids = []
    for entry in value:
        raw = entry.get("value") if isinstance(entry, dict) else None
        if isinstance(raw, bool) or not isinstance(raw, int):
            return None
        ids.append(raw)
    return ids


def gallery_key(save: dict, known_ids: Collection[int] | None = None) -> str:
    if isinstance(save.get(UNLOCK_KEY), list):
        return UNLOCK_KEY
    lists = {key: ids for key, value in save.items() if (ids := _id_list(value))}
    if known_ids:
        known = set(known_ids)
        shared = {key: len(known.intersection(ids)) for key, ids in lists.items()}
        best = max(shared, key=shared.get, default=None)
        if best is not None and shared[best] > 0:
            return best
    elif len(lists) == 1:
        return next(iter(lists))
    raise SaveError(
        "This save has no gallery list",
        f"The save opened fine but has no '{UNLOCK_KEY}' list, and no other list in it "
        "clearly holds disks. A game update may have renamed it.",
        ASK_FORUM,
    )


def unlocked_ids(save: dict, known_ids: Collection[int] | None = None) -> list[int]:
    entries = save[gallery_key(save, known_ids)]
    try:
        return [int(entry["value"]) for entry in entries]
    except (TypeError, KeyError, ValueError) as exc:
        raise SaveError(
            "The gallery list looks different",
            "Some entries in the save's gallery list aren't in the format this tool expects.",
            ASK_FORUM,
        ) from exc


def count_unlocked(path: Path) -> int | None:
    try:
        return len(unlocked_ids(read_save(path)))
    except SaveError:
        return None


def with_changes(save: dict, add: Iterable[int] = (), remove: Iterable[int] = (),
                 known_ids: Collection[int] | None = None) -> dict:
    key = gallery_key(save, known_ids)
    gone = set(remove)
    kept = [entry for entry, disk in zip(save[key], unlocked_ids(save, known_ids)) if disk not in gone]
    have = {int(entry["value"]) for entry in kept}
    extra = [{"value": i} for i in dict.fromkeys(add) if i not in have]
    if key != UNLOCK_KEY and not kept and not extra:
        raise SaveError(
            "Keep one disk unlocked",
            f"This version of the game calls the gallery list '{key}'. Locking every disk would leave "
            "it empty, and the tool couldn't find it again afterwards. Nothing was changed.",
            "Lock all disks but one, or restore an older backup.",
        )
    return {**save, key: [*kept, *extra]}


def fresh_save(version: tuple[int, int, int] | None) -> dict:
    major, minor, patch = version or TEMPLATE_VERSION
    return {UNLOCK_KEY: [], "tutorialsSeen": 0, "gameVersion": {"major": major, "minor": minor, "patch": patch}}


def create_save(path: Path, data: dict) -> None:
    if path.exists():
        raise _already_there(path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise SaveError(
            "Couldn't create the save",
            f"Windows refused to create the folder {path.parent} ({exc.strerror}).",
            "Start Pure Onyx and play a few minutes instead. The game then makes its own save.",
        ) from exc
    write_save(path, data, overwrite=False)


def _already_there(path: Path) -> SaveError:
    return SaveError(
        "There's already a save",
        f"{path.name} is already in {path.parent}, so nothing was created.",
        "Search again, and the tool uses that save.",
    )


def _replace_atomically(path: Path, blob: bytes, overwrite: bool = True) -> None:
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_bytes(blob)
        if tmp.read_bytes() != blob:
            raise SaveError(
                "The save didn't verify",
                "What landed on disk didn't match what was written.",
                ASK_FORUM,
            )
        (os.replace if overwrite else os.rename)(tmp, path)
    except FileExistsError:
        raise _already_there(path) from None
    except OSError as exc:
        raise SaveError(
            "Couldn't write the save",
            f"Windows refused to write {path} ({exc.strerror}).",
            "Close the game and anything else that might have the file open, then try again.",
        ) from exc
    finally:
        tmp.unlink(missing_ok=True)


def write_save(path: Path, save: dict, overwrite: bool = True) -> None:
    blob = encode(save)
    if decode(blob) != save:
        raise SaveError("The save didn't verify", "The new save didn't survive a test read.", ASK_FORUM)
    _replace_atomically(path, blob, overwrite)


def make_backup(save_path: Path, label: str = "") -> Path:
    stamp = _now().strftime(STAMP)
    suffix = f".{label}" if label else ""
    for n in itertools.count(1):
        tag = stamp if n == 1 else f"{stamp}-{n}"
        target = save_path.with_name(f"{save_path.name}.{tag}{suffix}.bak")
        if not target.exists():
            break
    try:
        target.write_bytes(save_path.read_bytes())
    except OSError as exc:
        raise SaveError(
            "Couldn't make a backup",
            f"Copying {save_path.name} failed ({exc.strerror}).",
            "Nothing was changed. Check that the save folder isn't read-only, then try again.",
        ) from exc
    return target


def list_backups(save_path: Path) -> list[Backup]:
    found = []
    for path in save_path.parent.glob(f"{save_path.name}.*bak"):
        tail = path.name[len(save_path.name):]
        match = _BACKUP_TAIL.fullmatch(tail)
        if match:
            created = datetime.strptime(match["stamp"], STAMP)
            found.append(Backup(path, created, match["label"] or "", int(match["n"] or 1)))
        elif tail == ".bak":
            found.append(Backup(path, datetime.fromtimestamp(path.stat().st_mtime), MANUAL_LABEL))
    return sorted(found, key=lambda b: (b.created, b.sequence, b.label), reverse=True)


def restore_backup(backup_path: Path, save_path: Path) -> Path | None:
    try:
        blob = _read_small(backup_path)
        decode(blob)
    except (OSError, zlib.error, UnicodeDecodeError, ValueError) as exc:
        raise SaveError(
            "That backup is damaged",
            f"{backup_path.name} can't be read, so it wasn't restored.",
            "Your current save was left alone. Pick a different backup.",
        ) from exc
    safety = make_backup(save_path, RESTORE_LABEL) if save_path.exists() else None
    _replace_atomically(save_path, blob)
    return safety
