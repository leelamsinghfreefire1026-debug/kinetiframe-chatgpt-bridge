# KinetiFrame .kpack upstream compatibility notes

Checked against the upstream KinetiFrame source on the `develop` branch on 21 December 2026.

## Confirmed format

- A `.kpack` is a ZIP archive.
- Its root contains `meta.json` and the PNG files named by the manifest.
- `meta.json` uses `pack_name`, `author`, `total_items`, `canvas_dimension`, and `items`.
- Each item uses `file`, `index`, `name`, `desc`, with optional `registration`.
- The upstream model validates pack-name length, positive canvas dimension, non-empty items, item count, unique filenames, safe plain filenames, non-negative indices, item-name length and description length.
- Import creates a fresh local library item ID rather than reusing the source pack ID.

## Import path behavior

The upstream `PackArchiver.import` implementation:
1. Requires the source file to exist.
2. Unpacks into a temporary staging directory.
3. Checks each extracted entry's canonical path stays inside that staging directory.
4. Reads and validates root `meta.json`.
5. Checks that every manifest-listed drawing exists.
6. Calls `LibraryRepository.exportPack`, which validates the manifest and checks the supplied frame-file set matches the manifest.

The upstream import implementation should remain the final authority. This bridge validator is an additional preflight check; it does not replace KinetiFrame's own validation.

## Bridge validator policy

The bridge is deliberately stricter in several places:
- only plain root-level files are accepted;
- duplicate ZIP entry names and unlisted files are rejected;
- symbolic links are rejected;
- archive entry and total uncompressed sizes are capped;
- PNG chunk CRCs and image dimensions are checked before import.

These extra restrictions are intended to make hand-off predictable and reduce malformed-archive risk. If upstream compatibility changes, re-check this document against the current source before changing the validator.

## Sources

- Upstream format guide: https://github.com/DonnC/kinetiframe/blob/develop/docs/file-formats.md
- Upstream archiver: https://github.com/DonnC/kinetiframe/blob/develop/modules/studio/src/main/java/com/donnclab/kinetiframe/library/data/PackArchiver.kt
- Upstream pack model: https://github.com/DonnC/kinetiframe/blob/develop/modules/studio/src/main/java/com/donnclab/kinetiframe/library/model/PackDocuments.kt
- Upstream library repository: https://github.com/DonnC/kinetiframe/blob/develop/modules/studio/src/main/java/com/donnclab/kinetiframe/library/data/LibraryRepository.kt
