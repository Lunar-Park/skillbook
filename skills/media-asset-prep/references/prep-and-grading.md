# Asset Prep and Grading Reference

Use these local, offline, deterministic recipes with `ffprobe`, `ffmpeg`, and ImageMagick (`magick`). Never overwrite files in `raw/`; always write outputs into `prepped/` so every transformation stays reproducible.

## 1. Pre-Flight Inspection (Always Run First)

### Inspect Video and Audio Streams
```bash
ffprobe -v error -show_format -show_streams -print_format json raw/input.mp4
```
Check these fields before choosing filters:
- `width`, `height`, `sample_aspect_ratio` (must normalize to `1:1`)
- `r_frame_rate` vs `avg_frame_rate` (mismatch indicates Variable Frame Rate — typical of phone/screen recordings)
- `pix_fmt`, `color_range` (`tv` = limited vs `pc` = full), `color_space`, `color_transfer`, `color_primaries` (detect HLG/PQ HDR or Log profiles before grading)
- `sample_rate` (normalize to `48000` Hz for video), `channels`, `channel_layout`

### Inspect Still Images
```bash
magick identify -verbose raw/graphic.png | grep -E "Format:|Geometry:|Colorspace:|Type:|Alpha:|Profile-icc:"
```

## 2. Resolution, Aspect Ratio, and Frame-Rate Normalization

### Center-Crop Fill (Exact 1920x1080, 30 fps CFR, Rec.709, 48 kHz)
Use when filling a frame cleanly without black bars:
```bash
ffmpeg -i raw/clip.mp4 \
  -vf "fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1,format=yuv420p" \
  -fps_mode cfr \
  -c:v libx264 -crf 18 -preset medium \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -movflags +faststart \
  prepped/clip-1080p30.mp4
```

### Letterbox / Pillarbox Fit (Preserve Entire Frame Without Cropping)
Replace the `scale`/`crop` pair when cropping would cut off UI text or subjects:
```bash
scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1
```

## 3. Background Cutouts and Alpha Hygiene

### Clean Solid-Background Cutout for Stills (ImageMagick)
For product shots, logos, or icons on uniform solid backdrops (adjust `-fuzz` tightly — start at `6%` to avoid chewing into foreground edges):
```bash
magick raw/subject.png \
  -alpha set -fuzz 8% -fill none \
  -draw "color 0,0 floodfill" \
  -channel A -blur 0x0.6 -level 45%,55% +channel \
  -trim +repage \
  PNG32:prepped/subject-cutout.png
```
Always inspect cutouts composited over **both** a dark (`#111111`) and light (`#F4F4F4`) test canvas to catch white/green haloing:
```bash
magick -size 1200x1200 xc:"#111111" prepped/subject-cutout.png -gravity center -composite prepped/qa-cutout-dark.png
magick -size 1200x1200 xc:"#F4F4F4" prepped/subject-cutout.png -gravity center -composite prepped/qa-cutout-light.png
```

### Chroma-Key Video Cutout to Straight-Alpha ProRes 4444 (FFmpeg)
Use `chromakey` (YUV-space, cleaner than RGB `colorkey` on compressed video) plus `despill` to remove green/blue edge bounce:
```bash
ffmpeg -i raw/greenscreen.mp4 \
  -vf "chromakey=0x00b140:0.14:0.08,despill=type=green:mix=0.5:expand=0,format=yuva444p10le" \
  -c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le \
  -c:a copy \
  prepped/subject-alpha.mov
```
Tune `similarity` (`0.08–0.20`) and `blend` (`0.04–0.12`) against a single test frame before encoding the full clip.

## 4. Flat, Dark, and Dull Footage Recovery

Never grade blind. First inspect luminance bounds and color balance on representative frames.

### Step 1: Diagnose Luminance and Color Range
```bash
ffmpeg -i raw/dark-clip.mp4 -vf "signalstats,metadata=print:file=-" -frames:v 5 -f null - 2>&1 | grep -E "YMIN|YAVG|YMAX|SATAVG"
```
- **Check limited vs full range mismatch first:** if shadows hover around `YMIN ~ 32` and highlights cap near `215` with milky blacks, check whether full-range (`pc`) media was wrongly tagged as `tv` (or vice versa) before applying heavy curves.
- **Render a diagnostic scope frame** (picture + waveform + vectorscope) to see clipping and color casts objectively:
```bash
ffmpeg -ss 00:00:02 -i raw/dark-clip.mp4 -frames:v 1 \
  -vf "split=3[a][b][c];[b]waveform=filter=lowpass:scale=ire:graticule=green[w];[c]vectorscope=mode=color4:graticule=green[v];[a]scale=960:540[main];[w]scale=480:540[ws];[v]scale=480:540[vs];[main][ws][vs]hstack=inputs=3" \
  prepped/qa-scopes.png
```

