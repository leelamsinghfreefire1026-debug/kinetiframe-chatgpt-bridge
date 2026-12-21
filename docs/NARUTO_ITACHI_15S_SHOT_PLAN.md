# Naruto vs Itachi — 15-second 2D shot plan

Status: pre-production plan. No animation render is claimed yet.

## Locked production settings

- Duration: 15 seconds
- Frame rate: 24 fps
- Timeline length: 360 frames (frames 0–359)
- Format: 2D anime-style, landscape 16:9
- Audio: none in this project; add separately in CapCut
- 3D: explicitly out of scope
- Working title: The Silent Clash

## Character continuity locks

### Naruto
- Outfit: orange-and-black battle outfit (user-approved)
- Blonde spiky hair; blue eyes; three whisker marks on each cheek
- Leaf forehead protector
- Keep face shape, hair silhouette, outfit panels and proportions consistent in every shot
- Rasengan is a blue-white energy effect, not a permanent costume or body change

### Itachi
- Black hair, pale complexion, calm expression
- Akatsuki black cloak with red cloud pattern and high collar
- Sharingan eyes only when the shot calls for activation
- Keep cloak cut, cloud placement, hair length and facial proportions consistent

### Global visual rules
- Hand-drawn 2D cel-shaded look; no 3D models or 3D renders
- Dramatic moonlit forest palette, readable silhouettes and clear screen direction
- Naruto starts screen-left; Itachi starts screen-right. Preserve geography unless a deliberate camera cut re-establishes it.
- Non-graphic action: no blood, gore or injury detail.
- Avoid text, logos and watermarks inside artwork.

## Shot-by-shot timing

Frame ranges are zero-based and end-exclusive.

| Shot | Time | Frames | Purpose / action | Camera and effects |
|---|---:|---:|---|---|
| S01 | 0–1s | 0–24 | Establish both fighters in a moonlit forest | Wide; slow push-in; drifting leaves |
| S02 | 1–2s | 24–48 | Naruto focus close-up | Gentle push; eye highlight |
| S03 | 2–3s | 48–72 | Itachi close-up; Sharingan reveal | Slow push; controlled red eye glow |
| S04 | 3–4s | 72–96 | Naruto drops into a ready stance | Low angle; cloth and hair follow-through |
| S05 | 4–5s | 96–120 | Both rush toward center | Lateral tracking; background speed lines |
| S06 | 5–6s | 120–144 | First contact, blocked cleanly | Impact pose; brief white-orange spark burst |
| S07 | 6–8s | 144–192 | Shockwave separates them | Two-beat hold; radial lines; camera shake |
| S08 | 8–9s | 192–216 | Naruto forms a Rasengan | Medium close-up; blue-white energy swirl |
| S09 | 9–10s | 216–240 | Itachi evades with a fast sidestep | Pan; cloak follow-through; afterimage accent |
| S10 | 10–12s | 240–288 | Both prepare and launch their finishing moves | Alternating close-ups, then matched wide |
| S11 | 12–14s | 288–336 | Blue and red energy effects collide | Strong central flash; debris silhouettes; no graphic impact |
| S12 | 14–15s | 336–360 | Dust clears; final Itachi eye close-up | Slow push; end on a clean held frame |

## Animation workload

Do not draw 360 unique images. Build a small set of clean key poses and animate with holds, limited in-betweens, camera moves and effect layers.

Suggested first pass:
- 24–30 key poses across the full sequence
- 2–4 in-betweens for the fast rush and dodge actions
- Separate reusable layers for forest background, characters, speed lines, sparks, dust and energy effects
- Hold important impact poses for readability; avoid constant camera shake

## Asset naming

Use stable names so files can be assembled later:

- `naruto_ref_front.png`
- `naruto_ref_side.png`
- `naruto_ref_expression_01.png`
- `itachi_ref_front.png`
- `itachi_ref_side.png`
- `itachi_ref_expression_01.png`
- `bg_forest_moonlight.png`
- `fx_speedlines_*.png`
- `fx_impact_*.png`
- `fx_rasengan_*.png`
- `fx_dust_*.png`

## Acceptance checks before rendering

1. Naruto's orange-and-black outfit stays consistent in all shots.
2. Itachi's cloak and red cloud pattern remain consistent.
3. Screen direction is readable: Naruto left, Itachi right, until the final close-up.
4. No 3D assets, audio tracks, watermarks or accidental text.
5. A low-resolution animatic is reviewed before any full-resolution render.
6. Native `.kframe` packaging waits until a real exported KinetiFrame sample and full schema validation are available.

## Current blocker for native KinetiFrame project generation

The bridge repository can prepare shot plans and asset manifests, but cannot safely fabricate a native `.kframe` archive from the partial format notes alone. The next compatibility test needs a blank project exported by KinetiFrame and uploaded as a file.
