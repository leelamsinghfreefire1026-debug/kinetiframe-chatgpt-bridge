#!/usr/bin/env python3
"""Validate a KinetiFrame .kpack archive without extracting or modifying it."""
from __future__ import annotations
import argparse, json, os, struct, sys, zipfile, zlib
from pathlib import PurePosixPath

PNG_SIGNATURE = bytes((137, 80, 78, 71, 13, 10, 26, 10))
MAX_ITEMS = 200
MAX_ENTRY_BYTES = 25 * 1024 * 1024
MAX_TOTAL_BYTES = 500 * 1024 * 1024
MAX_MANIFEST_BYTES = 256 * 1024

def plain_filename(name: str) -> bool:
    path = PurePosixPath(name)
    return name not in ("", ".", "..") and not path.is_absolute() and len(path.parts) == 1 and "/" not in name and "\\" not in name and ":" not in name

def png_dimensions(data: bytes, label: str = "PNG") -> tuple[int, int]:
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError(f"{label}: invalid PNG signature")
    offset, width, height = 8, None, None
    seen_idat = seen_iend = False
    first = True
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError(f"{label}: truncated PNG chunk")
        length = struct.unpack(">I", data[offset:offset+4])[0]
        kind = data[offset+4:offset+8]
        end = offset + 12 + length
        if end > len(data):
            raise ValueError(f"{label}: PNG chunk exceeds file size")
        payload = data[offset+8:offset+8+length]
        expected = struct.unpack(">I", data[offset+8+length:end])[0]
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != expected:
            raise ValueError(f"{label}: PNG chunk CRC mismatch")
        if first:
            if kind != b"IHDR" or length != 13:
                raise ValueError(f"{label}: IHDR must be the first 13-byte chunk")
            width, height = struct.unpack(">II", payload[:8])
            if not width or not height:
                raise ValueError(f"{label}: PNG dimensions must be positive")
            first = False
        elif kind == b"IHDR":
            raise ValueError(f"{label}: duplicate IHDR chunk")
        if kind == b"IDAT":
            seen_idat = True
        if kind == b"IEND":
            if length != 0:
                raise ValueError(f"{label}: IEND must be empty")
            seen_iend = True
            offset = end
            break
        offset = end
    if first or not seen_idat or not seen_iend or offset != len(data):
        raise ValueError(f"{label}: incomplete PNG structure")
    return width, height

def validate_pack(path: str) -> dict:
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        if not infos:
            raise ValueError("Archive is empty")
        names = [info.filename for info in infos]
        if len(names) != len(set(names)):
            raise ValueError("Archive contains duplicate entry names")
        for info in infos:
            if info.is_dir() or not plain_filename(info.filename):
                raise ValueError(f"Archive entry must be a plain root filename: {info.filename!r}")
            mode = (info.external_attr >> 16) & 0xFFFF
            if mode and (mode & 0o170000) == 0o120000:
                raise ValueError(f"Symbolic links are not allowed: {info.filename}")
            if info.file_size > MAX_ENTRY_BYTES:
                raise ValueError(f"Archive entry exceeds 25 MiB: {info.filename}")
        if sum(info.file_size for info in infos) > MAX_TOTAL_BYTES:
            raise ValueError("Archive contents exceed the 500 MiB total limit")
        by_name = {info.filename: info for info in infos}
        meta = by_name.get("meta.json")
        if meta is None:
            raise ValueError("Missing root meta.json")
        if meta.file_size > MAX_MANIFEST_BYTES:
            raise ValueError("meta.json exceeds the 256 KiB limit")
        try:
            manifest = json.loads(archive.read(meta).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(f"meta.json is not valid UTF-8 JSON: {exc}") from exc
        if not isinstance(manifest, dict):
            raise ValueError("meta.json must contain a JSON object")
        pack_name, author = manifest.get("pack_name"), manifest.get("author", "")
        count, dimension, items = manifest.get("total_items"), manifest.get("canvas_dimension"), manifest.get("items")
        if not isinstance(pack_name, str) or not 1 <= len(pack_name.strip()) <= 60:
            raise ValueError("pack_name must contain 1-60 characters")
        if not isinstance(author, str):
            raise ValueError("author must be a string")
        if not isinstance(count, int) or isinstance(count, bool):
            raise ValueError("total_items must be an integer")
        if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension <= 0:
            raise ValueError("canvas_dimension must be a positive integer")
        if not isinstance(items, list) or not 1 <= len(items) <= MAX_ITEMS:
            raise ValueError(f"items must contain 1-{MAX_ITEMS} entries")
        if count != len(items):
            raise ValueError("total_items does not match items length")
        expected, filenames, indices = {"meta.json"}, set(), set()
        for item in items:
            if not isinstance(item, dict):
                raise ValueError("Every item must be a JSON object")
            filename, index = item.get("file"), item.get("index")
            name, desc = item.get("name"), item.get("desc", "")
            if not isinstance(filename, str) or not plain_filename(filename):
                raise ValueError("Each item file must be a plain root filename")
            if filename == "meta.json" or filename in filenames:
                raise ValueError(f"Duplicate or reserved item filename: {filename}")
            if not isinstance(index, int) or isinstance(index, bool) or index < 0 or index in indices:
                raise ValueError("Item indices must be unique non-negative integers")
            if not isinstance(name, str) or not 1 <= len(name.strip()) <= 40:
                raise ValueError("Item names must contain 1-40 characters")
            if not isinstance(desc, str) or len(desc) > 200:
                raise ValueError("Item descriptions must be at most 200 characters")
            filenames.add(filename); indices.add(index); expected.add(filename)
            info = by_name.get(filename)
            if info is None:
                raise ValueError(f"Missing artwork file: {filename}")
            width, height = png_dimensions(archive.read(info), filename)
            if (width, height) != (dimension, dimension):
                raise ValueError(f"{filename} is {width}x{height}; expected {dimension}x{dimension}")
        if set(by_name) != expected:
            extras = sorted(set(by_name) - expected)
            raise ValueError(f"Archive contains unlisted files: {', '.join(extras)}")
    return {"ok": True, "archive": str(path), "pack_name": pack_name, "total_items": count,
            "canvas_dimension": dimension, "entries": sorted(expected), "bytes": os.path.getsize(path)}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="Path to a .kpack archive")
    args = parser.parse_args()
    try:
        result = validate_pack(args.archive)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2)); return 2
    print(json.dumps(result, indent=2)); return 0

if __name__ == "__main__":
    raise SystemExit(main())
