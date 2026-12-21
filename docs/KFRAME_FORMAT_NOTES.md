# KinetiFrame format notes

Source: the upstream repository's `docs/file-formats.md` and `README.md` on branch `develop`.

## Confirmed facts

- A `.kframe` file is a standard ZIP archive.
- It contains `manifest.json`, `document.json`, `snapshot.json`, and `archive-paths.json`.
- It may contain `frames/`, `performances/`, `project-assets/`, `portable-assets/`, and `dependencies/actors/<actor-id>/`.
- While editing, a project is stored as a folder with JSON documents and PNG drawings.
- The upstream documentation explicitly says the format is not yet a frozen, versioned specification.
- KinetiFrame validates imported project data and rewrites asset paths during import.

## What this bridge must not assume

The archive layout alone is not enough to safely generate a working project. Field-level details are defined by Kotlin models and codecs in the upstream source. Do not invent JSON fields or claim compatibility based only on the filenames.

## Next research targets

- `ProjectManifest` and `ProjectSaveDocument`.
- The JSON serializers/codecs and their default values.
- `KframeArchiver.kt` and the import validation path.
- Existing compatibility tests and sample project archives.

Only after those are understood should a converter write KinetiFrame-native project documents.
