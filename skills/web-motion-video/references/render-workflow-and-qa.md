# Render Workflow and QA Reference

Turn a deterministic HTML/CSS/SVG/Canvas scene into a frame-accurate video file using a headless Chromium capture loop and FFmpeg, then verify both pixel output and stream metadata before delivery.

## 1. Pre-Render Readiness Checklist

Before capturing frame `0`, lock the runtime environment so two renders on different machines produce matching frames:

1. **Serve assets over local HTTP (`127.0.0.1`)**, not `file://`, to avoid CORS failures on `<canvas>` reads, Web Fonts, ES modules, and SVG external references.
2. **Lock viewport and scale:** set exact viewport dimensions (`width`, `height`), explicit `deviceScaleFactor: 1` (or `2` intentionally if downscaling), `overflow: hidden` on `html, body`, zero scrollbars, and `prefers-reduced-motion: no-preference`.
3. **Await all async assets once on boot:**
   ```js
   window.__prepareRender = async () => {
     await document.fonts.ready;
     const imgs = Array.from(document.images);
     await Promise.all(imgs.map((img) => img.decode().catch(() => {})));
   };
   ```
4. **Disable nondeterministic browser chrome:** hide text carets, disable CSS animations/transitions (`transition: none !important`), and freeze any blinking cursors to the frame clock.

## 2. Frame-Stepping Capture Loop Architecture

Stream lossless PNG screenshots directly into FFmpeg over `stdin` (`image2pipe`) to avoid writing thousands of temporary image files to disk, or write numbered PNGs (`frame_%06d.png`) when debugging or sharding across workers.

### Minimal Headless Capture Contract (Playwright / Puppeteer Pattern)
```js
import { spawn } from "node:child_process";

// 1. Launch headless Chromium, open http://127.0.0.1:<port>/scene.html
// 2. Call await page.evaluate(() => window.__prepareRender());
// 3. Start FFmpeg reading PNG frames from stdin:
const ffmpeg = spawn("ffmpeg", [
  "-y",
  "-f", "image2pipe",
  "-vcodec", "png",
  "-framerate", String(fps),
  "-i", "-",
  "-c:v", "libx264",
  "-crf", "18",
  "-preset", "medium",
  "-pix_fmt", "yuv420p",
  "-color_primaries", "bt709",
  "-color_trc", "bt709",
  "-colorspace", "bt709",
  "-movflags", "+faststart",
  "out/video-silent.mp4"
]);

for (let f = 0; f < totalFrames; f++) {
  await page.evaluate(async (frameIndex) => {
    await window.__renderFrame(frameIndex);
    // Double-rAF guarantees layout + paint commit before capture
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
  }, f);

  const pngBuffer = await page.screenshot({ type: "png", omitBackground: false });
  if (!ffmpeg.stdin.write(pngBuffer)) {
    await new Promise((resolve) => ffmpeg.stdin.once("drain", resolve));
  }
}

ffmpeg.stdin.end();
await new Promise((resolve, reject) => {
  ffmpeg.on("close", (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
});
```

Set `omitBackground: true` only when capturing transparent overlays for ProRes 4444 alpha masters.

## 3. Parallel Frame Sharding

Because `window.__renderFrame(f)` is a pure function of `f`, long renders can shard cleanly across `N` browser workers (`worker k` renders `[start_k .. end_k]` to `frames/frame_%06d.png`), then encode sequentially:

```bash
ffmpeg -y -framerate 30 -start_number 0 -i frames/frame_%06d.png \
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -movflags +faststart out/video-silent.mp4
```

Verify seam frames (`end_k` and `start_{k+1}`) whenever sharding to prove zero state leakage across worker boundaries.

## 4. Production FFmpeg Encoding Presets

