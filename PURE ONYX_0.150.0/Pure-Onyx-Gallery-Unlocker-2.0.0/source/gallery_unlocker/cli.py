from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Callable

from . import APP_NAME, __version__, bridge, logfile, settings

EXIT_OK, EXIT_FAILED = 0, 1
IS_EXE = "__compiled__" in globals()


def default_ask() -> Callable[[str], str] | None:
    return None if IS_EXE else input


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gallery_unlocker",
        description=f"{APP_NAME} {__version__}. Run without flags to open the window.",
    )
    parser.add_argument("--game", metavar="PATH", help="the Pure Onyx folder (or pure-onyx.exe)")
    parser.add_argument("--save", metavar="PATH", help="Persistent2.save or the folder it's in")
    parser.add_argument("--new-save", action="store_true",
                        help="create a fresh save first if the game hasn't written one yet")
    parser.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    parser.add_argument("-y", "--yes", action="store_true", help="don't ask before writing")
    parser.add_argument("--list-backups", action="store_true", help="list the backups of your save")
    parser.add_argument("--restore", metavar="NAME", help='put a backup back ("latest" for the newest)')
    return parser


def _ok(result: dict, out) -> dict | list | bool | None:
    if result["ok"]:
        return result["data"]
    error = result["error"]
    print(f"\n{error['title']}\n  {error['message']}", file=out)
    if error.get("hint"):
        print(f"  {error['hint']}", file=out)
    return None


def _print_status(status: dict, out) -> None:
    game, found_save = status["game"], status["save"]
    print(f"Game: {game['path'] if game else 'not found'}", file=out)
    if found_save["problem"]:
        print(f"Save: {found_save['path'] or 'not found'} ({found_save['problem']['title']})", file=out)
    else:
        print(f"Save: {found_save['path']} ({found_save['unlocked']} disks unlocked)", file=out)
    if found_save["canCreate"]:
        print("Add --new-save to create a fresh save with nothing unlocked.", file=out)
    if status["running"]:
        print("Pure Onyx is running. Close it before writing anything.", file=out)


def _restore(api: bridge.Api, name: str, out) -> int:
    if name == "latest":
        backups = _ok(api.list_backups(), out)
        if not backups:
            print("There are no backups yet.", file=out)
            return EXIT_FAILED
        name = backups[0]["file"]
    done = _ok(api.restore(name), out)
    if done is None:
        return EXIT_FAILED
    print(f"Restored {done['restored']}. Your save now has {done['unlocked']} disks.", file=out)
    if done["safetyBackup"]:
        print(f"The save you had before is kept as {done['safetyBackup']}.", file=out)
    return EXIT_OK


def _unlock(api: bridge.Api, args, ask: Callable[[str], str] | None, out) -> int:
    scan = _ok(api.scan(), out)
    if scan is None:
        return EXIT_FAILED
    print(f"The game has {scan['total']} disks. Your save has {scan['owned']} of them.", file=out)
    missing = scan["total"] - scan["owned"]
    if not missing:
        print("Nothing to add.", file=out)
        return EXIT_OK
    for group in scan["characters"]:
        names = [disk["short"] for disk in group["disks"] if not disk["owned"]]
        if names:
            print(f"  {group['name']}", file=out)
            for name in names:
                print(f"    + {name}", file=out)
    if args.dry_run:
        print("Dry run: nothing was written.", file=out)
        return EXIT_OK
    if not args.yes:
        if ask is None:
            print("Add --yes to write these changes. Nothing was changed.", file=out)
            return EXIT_OK
        if ask(f"Add these {missing} disks to your save? [y/N] ").strip().lower() not in ("y", "yes"):
            print("Cancelled. Nothing was changed.", file=out)
            return EXIT_OK
    done = _ok(api.apply(), out)
    if done is None:
        return EXIT_FAILED
    print(f"Added {done['added']} disks. Backup: {done['backup']}", file=out)
    return EXIT_OK


def _default_api() -> bridge.Api:
    data = settings.app_data_dir()
    logfile.start_logging(data / "logs")
    return bridge.Api(app_dir=Path(sys.argv[0]).resolve().parent, data_dir=data, remember_choices=False)


def main(argv: list[str] | None = None, api: bridge.Api | None = None,
         ask: Callable[[str], str] | None = None, out=sys.stdout) -> int:
    args = build_parser().parse_args(argv)
    ask = ask or default_ask()
    api = api or _default_api()
    for value, setter in ((args.game, api.set_game_path), (args.save, api.set_save_path)):
        if value and _ok(setter(value), out) is None:
            return EXIT_FAILED
    status = _ok(api.get_status(), out)
    if status is None:
        return EXIT_FAILED
    if args.new_save and status["save"]["canCreate"]:
        status = _ok(api.create_save(), out)
        if status is None:
            return EXIT_FAILED
        print(f"Created a fresh save: {status['save']['path']}", file=out)
    _print_status(status, out)
    if args.list_backups:
        for backup in _ok(api.list_backups(), out) or []:
            print(f"  {backup['file']}  ({backup['disks']} disks)", file=out)
        return EXIT_OK
    if args.restore:
        return _restore(api, args.restore, out)
    return _unlock(api, args, ask, out)
