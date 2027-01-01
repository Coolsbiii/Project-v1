from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import struct
import time
from collections import Counter
from dataclasses import astuple, dataclass
from pathlib import Path
from typing import Callable, Collection, Iterable

from . import unityfs
from .errors import ASK_FORUM, CatalogError
from .paths import GameInstall

log = logging.getLogger(__name__)

DISK_CLASS = "DBSurveillanceDisk"
CACHE_VERSION = 1
CLASS_NEEDLE = struct.pack("<i", len(DISK_CLASS)) + DISK_CLASS.encode()
DEFAULT_ID_PATH = ("id", "value")
ID_SAMPLE = 8
MAX_SCRIPT_TRIES = 3
INT64 = range(-(2**63), 2**63)
NOT_FOUND = (
    "The disk list wasn't found",
    "None of the game's bundles define Surveillance Disks. "
    "A game update may have changed how they're stored.",
)

Progress = Callable[[int, int, str], None]


@dataclass(frozen=True)
class Disk:
    id: int
    name: str
    internal_name: str
    scenes: int | None


@dataclass(frozen=True)
class Catalog:
    disks: tuple[Disk, ...]
    skipped: tuple[Disk, ...]
    unity_version: str
    from_cache: bool = False
    unreadable: tuple[str, ...] = ()


def _no_progress(*_args) -> None:
    pass


def list_bundles(install: GameInstall) -> list[Path]:
    folder = install.bundle_dir
    bundles = list(folder.glob("*.bundle")) if folder.is_dir() else []
    if not bundles:
        raise CatalogError(
            "The game files look incomplete",
            f"There are no asset bundles in {folder}.",
            "Nothing was changed. Re-extract or reinstall the game, then try again.",
        )
    return sorted(bundles, key=lambda p: (p.stat().st_size, p.name))


def fingerprint(bundles: list[Path]) -> str:
    digest = hashlib.sha256(f"cache v{CACHE_VERSION}".encode())
    for bundle in sorted(bundles):
        info = bundle.stat()
        digest.update(f"{bundle.name}|{info.st_size}|{info.st_mtime_ns}\n".encode())
    return digest.hexdigest()


def script_path_id(bundle: Path) -> int | None:
    import UnityPy

    for obj in UnityPy.load(str(bundle)).objects:
        if obj.type.name != "MonoScript":
            continue
        try:
            if obj.read().m_ClassName == DISK_CLASS:
                return obj.path_id
        except Exception as exc:
            log.debug("MonoScript %s in %s unreadable: %s", obj.path_id, bundle.name, exc)
    return None


def find_script_bundle(bundles: list[Path], progress: Progress = _no_progress):
    unreadable: list[Path] = []
    for done, bundle in enumerate(bundles, 1):
        progress(done, len(bundles), "Looking for the disk list")
        try:
            if not unityfs.find_needles(bundle, [CLASS_NEEDLE]):
                continue
            revision = unityfs.read_bundle_info(bundle).unity_revision
        except unityfs.BundleFormatError as exc:
            log.warning("Skipped %s: %s", bundle.name, exc)
            unreadable.append(bundle)
            continue
        path_id = script_path_id(bundle)
        if path_id is not None:
            return bundle, revision, path_id, unreadable
    extra = f" {len(unreadable)} bundle(s) couldn't be read." if unreadable else ""
    raise CatalogError(NOT_FOUND[0], NOT_FOUND[1] + extra, ASK_FORUM)


