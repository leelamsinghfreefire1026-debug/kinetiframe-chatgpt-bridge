# KinetiFrame stamp-pack hand-off (bridge v1)

This is the first usable hand-off in the ChatGPT bridge. It creates a native KinetiFrame
**.kpack stamp pack** from a set of square PNG drawings. The user imports that pack through
KinetiFrame's Library and can reuse its drawings on animation frames.

It does **not** create a .kframe project, animate drawings automatically, or remotely control
the Android app.

## Why this first

KinetiFrame's published file-format guide documents .kpack precisely enough to build safely:
a ZIP with meta.json and flat frame_NNN.png files. The .kframe project format has deeper
nested models and dependencies, so writing it by guesswork would risk corrupting a project.

## Artwork requirements

- PNG format.
- Every image must be exactly 512 × 512 pixels by default (or match the chosen --canvas size).
- Use transparent backgrounds for character cutouts.
- One drawing/pose/expression per image.
- Filenames become stamp names; names are made unique and limited to 40 characters.
- Maximum 200 images, 25 MiB per image, 500 MiB total.

The builder checks the PNG signature and dimensions. It does not decode or redraw pixels.

## Build

    python bridge/kpack_builder.py pose_idle.png pose_run.png pose_guard.png \
      --name "Naruto poses" --canvas 512 --output Naruto-poses.kpack

If you intentionally want to replace an existing output file, add --force.

## Import into KinetiFrame

1. Transfer the .kpack file to the Android device.
2. In KinetiFrame, open the Library and use its import/share action to import the stamp pack.
3. Open a project, choose the stamp/library tool, and place the drawings on frames.
4. Keep your original project untouched until the imported pack is confirmed to work.

Exact button labels can change between app versions. If the app presents a confirmation or import
preview, inspect it before accepting.

## What's next

1. Generate consistent transparent character poses as square PNGs.
2. Build a Naruto pose pack and an Itachi pose pack.
3. Verify import on a real phone and adjust any metadata the app requires.
4. Research the complete .kframe schema and add a converter only with a real exported fixture and compatibility tests.
5. Consider a ChatGPT app/tool interface after the file hand-off is proven.

## Security and project safety

The pack builder creates a new output file and refuses to overwrite it by default. It does not
read or modify KinetiFrame's private app storage, upload user artwork, or execute archive content.
