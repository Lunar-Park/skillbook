---
name: web-motion-video
description: "Build deterministic HTML/CSS/SVG/Canvas motion graphics (t -> state), reusable video components, and frame-accurate headless renders with FFmpeg encode and QA. Not for editorial scripts, asset licensing/prep (media-asset-prep), interactive 3D WebGL viewers, or music prompts (music-prompting)."
metadata:
  category: video
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Web Motion Video

Build frame-accurate motion graphics in HTML, CSS, SVG, and 2D Canvas by modeling every frame as a pure function of time (`t -> state`), composing reusable visual modules, and rendering deterministically through a headless browser into verified FFmpeg deliverables.

## Scope and Routing

Use this skill for deterministic browser-rendered video graphics, motion component libraries, headless frame stepping, video encoding, and render QA. Route media rights and color/audio prep to `media-asset-prep` and soundtrack prompt authoring to `music-prompting`; keep editorial scripting and interactive 3D WebGL viewers separate.

## Decision Workflow

1. **Enforce the determinism contract (`frame -> t -> state`).** Never drive renderable animation from `Date.now()`, `performance.now()`, unseeded `Math.random()`, CSS wall-clock transitions, or free-running `requestAnimationFrame` loops. Compute `t = frameIndex / fps` from an explicit integer frame counter exposed to the renderer (for example `window.__renderFrame(frameIndex)`), use seeded PRNGs for procedural detail, and pause any Web Animations API tracks while setting `currentTime` explicitly.
2. **Separate timeline composition from reusable components.** Keep global canvas dimensions, `fps`, design tokens, safe margins, and scene start/duration frame ranges in a central timeline spec. Build stateless, locally timed modules (`localProgress` clamped to `[0, 1]`) for title cards, kinetic typography, word-timed captions, transitions, animated data charts, and lower-third overlays. Use eased transforms and opacity over layout-thrashing properties, and pre-measure text bounds to prevent reflow jitter. Consult [Motion Timing and Components Reference](references/motion-timing-and-components.md).
3. **Run a strict preloaded, frame-stepped render pipeline.** Before frame `0`, await `document.fonts.ready`, image `decode()`, and any embedded media seek state on a locked viewport and `deviceScaleFactor`. Step sequentially (or shard cleanly across pure frame ranges), flush layout/paint per frame, and pipe lossless PNG frames directly to FFmpeg for delivery H.264 (`yuv420p`, BT.709, `+faststart`) or editorial ProRes (`422 HQ` or `4444` alpha). Mux prepped audio against exact frame-derived duration. Consult [Render Workflow and QA Reference](references/render-workflow-and-qa.md).

## Verification Gate

Never treat a zero exit status as a finished render. Before signing off:
- Generate and visually inspect a keyframe contact sheet covering scene entries, title holds, chart peaks, transitions, and final frames for font fallback, clipping, overlap, safe-area violations, or stale frames.
- Run `ffprobe` to verify exact resolution, constant frame rate (`r_frame_rate == avg_frame_rate`), duration within one frame, pixel format, color tags, and audio streams.
- Spot-check A/V sync against at least two timed caption highlights or beat cues.
