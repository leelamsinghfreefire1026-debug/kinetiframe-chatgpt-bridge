#!/usr/bin/env python3
"""Build a KinetiFrame .kpack stamp pack from square PNG artwork.

The output follows the published KinetiFrame PackManifest layout. It is a
Library stamp pack, not a native .kframe animation project.
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import zipfile
from pathlib import Path

PNG_SIGNATURE = bytes((137, 80, 78, 71, 13, 10, 26, 10))
MAX_ITEMS = 200
MAX_ITEM_BYTES = 25 * 1024 * 1024
MAX_TOTAL_BYTES = 500 * 1024 * 1024


def png_dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise ValueError(f"Not a valid PNG file: {path.name}")
    return struct.unpack(">II", header[16:24])


def safe_item_name(path: Path) -> str:
    name = re.sub(r"\s+", " ", path.stem).strip()
    if not name:
        raise ValueError(f"Artwork filename has no usable name: {path.name}")
    if len(name) > 40:
        name = name[:40].rstrip()
    return name


def build_pack(
    images: list[str],
    output: str,
    pack_name: str,
    canvas_dimension: int = 512,
    author: str = "",
    force: bool = False,
) -> dict:
    if not 1 <= len(images) <= MAX_ITEMS:
        raise ValueError(f"Provide between 1 and {MAX_ITEMS} PNG images.")
    if not 1 <= len(pack_name) <= 60:
        raise ValueError("Pack name must contain 1 to 60 characters.")
    if canvas_dimension <= 0:
        raise ValueError("Canvas dimension must be positive.")

    paths = [Path(item) for item in images]
    names = [safe_item_name(path) for path in paths]
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("Artwork filenames must produce unique item names.")

    total_bytes = 0
    for path in paths:
        if not path.is_file():
            raise ValueError(f"Artwork file not found: {path}")
        size = path.stat().st_size
        if size > MAX_ITEM_BYTES:
            raise ValueError(f"Artwork exceeds 25 MiB: {path.name}")
        total_bytes += size
        if total_bytes > MAX_TOTAL_BYTES:
            raise ValueError("Artwork set exceeds the 500 MiB total limit.")
        width, height = png_dimensions(path)
        if (width, height) != (canvas_dimension, canvas_dimension):
            raise ValueError(
                f"{path.name} is {width}x{height}; expected "
                f"{canvas_dimension}x{canvas_dimension}. Resize/pad it before packing."
            )

    destination = Path(output)
    if destination.exists() and not force:
        raise FileExistsError(
            f"Output already exists: {destination}. Choose another name or pass --force."
        )
    destination.parent.mkdir(parents=True, exist_ok=True)

    items = []
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for index, path in enumerate(paths):
            filename = f"frame_{index:03d}.png"
            archive.write(path, arcname=filename)
            items.append({
                "file": filename,
                "index": index,
                "name": names[index],
                "desc": "",
            })
        manifest = {
            "pack_name": pack_name,
            "author": author,
            "total_items": len(items),
            "canvas_dimension": canvas_dimension,
            "items": items,
        }
        archive.writestr("meta.json", json.dumps(manifest, ensure_ascii=False, indent=2))

    return {
        "ok": True,
        "output": str(destination),
        "pack_name": pack_name,
        "total_items": len(items),
        "canvas_dimension": canvas_dimension,
        "bytes": destination.stat().st_size,
        "note": "KinetiFrame stamp pack (.kpack), not a native animation project (.kframe).",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", help="Square PNG artwork files, in pack order")
    parser.add_argument("-o", "--output", required=True, help="Output .kpack path")
    parser.add_argument("--name", required=True, help="Pack name (1-60 characters)")
    parser.add_argument("--author", default="", help="Optional author label")
    parser.add_argument("--canvas", type=int, default=512, help="Square canvas size (default: 512)")
    parser.add_argument("--force", action="store_true", help="Replace an existing output file")
    args = parser.parse_args()
    try:
        result = build_pack(
            args.images, args.output, args.name, args.canvas, args.author, args.force
        )
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
