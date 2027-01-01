from __future__ import annotations

import os
import struct
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO, Collection, Iterator

SIGNATURE = "UnityFS"
COMPRESSION_MASK = 0x3F
FLAG_INFO_AT_END = 0x80
FLAG_PADDING_AT_START = 0x200
FLAG_ENCRYPTED = 0x400
RESOURCE_SUFFIXES = (".resS", ".resource")
MAX_INFO_SIZE = 64 * 1024 * 1024
MAX_BLOCK_SIZE = 256 * 1024 * 1024


class BundleFormatError(Exception):
    pass


@dataclass(frozen=True)
class Block:
    uncompressed_size: int
    compressed_size: int
    flags: int


@dataclass(frozen=True)
class Node:
    offset: int
    size: int
    flags: int
    name: str


@dataclass(frozen=True)
class BundleInfo:
    path: Path
    unity_revision: str
    blocks: tuple[Block, ...]
    nodes: tuple[Node, ...]
    data_start: int


def _read_exact(f: BinaryIO, n: int) -> bytes:
    data = f.read(n)
    if len(data) != n:
        raise BundleFormatError("the file ends early")
    return data


def _cstring(f: BinaryIO, limit: int = 256) -> str:
    raw = bytearray()
    while (c := f.read(1)) != b"\0":
        if not c or len(raw) >= limit:
            raise BundleFormatError("the header is cut off")
        raw += c
    return raw.decode("utf-8", "replace")


def _align16(f: BinaryIO) -> None:
    f.seek((f.tell() + 15) // 16 * 16)


def _decompress(data: bytes, size: int, method: int) -> bytes:
    if method == 0:
        return data
    try:
        from UnityPy.helpers import CompressionHelper

        out = CompressionHelper.DECOMPRESSION_MAP[method](data, size)
    except Exception as exc:
        raise BundleFormatError(f"a block can't be unpacked (method {method}): {exc}") from exc
    if len(out) != size:
        raise BundleFormatError("a block has the wrong size after unpacking")
    return bytes(out)


def _parse_info(info: bytes) -> tuple[tuple[Block, ...], tuple[Node, ...]]:
    try:
        pos = 16
        (count,) = struct.unpack_from(">i", info, pos)
        pos += 4
        blocks = []
        for _ in range(count):
            blocks.append(Block(*struct.unpack_from(">IIH", info, pos)))
            pos += 10
        (count,) = struct.unpack_from(">i", info, pos)
        pos += 4
        nodes = []
        for _ in range(count):
            offset, size, flags = struct.unpack_from(">qqI", info, pos)
            end = info.index(b"\0", pos + 20)
            nodes.append(Node(offset, size, flags, info[pos + 20:end].decode("utf-8", "replace")))
            pos = end + 1
    except (struct.error, ValueError) as exc:
        raise BundleFormatError("the block table is damaged") from exc
    return tuple(blocks), tuple(nodes)


def _parse(f: BinaryIO, path: Path) -> BundleInfo:
    if _cstring(f) != SIGNATURE:
        raise BundleFormatError("not a UnityFS bundle")
    (version,) = struct.unpack(">I", _read_exact(f, 4))
    _cstring(f)
    revision = _cstring(f)
    size, packed_size, info_size, flags = struct.unpack(">qIII", _read_exact(f, 20))
    file_size = os.fstat(f.fileno()).st_size
    if flags & FLAG_ENCRYPTED:
        raise BundleFormatError("the bundle is encrypted")
    if size > file_size or info_size > MAX_INFO_SIZE:
        raise BundleFormatError("the file is shorter than its header says")
    if version >= 7:
        _align16(f)
    if flags & FLAG_INFO_AT_END:
        here = f.tell()
        if packed_size > file_size - here:
            raise BundleFormatError("the block table would start before the bundle does")
        f.seek(file_size - packed_size)
        packed = _read_exact(f, packed_size)
        f.seek(here)
    else:
        packed = _read_exact(f, packed_size)
    blocks, nodes = _parse_info(_decompress(packed, info_size, flags & COMPRESSION_MASK))
    if flags & FLAG_PADDING_AT_START:
        _align16(f)
    total = sum(b.uncompressed_size for b in blocks)
    if any(n.offset + n.size > total for n in nodes):
        raise BundleFormatError("a file inside the bundle points past its end")
    return BundleInfo(path, revision, blocks, nodes, f.tell())


def read_bundle_info(path: Path) -> BundleInfo:
    try:
        with open(path, "rb") as f:
            return _parse(f, Path(path))
    except struct.error as exc:
        raise BundleFormatError("the header is cut off") from exc
    except OSError as exc:
        raise BundleFormatError(f"Windows couldn't read it ({exc.strerror or exc})") from exc


def serialized_ranges(info: BundleInfo) -> list[tuple[int, int]]:
    return [(n.offset, n.offset + n.size) for n in info.nodes if not n.name.endswith(RESOURCE_SUFFIXES)]


def _serialized_blocks(f: BinaryIO, info: BundleInfo) -> Iterator[bytes | None]:
    ranges = serialized_ranges(info)
    upos, cpos = 0, info.data_start
    for block in info.blocks:
        start, end = upos, upos + block.uncompressed_size
        if any(a < end and start < b for a, b in ranges):
            if max(block.uncompressed_size, block.compressed_size) > MAX_BLOCK_SIZE:
                raise BundleFormatError(f"a block claims to be {block.uncompressed_size} bytes, too large to unpack")
            f.seek(cpos)
            raw = _read_exact(f, block.compressed_size)
            yield _decompress(raw, block.uncompressed_size, block.flags & COMPRESSION_MASK)
        else:
            yield None
        upos, cpos = end, cpos + block.compressed_size


def find_needles(path: Path, needles: Collection[bytes]) -> set[bytes]:
    wanted = set(needles)
    if not wanted:
        return set()
    info = read_bundle_info(path)
    overlap = max(map(len, wanted)) - 1
    found: set[bytes] = set()
    carry = b""
    try:
        with open(path, "rb") as f:
            for data in _serialized_blocks(f, info):
                if data is None:
                    carry = b""
                    continue
                window = carry + data
                found |= {n for n in wanted - found if n in window}
                if found == wanted:
                    break
                carry = window[-overlap:] if overlap else b""
    except OSError as exc:
        raise BundleFormatError(f"Windows couldn't read it ({exc.strerror or exc})") from exc
    return found
