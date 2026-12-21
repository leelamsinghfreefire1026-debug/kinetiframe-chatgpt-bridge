# KinetiFrame format notes

Source: the upstream repository's `docs/file-formats.md` and Kotlin model/archiver sources on branch `develop`. Upstream is actively developed; these notes are a snapshot, not a promise that the format is frozen.

## Confirmed archive layout

A `.kframe` is a ZIP archive containing:

- `manifest.json`
- `document.json`
- `snapshot.json`
- `archive-paths.json`
- Project drawings and media under folders such as `frames/`, `performances/`, and `project-assets/`
- Referenced actor revisions under `dependencies/actors/<actor-id>/`

## Confirmed manifest fields

The upstream `ProjectManifest` model currently defines:

- `schemaVersion` (default 1)
- `projectId`
- `displayName`
- `stage` (a `StageDimensions` model)
- `fps` (validated from 1 through 30)
- `createdAtEpochMs`
- `updatedAtEpochMs`
- `totalFrames` (default 1)
- `isPackDraft` (default false)
- `thumbnailPath` (nullable)

## Confirmed document fields

The upstream `ProjectSaveDocument` model currently defines:

- `schemaVersion` (default 1)
- `project` (a `ProjectDocument`)
- `frameLayers` (map of frame index to layer lists)
- `totalFrames`
- `activeLayerIndex` (default 0)
- `linkedCels` (layer ID to frame index to stable cel ID; defaults empty)

Frame pixel content is stored separately as PNGs under `frames/`, not inside `document.json`.

## Import rules that matter

The upstream importer validates the manifest and full document, checks project identity and stage/fps consistency, checks snapshots, relocates portable assets, validates actor dependencies, and refuses a project-ID collision rather than overwriting the existing project. It also rejects archive paths that escape the staging directory.

## What this bridge must not assume

The two model files above are not the entire schema. A valid project also depends on nested models, JSON serialization defaults, frame PNG naming/storage rules, actor dependencies, performance documents, and path relocation behavior. Never generate a native `.kframe` by guessing those details.

## Next research targets

- `ProjectDocument`, `StageDimensions`, `Layer`, and frame/cel storage helpers.
- JSON serialization configuration and compatibility tests.
- Import validation and archive path relocation.
- A real exported sample project, if the user chooses to provide one.

A converter should be written only after those details are verified against upstream source and a test fixture.
