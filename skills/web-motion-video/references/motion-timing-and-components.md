# Motion Timing and Components Reference

Design browser motion scenes so any frame index `f` renders identically whether played sequentially, scrubbed interactively, or sharded across parallel workers.

## 1. Deterministic Clock and Timeline Primitives

Derive every visual property from integer frame index `f` and constant `fps`:

```js
export const clamp01 = (v) => Math.max(0, Math.min(1, v));

export function localProgress(frame, startFrame, durationFrames) {
  if (durationFrames <= 0) return frame >= startFrame ? 1 : 0;
  return clamp01((frame - startFrame) / durationFrames);
}

export function remap(value, inMin, inMax, outMin, outMax) {
  const p = clamp01((value - inMin) / (inMax - inMin));
  return outMin + p * (outMax - outMin);
}

// Deterministic seeded PRNG (Mulberry32) for grain, particles, or jitter
export function mulberry32(seed) {
  let a = seed >>> 0;
  return function next() {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
```

### Rules That Keep `f -> pixels` Pure
- Never mutate cumulative physics velocity across frames (`x += vx * dt`); evaluate analytical formulas directly as a function of `t`.
- If using CSS custom properties or Web Animations API (`element.animate(...)`), pause every animation immediately (`anim.pause()`) and set `anim.currentTime = localSeconds * 1000` inside `window.__renderFrame(f)`.
- Never rely on live network requests during frame rendering; bundle fonts, SVGs, data JSON, and images locally.

## 2. Easing, Choreography, and Motion Grammar

Choose motion curves by physical intent rather than arbitrary easing presets:

| Motion Event | Recommended Curve | Typical Duration (30/60 fps) | Analytical Formula (`p` in `[0, 1]`) |
| :--- | :--- | :--- | :--- |
| Element entrance / reveal | Ease-out cubic or expo | `350–550 ms` | `1 - Math.pow(1 - p, 3)` |
| Layout / camera shift | Ease-in-out cubic | `450–700 ms` | `p < 0.5 ? 4*p*p*p : 1 - Math.pow(-2*p + 2, 3) / 2` |
| Element exit | Ease-in quad/cubic | `220–350 ms` | `p * p * p` |
| Crisp mechanical settle | Analytical critically damped spring | `400–650 ms` | `1 - (1 + omega * t) * Math.exp(-omega * t)` |
| Continuous pan / progress bar | Linear | Scene length | `p` |

### Timing Heuristics
- **Stagger intervals:** `40–80 ms` between sibling items (e.g., list rows or words in a title) reads as coordinated choreography; above `150 ms` feels sluggish.
- **Reading hold time:** budget at least `0.30 s` per word plus `0.6 s` settle buffer for on-screen headlines and callouts.
- **Avoid layout thrashing:** animate `transform` (`translate3d`, `scale`, `rotate`), `opacity`, `clip-path`, SVG `stroke-dashoffset`, or Canvas coordinates — never `width`, `top`, `left`, or `font-size`.

## 3. Resolution Presets and Safe Zones

| Aspect | Resolution | Title-Safe Inner Box | Platform UI Hazards |
| :--- | :--- | :--- | :--- |
| 16:9 Landscape | `1920x1080` (or `3840x2160`) | `96 px` horizontal, `60 px` vertical margin | Player scrub bar along bottom `10%` |
| 9:16 Vertical | `1080x1920` | `80 px` left, `180 px` right, `220 px` top, `360 px` bottom | Social icons occupy bottom-right rail; captions and metadata cover lower `20%` |
| 1:1 Square | `1080x1080` | `72 px` all sides | Keep key visual focal point centered |

Build an optional `debugSafeZones` toggle in your root scene to overlay margin guides during design review, then disable it for final renders.

## 4. Composable Motion Component Contracts

Keep every component stateless with a clear contract: `(containerOrCtx, localFrame, fps, props) -> void`. Compose scenes from declarative timelines:

```js
export const timeline = {
  fps: 30,
  width: 1920,
  height: 1080,
  totalFrames: 360,
  scenes: [
    { id: "intro", component: "TitleCard", start: 0, duration: 90, props: { title: "Latency Under Load", kicker: "Benchmarks" } },
    { id: "chart", component: "MetricBarChart", start: 80, duration: 190, props: { series: [/* ... */] } },
    { id: "outro", component: "EndSlate", start: 260, duration: 100, props: { headline: "Read the full report" } }
  ]
};
```

### Core Component Patterns

1. **Title Cards:** wrap each headline line in an `overflow: hidden` mask box and translate text from `translateY(110%)` to `translateY(0%)` with ease-out cubic while expanding an accent hairline rule (`scaleX(0 -> 1)` from `transform-origin: left`).
2. **Kinetic Typography:** pre-split headlines into `inline-block` word or character spans at mount time (never mid-render) so line breaks stay frozen across frames; animate `transform` and `opacity` per token with deterministic stagger.
3. **Word-Timed Captions:** accept a word timestamp array `[{ startSec, endSec, text }]`, group into fixed 1–2 line blocks (`maxChars ~ 32–40` for 16:9, `22–28` for 9:16), lock `line-height` and block height to avoid vertical bounce, and highlight active words with color/pill scale.
4. **Transitions:** overlap adjacent scenes by `10–18 frames` and drive a single normalized progress `p`:
   - *Directional wipe:* animate `clip-path: inset(0 (1-p)*100% 0 0)`.
   - *Cross-dissolve:* fade outgoing opacity `1 -> 0` while incoming holds or fades `0 -> 1`.
   - *Motion-matched push:* shift both scenes along the same axis with ease-in-out cubic so visual momentum bridges the cut.
5. **Animated Data Charts (SVG / Canvas):**
   - Animate line paths via `stroke-dasharray: pathLength` and `stroke-dashoffset: pathLength * (1 - easedP)`.
   - Always apply `font-variant-numeric: tabular-nums` on ticking numbers and axis labels so digits never jitter horizontally while counting up.
   - Stage visual hierarchy in order: grid/axes (`0.0–0.2`), data bars/lines (`0.15–0.75`), peak callout annotation (`0.7–1.0`).
6. **Overlays and Editorial Details:** render subtle film grain or grid textures from a pre-generated seamless pattern tile (shifted deterministically by seeded offsets per frame) rather than expensive per-pixel random loops on every frame.

## 5. Synchronizing Embedded Video Inside HTML Scenes

Never leave an HTML `<video>` playing freely with `autoplay` during headless frame capture — wall-clock playback drifts immediately relative to capture speed.

- **Preferred for frame-exact compositing:** pre-extract short embedded clips into numbered PNG/JPEG frames (or Canvas bitmaps) matching the master `fps`, and index directly by `frameIndex`.
- **When seeking `<video>` directly:** keep `video.pause()`, set `video.currentTime = targetSec` inside `__renderFrame(f)`, and await the `seeked` event (plus `requestVideoFrameCallback` if available) before returning control to the capture loop. Always encode source clips with frequent keyframes (`-g 1` / all-intra ProRes or `-g 15` H.264) so random seeks stay fast and exact.
