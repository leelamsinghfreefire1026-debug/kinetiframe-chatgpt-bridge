# Connection plan

## Confirmed constraints

KinetiFrame is an offline-first Android app. Editing data lives in app-private storage; sharing/backing up a project creates a portable .kframe ZIP archive. The app has no built-in account or cloud service.

A GitHub connection alone cannot control the app running on a phone. The first integration therefore uses explicit file hand-off. Direct device control would require a separately installed device-side component or a modified app build, plus authenticated transport.

## Staged plan

### Phase 0 — inspect and document (complete)

- Recorded upstream archive and model facts.
- Added a read-only .kframe structural inspector.
- Added tests for malformed archives and unsafe paths.

### Phase 1 — portable stamp-pack hand-off (implemented; real-phone verification pending)

- Added bridge/kpack_builder.py to create a documented .kpack stamp pack from square PNG artwork.
- Added bridge/kpack_validator.py to validate pack structure before import without extracting files.
- Added tests for pack layout, image dimensions, manifest data, unsafe paths, duplicate entries, unlisted files and PNG CRC errors.
- Added import and upstream compatibility notes.
- Added a manual GitHub Actions workflow. It is intentionally manual to conserve the user's free Actions minutes.

A .kpack is a reusable stamp pack, not a complete animation project. It does not create a timeline or animate a scene automatically. Real-device import still needs to be tested.

### Phase 2 — native project interchange

- Obtain a real .kframe exported by the user, only with their explicit choice.
- Verify the full nested project model, frame PNG naming, layer data, linked cels, snapshots and dependencies against upstream source.
- Implement a converter only after the schema and compatibility behavior are covered by tests.
- Import through KinetiFrame's normal project-import flow; never write into private app storage.

### Phase 3 — ChatGPT tool interface

- Expose safe operations such as inspect archive, list assets, validate interchange package and prepare a project bundle.
- Keep file operations scoped to an explicitly supplied project/package.
- Return a clear preview/summary before any operation that changes a project.

### Phase 4 — optional Android companion

A future companion or modified KinetiFrame build could receive authenticated commands and exchange files with the phone. This requires a reachable HTTPS endpoint or user-mediated file hand-off. Do not expose an unauthenticated Android service to the public internet. A companion app would also need to be installed by the user; it cannot silently attach itself to the existing app.

## Important limitation

A hosted ChatGPT integration cannot automatically reach a phone's localhost or private Wi-Fi address. A device-side component, secure relay/tunnel, or manual file hand-off is required. The current v1 uses manual file hand-off.

## Security rules

- Treat all archive contents and imported JSON as untrusted.
- Reject absolute paths, parent-directory traversal and suspicious ZIP entries.
- Never execute code from an animation project.
- Do not upload project assets anywhere without the user's explicit choice.
- Do not store GitHub tokens, tunnel credentials or API keys in this repository.
- Never silently overwrite an existing project.