### Web / Social Delivery H.264 MP4 (With Prepared Audio)
Explicitly clamp duration to the exact frame-derived video length (`totalFrames / fps`) so mismatched audio tails never freeze the last frame or cut the outro early:
```bash
ffmpeg -y -i out/video-silent.mp4 -i prepped/final-mix.wav \
  -map 0:v:0 -map 1:a:0 \
  -c:v copy \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -af "apad" -shortest \
  -movflags +faststart \
  out/final-delivery.mp4
```

### Editorial Intermediate (ProRes 422 HQ)
Use when handing off to a non-linear editor for further color or compositing:
```bash
ffmpeg -y -framerate 30 -i frames/frame_%06d.png \
  -c:v prores_ks -profile:v 3 -vendor apl0 -pix_fmt yuv422p10le \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  out/master-prores422hq.mov
```

### Transparent Motion Overlay Master (ProRes 4444 Alpha)
Capture with `omitBackground: true` and `background: transparent` on `html, body`:
```bash
ffmpeg -y -framerate 30 -i frames/frame_%06d.png \
  -c:v prores_ks -profile:v 4 -vendor apl0 -pix_fmt yuva444p10le \
  out/overlay-alpha-prores4444.mov
```

## 5. Visual Contact Sheet and Automated QA

### Generate a Keyframe Contact Sheet
Sample evenly across the render (plus explicit scene boundaries if needed) to inspect layout, typography, contrast, and motion progression in one glance:
```bash
# Example for a 360-frame (12s @ 30fps) video: sample every 30th frame into a 4x3 grid
ffmpeg -y -i out/final-delivery.mp4 \
  -vf "select='not(mod(n,30))',scale=480:-2,drawtext=text='f=%{n} t=%{pts\:hms}':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.65,tile=4x3:padding=8:margin=8:color=0x181818" \
  -vsync vfr -frames:v 1 \
  out/qa-contact-sheet.png
```
Also render dedicated single frames at exact transition midpoints (`sceneStart + 5`), headline peaks, and `totalFrames - 1` to confirm crisp settling.

### Verify Stream Metadata (`ffprobe`)
```bash
ffprobe -v error -show_format -show_streams -print_format json out/final-delivery.mp4
```
Confirm all assertions pass:
- Video stream `width` and `height` match spec exactly.
- `r_frame_rate` equals `avg_frame_rate` (true CFR, no drift).
- `pix_fmt` is `yuv420p` (for broad H.264 playback) and color tags are `bt709`.
- `nb_frames` equals `totalFrames`, and audio/video durations match within one frame (`1 / fps`).

### Verify A/V Sync
Pick at least two known audio landmarks (for example, the exact timestamp of a spoken keyword highlighted by a caption or a musical downbeat cue), extract the exact frame at that timestamp (`ffmpeg -ss <timestamp> -i out/final-delivery.mp4 -frames:v 1 out/qa-sync-check.png`), and confirm the visual transition or active caption word aligns to the target frame.

## 6. Common Failure Modes and Fixes

| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| System font flashes on early frames | Screenshot began before webfont finished loading | Await `document.fonts.ready` and verify font family metrics before frame `0` |
| Rendered colors look washed out vs browser preview | Missing Rec.709 color metadata on H.264 encode | Pass `-color_primaries bt709 -color_trc bt709 -colorspace bt709` explicitly |
| Jittery text or trembling SVG charts | Subpixel layout recalculation or non-tabular digits | Animate transforms only; set `font-variant-numeric: tabular-nums` |
| Duplicate or frozen frames mid-transition | Captured before paint commit or heavy Canvas draw completed | Await async draw completion plus double `requestAnimationFrame` before screenshot |
| Embedded `<video>` lags behind graphics | `<video autoplay>` drifted from frame step clock | Pause video, seek `currentTime` per frame, await `seeked`, or pre-extract frames |
| Audio stops early or freezes final frame | Audio length differs from `totalFrames / fps` | Trim/pad audio explicitly (`apad` + `-shortest` or pre-trim to exact duration) |
