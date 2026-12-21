# KinetiFrame ChatGPT Bridge

An open-source, Android-first companion project to help ChatGPT prepare assets for KinetiFrame.

**Status: Bridge v1 file hand-off implemented; phone import and test execution still need verification.** This is not a live ChatGPT-to-Android connection.

## Goal

ChatGPT helps plan scenes and prepare original artwork/assets. This bridge packages and validates those assets. KinetiFrame remains the animation editor and renderer; audio can be added later in a separate video editor.

## Why a bridge is needed

KinetiFrame is offline-first and stores projects on the Android device. A GitHub connection alone cannot control the app on a phone. The first integration therefore uses explicit file hand-off. A direct connection would need a separately installed device-side component and authenticated transport.

## What's in this repository

- `bridge/kframe_inspect.py`: read-only structural inspector for a `.kframe` ZIP archive.
- `bridge/kpack_builder.py`: builds a KinetiFrame `.kpack` stamp pack from square PNG artwork.
- `bridge/kpack_validator.py`: read-only validation of a `.kpack` archive before import.
- `tests/`: unit tests for archive inspection, pack creation and pack validation.
- `docs/CONNECTION_PLAN.md`: staged integration architecture and constraints.
- `docs/KFRAME_FORMAT_NOTES.md`: confirmed details about native project archives.
- `docs/KPACK_WORKFLOW.md`: build and import workflow.
- `docs/KPACK_VALIDATION.md`: validator behavior and limits.
- `docs/KPACK_UPSTREAM_COMPATIBILITY.md`: compatibility notes checked against upstream source.

## Quick start

Requires Python 3.10+; no third-party packages are needed.

Inspect a project archive:

```bash
python bridge/kframe_inspect.py path/to/project.kframe
```

Build a reusable stamp pack from 512 × 512 PNGs:

```bash
python bridge/kpack_builder.py pose_idle.png pose_run.png pose_guard.png \
  --name "Naruto poses" --canvas 512 --output Naruto-poses.kpack
```

Validate it before importing:

```bash
python bridge/kpack_validator.py Naruto-poses.kpack
```

Run tests locally:

```bash
python -m unittest discover -s tests -v
```

The builder refuses to overwrite an existing output unless `--force` is explicitly supplied. The validator never extracts or modifies the archive.

## Current scope

- Android / 2D workflow only.
- Free and open-source components where practical.
- No 3D pipeline or audio generation.
- No direct remote control of the phone.
- No automatic overwrite of a user's project.
- No upload of project assets unless the user explicitly chooses to share them.

## Next milestones

1. Generate consistent transparent character poses.
2. Build and validate Naruto and Itachi stamp packs.
3. Import a test pack in the real Android app and confirm the exact UI flow.
4. Verify native `.kframe` generation only against a user-exported fixture and complete schema tests.
5. Explore a secure ChatGPT tool interface and optional Android companion.

## Upstream project

[KinetiFrame](https://github.com/DonnC/kinetiframe) is a separate project by its original maintainers. This repository is an independent companion effort and does not imply endorsement or an official integration.

## License

Apache-2.0. See [LICENSE](LICENSE).
