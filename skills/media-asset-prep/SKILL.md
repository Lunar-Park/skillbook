---
name: media-asset-prep
description: "Source licensed media (CC0, CC-BY, MIT, OFL, stock) with attribution logs, and prep assets locally via FFmpeg/ImageMagick (normalization, cutouts, color recovery, EBU R128, ducking). Not for music prompts (music-prompting), motion code (web-motion-video), or narrative scripting."
metadata:
  category: video
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Media Asset Prep

Source images, video, audio, icons, and fonts under verifiable licenses, log attribution before ingestion, and normalize raw media locally with open command-line tools so downstream edits render predictably.

## Scope and Routing

Use this skill for license verification, attribution ledgers, resolution/frame-rate conforming, background cutouts, flat or dark footage recovery, loudness normalization, and voiceover-over-music ducking. Route music-generation prompts to `music-prompting` and browser motion code to `web-motion-video`; keep editorial storyboarding separate.

## Decision Workflow

1. **Clear rights before downloading or integrating.** Verify the exact license version and permitted use on the canonical source page — never trust search-result snippets or unverified reposts.
   - **Direct use:** `CC0`, `Unlicense`, or cleared royalty-free stock matching the distribution scope.
   - **Attribution required:** `CC-BY`, `MIT`, `ISC`, `Apache-2.0`, and `SIL OFL` (respect reserved font names and bundling rules).
   - **Block or escalate:** `CC-BY-NC` (for commercial work), `CC-BY-ND` (when cropping, compositing, or looping), `CC-BY-SA` (incompatible copyleft), editorial-only stock, or unreleased recognizable faces and trademarks.
   - Record every accepted asset immediately in `assets-manifest.json` and `CREDITS.md` (title, author, canonical URL, license SPDX/terms, retrieval date, local path). Consult [Licensing and Sourcing Reference](references/licensing-and-sourcing.md).
2. **Keep originals immutable and inspect before processing.** Store untouched downloads in `raw/` and write normalized outputs to `prepped/`. Always inspect first with `ffprobe` or `magick identify` to read true dimensions, sample aspect ratio, constant vs variable frame rate (CFR/VFR), color range/primaries, sample rate, and loudness instead of guessing.
3. **Apply only the targeted local prep passes required:**
   - **Conform video geometry and timing:** scale/crop cleanly to target dimensions, enforce `setsar=1`, convert phone VFR clips to CFR, and tag BT.709 `yuv420p` delivery streams.
   - **Isolate cutouts cleanly:** key uniform backgrounds or clean alpha edges with ImageMagick or FFmpeg, defringe spill, and inspect against both light and dark checkerboards.
   - **Recover flat, dark, or dull footage:** measure luminance histograms and full/limited range flags before adjusting black/white points, midtone gamma, saturation, or white balance.
   - **Normalize audio and carve speech space:** run two-pass EBU R128 (`loudnorm`) to target LUFS and true peak (`-1.0` to `-1.5 dBTP`), then apply sidechain ducking on music beds under dialogue.
   Consult [Asset Prep and Grading Reference](references/prep-and-grading.md) for commands and target specifications.

## Verification Gate

Before handing assets downstream, prove every claim against the output files:
- Every used asset appears in the attribution manifest with zero unresolved license restrictions.
- `ffprobe` confirms target resolution, SAR `1:1`, CFR (`r_frame_rate == avg_frame_rate`), and expected color/audio stream parameters.
- Before/after comparison stills confirm recovered contrast without clipped highlights or haloed cutout edges.
- A final loudness measurement pass confirms target integrated LUFS and true peak with zero clipping.
