from __future__ import annotations

import re
from typing import Iterable

from .catalog import Disk

OTHER = "Other"
CHARACTERS = (
    ("Onyx", "Onyx"),
    ("Fem Cop", "FemCop"),
    ("Blade Bunny (Female)", "BunnyBladeFemale"),
    ("Blade Bunny (Futa)", "BunnyBladeFuta"),
    ("Bat Bunny", "BunnyBat"),
    ("FK-Doll", "FKDoll"),
    ("DK-Doll (Female)", "DKDollFemale"),
    ("DK-Doll (Futa)", "DKDollFuta"),
    ("Ring Girl", "RingGirl"),
    ("Syndicate Girl", "SyndGirl"),
)
_SHORT_LABELS = {"Blade Bunny": "Blade Bunny (Female)", "DK-Doll": "DK-Doll (Female)"}

_BY_PREFIX = {prefix: label for label, prefix in CHARACTERS}
_ORDER = {label: n for n, (label, _) in enumerate(CHARACTERS)}
_HEAD = re.compile(r"(.+?)\s+[+-]\s+(.+)")
_WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z][a-z0-9]*|[a-z0-9]+")


def _squash(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.casefold())


_BY_LOOKS = {_squash(text): label for text, label in
             [*((label, label) for label, _ in CHARACTERS), *((p, label) for label, p in CHARACTERS),
              *_SHORT_LABELS.items()]}


def _head(name: str) -> tuple[str, str] | None:
    match = _HEAD.fullmatch(name.strip())
    return (match[1], match[2]) if match else None


def _known(text: str) -> str | None:
    return _BY_LOOKS.get(_squash(text))


def character_of(disk: Disk) -> str:
    prefix = disk.internal_name.split("Vs", 1)[0] if "Vs" in disk.internal_name else ""
    if prefix in _BY_PREFIX:
        return _BY_PREFIX[prefix]
    head = _head(disk.name)
    if head:
        return _known(head[0]) or head[0]
    if prefix:
        return _known(prefix) or " ".join(_WORD.findall(prefix))
    return OTHER


def short_name(disk: Disk, character: str) -> str:
    head = _head(disk.name)
    if head and (_known(head[0]) or head[0]) == character:
        return head[1]
    return disk.name


def group(disks: Iterable[Disk]) -> list[tuple[str, list[Disk]]]:
    groups: dict[str, list[Disk]] = {}
    for disk in disks:
        groups.setdefault(character_of(disk), []).append(disk)

    def place(label: str):
        return (label == OTHER, _ORDER.get(label, len(_ORDER)), label.casefold())

    def by_name(label: str):
        return lambda d: (short_name(d, label).casefold(), d.id)

    return [(label, sorted(groups[label], key=by_name(label))) for label in sorted(groups, key=place)]
