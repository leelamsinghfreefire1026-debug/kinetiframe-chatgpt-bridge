# KinetiFrame ChatGPT Bridge

An Android-first companion project for preparing reusable 2D artwork assets for KinetiFrame.

**Status:** a browser-based \`.kpack\` builder has been added to the repository. It has not yet been deployed as a hosted website or verified in KinetiFrame on a phone. This is not a live ChatGPT-to-Android connection.

## What's included

- \`tools/kpack-phone-builder.html\`: phone-friendly browser tool. Select square PNGs, name the drawings, and create a KinetiFrame stamp pack locally in the browser.
- \`bridge/kpack_builder.py\`: command-line \`.kpack\` builder.
- \`bridge/kpack_validator.py\`: read-only \`.kpack\` validator.
- \`bridge/kframe_inspect.py\`: read-only \`.kframe\` archive inspector.
- \`tests/\`: unit tests for the Python utilities.
- \`docs/ANDROID_PHONE_QUICKSTART.md\`: phone-first import guide.
- \`docs/KPACK_WORKFLOW.md\`: stamp-pack workflow.
- \`docs/CONNECTION_PLAN.md\`: staged integration plan and limitations.

## Phone pack-builder requirements

- One to 200 PNG images, each exactly 512 × 512 pixels.
- Transparent backgrounds are recommended for character cutouts.
- Each file becomes one reusable stamp drawing; filenames provide default drawing names.
- The page checks PNG decoding and dimensions in the browser and creates a ZIP download.
- The selected artwork is processed locally by the page; it is not uploaded to a server.

**Open the phone builder:** https://raw.githack.com/leelamsinghfreefire1026-debug/kinetiframe-chatgpt-bridge/main/tools/kpack-phone-builder.html

This uses a third-party static-file proxy to render the public HTML file in your browser. It may show a confirmation page before opening the HTML. The builder processes selected artwork in the browser and does not upload it. If the link is unavailable, download `tools/kpack-phone-builder.html` from this repository and open it locally in a browser that supports local HTML files.

After download, import the \`.kpack\` through KinetiFrame's Library. Test with a duplicate or empty project first. Exact menu labels can vary by app version.

## Command-line workflow

Requires Python 3.10+ and no third-party Python packages.

Build a pack:

\`\`\`bash
python bridge/kpack_builder.py pose_idle.png pose_run.png pose_guard.png \
  --name "Character poses" --canvas 512 --output character-poses.kpack
\`\`\`

Validate it:

\`\`\`bash
python bridge/kpack_validator.py character-poses.kpack
\`\`\`

Inspect a native project archive:

\`\`\`bash
python bridge/kframe_inspect.py path/to/project.kframe
\`\`\`

Run the Python tests:

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

**Testing status:** the Python tests and browser ZIP generation have not yet been run in this workflow. Do not treat a generated pack as confirmed until it imports successfully in KinetiFrame.

## Scope and safety

- 2D only for now; no 3D or audio pipeline.
- The \`.kpack\` is a reusable Library stamp pack, not a native animated \`.kframe\` project.
- No remote access to KinetiFrame's private Android storage.
- No automatic edits or overwrites of existing animation projects.
- A direct ChatGPT/app connection would require a separate Android-side integration and is not implemented.

## Next milestones

1. Make the phone builder easy to open, ideally through a static hosted page.
2. Prepare consistent original character pose artwork.
3. Build a \`.kpack\` and verify import on the actual Android app.
4. Run the Python test suite and fix any failures.
5. Only then evaluate a secure ChatGPT tool interface or Android companion.

## Upstream

[KinetiFrame](https://github.com/DonnC/kinetiframe) is a separate open-source project. This companion repository is independent and is not an official integration.

## License

Apache-2.0. See [LICENSE](LICENSE).
