# Validate a KinetiFrame stamp pack

Use the read-only validator before importing a `.kpack` received from another source:

    python bridge/kpack_validator.py Naruto-poses.kpack

It checks the ZIP structure without extracting files, validates the manifest against the current KinetiFrame pack model, rejects unsafe paths and unlisted archive entries, enforces size limits, and verifies PNG chunk CRCs and canvas dimensions.

A successful result means the package passed these structural checks. It does not guarantee that every visual is useful as an animation pose or that a future KinetiFrame version will never change its import behavior. The safest final check is importing a copy through KinetiFrame's own Library import flow.
