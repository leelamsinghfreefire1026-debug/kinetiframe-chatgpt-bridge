# Connection plan

## Confirmed constraints

KinetiFrame's README describes it as an offline Android app with no account or cloud service. Its project data lives in app-private storage while editing. A share/backup operation produces a portable `.kframe` ZIP archive.

Therefore, ChatGPT cannot directly manipulate the running editor merely because this GitHub repository exists. The integration must use an explicit hand-off boundary.

## Staged plan

### Phase 0 — inspect and document (in progress)

- Record the upstream file-format facts.
- Add a read-only archive inspector.
- Add tests for malformed archives and unsafe paths.

### Phase 1 — portable project hand-off

- Learn the exact JSON models and required fields from upstream source and compatibility tests.
- Create a small, versioned interchange format for generated frames, timing, canvas size and scene notes.
- Add a converter only after the exact KinetiFrame document model is verified.
- Import through KinetiFrame's normal project-import flow; never write into private app storage.

### Phase 2 — ChatGPT tool interface

- Expose safe operations such as inspect archive, list assets, validate interchange package and prepare a project bundle.
- Keep file operations scoped to an explicitly supplied project/package.
- Return a clear preview/summary before any operation that changes a project.

### Phase 3 — optional Android companion

A future companion could receive authenticated commands and exchange files with the phone. This requires a reachable HTTPS endpoint or a user-mediated file hand-off. Do not expose an unauthenticated Android service to the public internet.

## Important limitation

A hosted ChatGPT integration cannot automatically reach a phone's localhost or private Wi-Fi address. A device-side component, secure relay/tunnel, or manual file import is required. The simplest reliable first milestone is file-based hand-off.

## Security rules

- Treat all archive contents and imported JSON as untrusted.
- Reject absolute paths, parent-directory traversal and suspicious ZIP entries.
- Never execute code from an animation project.
- Do not upload project assets anywhere without the user's explicit choice.
- Do not store GitHub tokens, tunnel credentials or API keys in this repository.
- Never silently overwrite an existing project.
