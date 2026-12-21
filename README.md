# KinetiFrame ChatGPT Bridge

An open-source, Android-first project to make KinetiFrame animation projects easier to create and manage with ChatGPT.

**Current status: Bridge v1 — safe stamp-pack hand-off implemented.** This is not yet a live ChatGPT-to-Android connection.

## Goal

Build a workflow in which ChatGPT can help plan scenes, generate original character artwork and frame assets, prepare reusable animation assets, and hand those assets to KinetiFrame. KinetiFrame remains the animation editor and renderer; CapCut can be used later for final audio and editing.

## Why a bridge is needed

KinetiFrame is an offline-first Android application. Its projects are stored on the device. A GitHub connection alone cannot control the app running on a phone. The first integration therefore uses explicit file hand-off; an optional authenticated device-side companion can be researched later.

## What's in this repository

- `bridge/kframe_inspect.py`: read-only structural inspector for a `.kframe` ZIP archive.
- `bridge/kpack_builder.py`: creates a documented KinetiFrame `.kpack` stamp pack from square PNG artwork.
- `tests/`: tests for archive inspection and stamp-pack creation.
- `docs/CONNECTION_PLAN.md`: staged integration architecture and constraints.
- `docs/KFRAME_FORMAT_NOTES.md`: confirmed details about the native project archive.
- `docs/KPACK_WORKFLOW.md`: how to build and import stamp packs.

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

Run tests:

```bash
python -m unittest discover -s tests -v
```

The stamp-pack builder does not modify a source image or an existing project. It refuses to overwrite an existing output unless `--force` is explicitly supplied.

## Current scope

- Android / 2D workflow only.
- Free and open-source components where practical.
- No 3D pipeline.
- No audio generation; audio can be added later in a video editor.
- No direct remote control of the phone.
- Never overwrite a user's existing project automatically.

## Next milestones

1. Generate consistent transparent character poses.
2. Build and test Naruto and Itachi stamp packs in the real Android app.
3. Verify the exact project schema against a user-exported sample before attempting native `.kframe` generation.
4. Explore a secure ChatGPT tool interface and optional device companion.

## Upstream project

[KinetiFrame](https://github.com/DonnC/kinetiframe) is a separate project by its original maintainers. This repository is an independent companion effort and does not imply endorsement or an official integration.

## License

Apache-2.0. See [LICENSE](LICENSE).
