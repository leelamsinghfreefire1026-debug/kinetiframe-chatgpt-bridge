# KinetiFrame ChatGPT Bridge

An open-source, Android-first companion project to help ChatGPT prepare assets for KinetiFrame.

**Status: Browser-based .kpack creation tool added; phone import and end-to-end verification are still pending.** This is not a live ChatGPT-to-Android connection.

## Goal

ChatGPT helps plan scenes and prepare original artwork/assets. This bridge packages and validates those assets. KinetiFrame remains the animation editor and renderer; audio can be added later in a separate video editor.

## What's in this repository

- `tools/pack-maker.html`: phone-friendly browser tool that fits selected PNGs into transparent 512 × 512 squares and creates a .kpack locally in the browser.
- `bridge/kframe_inspect.py`: read-only structural inspector for a .kframe ZIP archive.
- `bridge/kpack_builder.py`: command-line builder for KinetiFrame .kpack stamp packs.
- `bridge/kpack_validator.py`: read-only validation of a .kpack archive before import.
- `tests/`: unit tests for archive inspection, pack creation and pack validation.
- `docs/ANDROID_PHONE_QUICKSTART.md`: phone-first import instructions.
- `docs/CONNECTION_PLAN.md`: staged integration architecture and constraints.
- `docs/KFRAME_FORMAT_NOTES.md`: confirmed details about native project archives.
- `docs/KPACK_WORKFLOW.md`: build and import workflow.
- `docs/KPACK_VALIDATION.md`: validator behavior and limits.
- `docs/KPACK_UPSTREAM_COMPATIBILITY.md`: compatibility notes checked against upstream source.

## Phone workflow

1. Open `tools/pack-maker.html` in a browser that can run local HTML files (the JSZip library is loaded from a CDN, so internet is needed while creating the pack).
2. Choose one or more PNG drawings. The page processes them locally in the browser; it does not upload the images.
3. Give the pack a name and tap **Create .kpack**.
4. Find the downloaded .kpack in Downloads and import it through KinetiFrame's Library.
5. Test with a duplicate or empty project first. Do not overwrite your original work.

The page is committed as source code; this repository has not yet been configured to host it as a public web app. If opening a local HTML file is inconvenient on Android, a GitHub Pages deployment is a separate next step.

## Desktop / command-line quick start

Requires Python 3.10+; no third-party Python packages are needed.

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

The builder refuses to overwrite an existing output unless `--force` is explicitly supplied. The validator never extracts or modifies the archive. Tests have not yet been run in this workflow.

## Current scope

- Android / 2D workflow only.
- Free and open-source components where practical.
- No 3D pipeline or audio generation.
- No direct remote control of the phone.
- No automatic overwrite of a user's project.
- No upload of project assets by the browser pack maker.

## Next milestones

1. Make the browser pack maker easy to open on Android (GitHub Pages or another static host).
2. Create consistent original Naruto and Itachi pose artwork.
3. Build a pack and verify its import in the real Android app.
4. Run the Python unit tests and fix any failures.
5. Explore a secure ChatGPT tool interface and optional Android companion.

## Upstream project

[KinetiFrame](https://github.com/DonnC/kinetiframe) is a separate project by its original maintainers. This repository is an independent companion effort and does not imply endorsement or an official integration.

## License

Apache-2.0. See [LICENSE](LICENSE).
