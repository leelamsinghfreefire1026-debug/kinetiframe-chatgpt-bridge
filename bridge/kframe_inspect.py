#!/usr/bin/env python3
"""Read-only structural inspector for KinetiFrame .kframe ZIP archives.

This checks archive safety and expected top-level metadata presence. It does NOT
validate the full KinetiFrame Kotlin document schema or modify the input file.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import PurePosixPath

REQUIRED = ("manifest.json", "document.json")
OPTIONAL = ("snapshot.json", "archive-paths.json")
MAX_ENTRIES = 20_000
MAX_UNCOMPRESSED = 2 * 1024 * 1024 * 1024


def inspect_archive(filename: str) -> dict:
    with zipfile.ZipFile(filename, "r") as archive:
        infos = archive.infolist()
        if len(infos) > MAX_ENTRIES:
            raise ValueError(f"Archive has too many entries ({len(infos)}).")

        total_size = sum(info.file_size for info in infos)
        if total_size > MAX_UNCOMPRESSED:
            raise ValueError("Archive expands beyond the 2 GiB inspection limit.")

        names = []
        for info in infos:
            name = info.filename
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name:
                raise ValueError(f"Unsafe archive path: {name!r}")
            if info.flag_bits & 0x1:
                raise ValueError(f"Encrypted entries are not supported: {name!r}")
            names.append(name)

        missing = [name for name in REQUIRED if name not in names]
        present_optional = [name for name in OPTIONAL if name in names]

        metadata = {}
        for name in present_optional + [n for n in REQUIRED if n in names]:
            if name.endswith(".json"):
                try:
                    metadata[name] = json.loads(archive.read(name).decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise ValueError(f"{name} is not valid UTF-8 JSON: {exc}") from exc

        snapshot_consistent = None
        if "snapshot.json" in metadata:
            snapshot = metadata["snapshot.json"]
            manifest = metadata.get("manifest.json")
            document = metadata.get("document.json")
            if isinstance(snapshot, dict) and manifest is not None and document is not None:
                # Upstream documentation says snapshot combines manifest and document.
                # Do not guess its exact shape; report that it was parsed only.
                snapshot_consistent = "not_checked_schema_not_frozen"

        return {
            "file": filename,
            "format": "zip",
            "entry_count": len(infos),
            "uncompressed_bytes": total_size,
            "required_files_present": not missing,
            "missing_required_files": missing,
            "optional_files_present": present_optional,
            "snapshot_check": snapshot_consistent,
            "entries": names,
            "warning": "Structural inspection only; full KinetiFrame schema validation is not performed.",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="Path to a .kframe archive")
    args = parser.parse_args()
    try:
        result = inspect_archive(args.archive)
    except (OSError, zipfile.BadZipFile, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 2
    print(json.dumps({"ok": result["required_files_present"], **result}, indent=2))
    return 0 if result["required_files_present"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
