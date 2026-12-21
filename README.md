# KinetiFrame ChatGPT Bridge

An open-source, Android-first project to make KinetiFrame animation projects easier to create and manage with ChatGPT.

**Current status: Phase 0 — repository scaffold and safe project inspection.** This is not yet a live ChatGPT-to-Android connection.

## Goal

Build a workflow in which ChatGPT can help plan scenes, generate original character artwork and frame assets, prepare editable animation-project data, and hand that data to KinetiFrame. KinetiFrame remains the animation editor and renderer; CapCut can be used later for final audio and editing.

## Why a bridge is needed

KinetiFrame is an offline-first Android application. Its projects are stored on the device. A GitHub connection alone cannot control the app running on a phone. A real integration will need an explicit import/export hand-off first, and only later an optional authenticated device-side companion.

## What is in this repository

- `bridge/kframe_inspect.py`: read-only inspector for a `.kframe` ZIP archive.
- `tests/`: tests for archive validation and safe path handling.
- `docs/CONNECTION_PLAN.md`: staged integration architecture and constraints.
- `docs/KFRAME_FORMAT_NOTES.md`: confirmed details from KinetiFrame's published Kotlin models and format documentation.

## Quick start

Requires Python 3.10+; no third-party packages are needed.

```bash
python bridge/kframe_inspect.py path/to/project.kframe
python -m unittest discover -s tests -v
```

The inspector lists archive entries and reports whether the expected project metadata files are present. It does not modify the archive, render animation, or claim that a project is fully valid according to KinetiFrame's internal Kotlin models.

## Current scope

- Android / 2D workflow only.
- Free and open-source components where practical.
- No 3D pipeline.
- No audio generation; audio can be added later in a video editor.
- Never overwrite a user's existing project automatically.

## Upstream project

[KinetiFrame](https://github.com/DonnC/kinetiframe) is a separate project by its original maintainers. This repository is an independent companion effort and does not imply endorsement or an official integration.

## License

Apache-2.0. See [LICENSE](LICENSE).