### Step 2: Apply Measured Recovery
- **Underexposed / dark footage:** lift midtones (`gamma`) before pushing linear brightness so blacks stay anchored rather than turning muddy gray; avoid lifting gain past where sensor noise blooms.
- **Flat / washed-out / log-like footage:** anchor black point gently, restore an S-curve in `curves`, nudge saturation `1.08–1.20` (avoid oversaturating skin tones), and add subtle local micro-contrast if soft.

```bash
ffmpeg -i raw/flat-clip.mp4 \
  -vf "curves=all='0/0.02 0.25/0.20 0.50/0.52 0.75/0.80 1/0.98',eq=gamma=1.08:saturation=1.12,colorbalance=rs=0.01:gs=0.00:bs=-0.01,unsharp=3:3:0.35:3:3:0.0,format=yuv420p" \
  -c:v libx264 -crf 18 -preset medium \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a copy \
  prepped/graded-clip.mp4
```
If the camera vendor provides an official technical Rec.709 conversion `.cube` LUT for Log footage, apply `lut3d=file=path/to/conversion.cube` before subtle trim adjustments.

### Step 3: Verify With Before/After Split Stills
```bash
ffmpeg -ss 00:00:02 -i raw/flat-clip.mp4 -ss 00:00:02 -i prepped/graded-clip.mp4 \
  -frames:v 1 -filter_complex "[0:v]scale=960:-2[a];[1:v]scale=960:-2[b];[a][b]hstack=inputs=2" \
  prepped/qa-before-after.png
```

## 5. EBU R128 Loudness Normalization (Two-Pass Linear)

Single-pass `loudnorm` operates dynamically and can audibly pump background noise during pauses. Always run **two-pass measurement + linear normalization**.

| Target Delivery | Integrated Loudness (`I`) | True Peak (`TP`) | Loudness Range (`LRA`) |
| :--- | :--- | :--- | :--- |
| Web / Social Video | `-14 LUFS` | `-1.0 dBTP` | `7–11 LU` |
| Spoken Word / Podcast / Explainer | `-16 LUFS` | `-1.5 dBTP` | `6–9 LU` |
| Broadcast (EBU R128) | `-23 LUFS` | `-1.0 dBTP` | `7–12 LU` |

### Pass 1: Measure Source Stats
```bash
ffmpeg -i raw/voiceover.wav \
  -af "loudnorm=I=-16:TP=-1.5:LRA=8:print_format=json" \
  -f null -
```
Record `input_i`, `input_tp`, `input_lra`, `input_thresh`, and `target_offset` from the JSON output.

### Pass 2: Apply Linear Normalization
Substitute the measured values from Pass 1:
```bash
ffmpeg -i raw/voiceover.wav \
  -af "loudnorm=I=-16:TP=-1.5:LRA=8:measured_I=-21.4:measured_TP=-3.2:measured_LRA=6.8:measured_thresh=-32.1:offset=0.4:linear=true:print_format=summary" \
  -ar 48000 -c:a pcm_s24le \
  prepped/voiceover-norm.wav
```

## 6. Speech-Over-Music Mixing and Sidechain Ducking

Keep voiceover effortless to understand without crushing the music bed into pumping artifacts:
1. High-pass the voice track at `80 Hz` to remove mic rumble and apply gentle dynamics control.
2. Set the un-ducked music bed roughly `14–18 dB` below speech level (or closer during non-speaking intros/outros) and gently dip `2–3 dB` around `2.2 kHz` so vocals sit cleanly on top.
3. Duck the music via `sidechaincompress` with a quick attack (`25–40 ms`) and musical release (`280–420 ms`) so pauses between words breathe naturally instead of whipping back up.

```bash
ffmpeg -i prepped/voiceover-norm.wav -i prepped/music-bed.wav \
  -filter_complex "
    [0:a]highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120,asplit=2[vo_mix][vo_sc];
    [1:a]volume=-14dB,equalizer=f=2200:t=q:w=1.2:g=-2.5[bed_eq];
    [bed_eq][vo_sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=340:makeup=1[bed_ducked];
    [vo_mix][bed_ducked]amix=inputs=2:duration=longest:dropout_transition=2:normalize=0,alimiter=limit=-1.5dB
  " \
  -ar 48000 -ac 2 -c:a pcm_s24le \
  prepped/final-mix.wav
```

Finish by running a Pass 1 `loudnorm` inspection on `prepped/final-mix.wav` to verify the combined stereo mix lands within `±0.5 LU` of target loudness and never exceeds `-1.0 dBTP`.