def id_needles(known_ids: Iterable[int], limit: int = ID_SAMPLE) -> list[bytes]:
    ids = sorted({i for i in known_ids if i in INT64})
    count = min(limit, len(ids))
    if count < 2:
        return [struct.pack("<q", i) for i in ids[:count]]
    last = len(ids) - 1
    return [struct.pack("<q", ids[n * last // (count - 1)]) for n in range(count)]


def scripts_holding_ids(bundle: Path, needles: list[bytes]) -> list[int]:
    import UnityPy

    votes: Counter[int] = Counter()
    for obj in UnityPy.load(str(bundle)).objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            if any(needle in obj.get_raw_data() for needle in needles):
                votes[obj.read().m_Script.m_PathID] += 1
        except Exception as exc:
            log.debug("Object %s in %s unreadable: %s", obj.path_id, bundle.name, exc)
    return [path_id for path_id, _ in votes.most_common()]


def find_disk_bundles(bundles: list[Path], script: Path | None, path_id: int,
                      progress: Progress = _no_progress) -> tuple[list[Path], list[Path]]:
    needle = struct.pack("<q", path_id)
    others = [b for b in bundles if b != script]
    found, unreadable = [], []
    for done, bundle in enumerate(others, 1):
        progress(done, len(others), "Checking the game's bundles")
        try:
            if unityfs.find_needles(bundle, [needle]):
                found.append(bundle)
        except unityfs.BundleFormatError as exc:
            log.warning("Skipped %s: %s", bundle.name, exc)
            unreadable.append(bundle)
    return found, unreadable


def _int_fields(tree: dict, prefix: tuple[str, ...] = ()):
    for key, value in tree.items():
        if isinstance(value, dict):
            yield from _int_fields(value, (*prefix, key))
        elif isinstance(value, int) and not isinstance(value, bool):
            yield (*prefix, key), value


def learn_id_path(trees: list[dict], known_ids: Collection[int]) -> tuple[str, ...] | None:
    known = set(known_ids)
    votes = Counter(path for tree in trees for path, value in _int_fields(tree) if value in known)
    if not votes:
        return None
    return min(votes, key=lambda path: (-votes[path], path != DEFAULT_ID_PATH, path))


def disk_from_tree(tree: dict, id_path: tuple[str, ...] = DEFAULT_ID_PATH) -> Disk | None:
    value = tree
    for key in id_path:
        value = value.get(key) if isinstance(value, dict) else None
    try:
        disk_id = int(value)
    except (TypeError, ValueError):
        return None
    internal = str(tree.get("m_Name") or "")
    shown = tree.get("displayName")
    label = shown.get("defaultString") if isinstance(shown, dict) else None
    name = label.strip() if isinstance(label, str) and label.strip() else internal or str(disk_id)
    scenes = tree.get("sexScenes")
    return Disk(disk_id, name, internal, len(scenes) if isinstance(scenes, list) else None)


def parse_version(text: str) -> tuple[int, int, int] | None:
    match = re.match(r"\s*(\d+)\.(\d+)\.(\d+)", text or "")
    return (int(match[1]), int(match[2]), int(match[3])) if match else None


def game_version(install: GameInstall) -> tuple[int, int, int] | None:
    import UnityPy

    try:
        for obj in UnityPy.load(str(install.data_dir / "globalgamemanagers")).objects:
            if obj.type.name == "PlayerSettings":
                return parse_version(str(obj.read_typetree(check_read=False).get("bundleVersion", "")))
    except Exception as exc:
        log.warning("Couldn't read the game's version: %s", exc)
    return None


def _typetree_generator(install: GameInstall, revision: str):
    from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator

    try:
        generator = TypeTreeGenerator(unity_version=revision)
        generator.load_local_game(str(install.root))
    except Exception as exc:
        raise CatalogError(
            "The game's code couldn't be read",
            f"Reading the class layouts from {install.data_dir.name} failed ({exc}).",
            ASK_FORUM,
        ) from exc
    return generator


def read_disks(install: GameInstall, revision: str, bundles: list[Path], script_id: int,
               known_ids: Collection[int] = ()) -> list[Disk]:
    import UnityPy

    env = UnityPy.Environment()
    env.typetree_generator = _typetree_generator(install, revision)
    for bundle in bundles:
        env.load_file(str(bundle))
    trees = []
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            if obj.read().m_Script.m_PathID != script_id:
                continue
            trees.append(obj.read_typetree())
        except Exception as exc:
            log.warning("Object %s couldn't be read: %s", obj.path_id, exc)
    id_path = learn_id_path(trees, known_ids) or DEFAULT_ID_PATH
    if id_path != DEFAULT_ID_PATH:
        log.warning("Disk ids are stored in %s now", ".".join(id_path))
    return [disk for tree in trees if (disk := disk_from_tree(tree, id_path))]


def split_disks(disks: list[Disk], revision: str, unreadable: tuple[str, ...] = ()) -> Catalog:
    unique = list({d.id: d for d in disks}.values())
    order = lambda d: (d.name.casefold(), d.id)
    keep = sorted((d for d in unique if d.scenes != 0), key=order)
    skipped = sorted((d for d in unique if d.scenes == 0), key=order)
    return Catalog(tuple(keep), tuple(skipped), revision, unreadable=unreadable)


def _read(install: GameInstall, revision: str, bundles: list[Path], path_id: int,
          known_ids: Collection[int], progress: Progress) -> list[Disk]:
    progress(0, 1, "Reading the disks")
    disks = read_disks(install, revision, bundles, path_id, known_ids)
    progress(1, 1, "Reading the disks")
    return disks


def _names(bundles: Iterable[Path]) -> tuple[str, ...]:
    return tuple(sorted({b.name for b in bundles}))


def _scan_by_class(install: GameInstall, bundles: list[Path], progress: Progress,
                   known_ids: Collection[int]) -> Catalog:
    script, revision, path_id, bad1 = find_script_bundle(bundles, progress)
    disk_bundles, bad2 = find_disk_bundles(bundles, script, path_id, progress)
    disks = _read(install, revision, [script, *disk_bundles], path_id, known_ids, progress)
    return split_disks(disks, revision, _names(bad1 + bad2))


def _scan_by_ids(install: GameInstall, bundles: list[Path], progress: Progress,
                 known_ids: Collection[int]) -> Catalog:
    needles, known = id_needles(known_ids), set(known_ids)
    tried: set[int] = set()
    unreadable: list[Path] = []
    for done, bundle in enumerate(bundles, 1):
        if len(tried) >= MAX_SCRIPT_TRIES:
            break
        progress(done, len(bundles), "Looking for your disks in the game files")
        try:
            if not unityfs.find_needles(bundle, needles):
                continue
            revision = unityfs.read_bundle_info(bundle).unity_revision
        except unityfs.BundleFormatError as exc:
            log.warning("Skipped %s: %s", bundle.name, exc)
            unreadable.append(bundle)
            continue
        for path_id in scripts_holding_ids(bundle, needles):
            if path_id in tried or len(tried) >= MAX_SCRIPT_TRIES:
                continue
            tried.add(path_id)
            disk_bundles, bad = find_disk_bundles(bundles, None, path_id, progress)
            disks = _read(install, revision, disk_bundles, path_id, known, progress)
            if known.intersection(d.id for d in disks):
                log.warning("Found the disks through the save's ids (script %s in %s)",
                            path_id, ", ".join(_names(disk_bundles)))
                return split_disks(disks, revision, _names(unreadable + bad))
    raise CatalogError(NOT_FOUND[0], NOT_FOUND[1], ASK_FORUM)


def _scan(install: GameInstall, bundles: list[Path], progress: Progress,
          known_ids: Collection[int] = ()) -> Catalog:
    try:
        found = _scan_by_class(install, bundles, progress, known_ids)
    except CatalogError:
        if not known_ids:
            raise
        log.warning("No bundle defines %s. Trying the ids from the save instead.", DISK_CLASS)
        return _scan_by_ids(install, bundles, progress, known_ids)
    everything = found.disks + found.skipped
    if not known_ids or set(known_ids).intersection(d.id for d in everything):
        return found
    log.warning("None of the save's %d disks came from %s. Trying the ids instead.", len(known_ids), DISK_CLASS)
    try:
        return _scan_by_ids(install, bundles, progress, known_ids)
    except CatalogError:
        return found


def _load_cache(path: Path, key: str) -> Catalog | None:
    try:
        data = json.loads(path.read_text("utf-8"))
        if data.get("version") != CACHE_VERSION or data.get("fingerprint") != key:
            return None
        disks = tuple(Disk(*row) for row in data["disks"])
        skipped = tuple(Disk(*row) for row in data["skipped"])
        return Catalog(disks, skipped, str(data["unity_version"]), from_cache=True)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def _save_cache(path: Path, key: str, catalog: Catalog) -> None:
    data = {
        "version": CACHE_VERSION,
        "fingerprint": key,
        "unity_version": catalog.unity_version,
        "disks": [list(astuple(d)) for d in catalog.disks],
        "skipped": [list(astuple(d)) for d in catalog.skipped],
    }
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(data), "utf-8")
        os.replace(tmp, path)
    except OSError as exc:
        log.warning("Couldn't write the disk cache %s: %s", path, exc)


def build_catalog(install: GameInstall, cache_file: Path | None = None,
                  progress: Progress | None = None, known_ids: Collection[int] = ()) -> Catalog:
    bundles = list_bundles(install)
    key = fingerprint(bundles)
    if cache_file and (cached := _load_cache(cache_file, key)):
        log.info("Disk list from cache: %d disks", len(cached.disks))
        return cached
    started = time.perf_counter()
    result = _scan(install, bundles, progress or _no_progress, known_ids)
    log.info("Scanned %d bundles in %.1fs: %d disks, %d skipped, %d unreadable bundles",
             len(bundles), time.perf_counter() - started, len(result.disks),
             len(result.skipped), len(result.unreadable))
    if not result.disks:
        raise CatalogError(
            "No disks found",
            "The disk list was found, but no disks could be read from it.",
            ASK_FORUM,
        )
    if cache_file:
        _save_cache(cache_file, key, result)
    return result
