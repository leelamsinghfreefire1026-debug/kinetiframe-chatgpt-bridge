# Android phone quick-start

This guide is for using the bridge with the KinetiFrame Android app. It avoids command-line steps.

## What the bridge can hand to KinetiFrame today

The current bridge prepares and validates `.kpack` stamp packs. A stamp pack is a reusable collection of drawings. It is not a full animation timeline and it does not make the character move automatically.

KinetiFrame's Library supports reusable packs, and the app can import and share `.kpack` files. The app works offline; it does not have a cloud account or a remote-control API.

## Phone import flow

1. Obtain a `.kpack` file created by this bridge. Do not rename it to `.kframe`.
2. Save the file somewhere easy to find on the phone, such as Downloads.
3. Open KinetiFrame and go to its Library.
4. Use the Library's import action to choose the `.kpack` file. The exact menu label can vary by app version.
5. Wait for the import to finish, then check that the new pack appears in the Library.
6. Open a test project, choose the stamp/pack tool, and place one drawing on a spare frame.
7. Preview the frame. If it looks correct, the pack is ready to reuse.

## Keep your work safe

- Test in a new empty project or a duplicate; don't experiment on your main animation.
- Import a copy of the pack and keep the original file in Downloads.
- Never delete the original project to troubleshoot an import.
- If the pack does not appear, stop and share a screenshot of the Library screen and the import message. Do not repeatedly import the same file.

## What to send back for the next bridge step

The most useful verification is:
- a screenshot showing the imported pack in the Library; and
- if possible, a screenshot of one stamp placed on a spare frame.

Do not share private project content or account credentials.

## Current limitations

The bridge cannot open KinetiFrame on the phone, tap its controls, or read its private app storage from this chat. The import is user-initiated. A direct connection would require a separate Android-side component and secure, explicit pairing; it is not implemented yet.
