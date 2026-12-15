---
name: music-prompting
description: "Convert a music brief, tempo/instrument notes, or section-tagged lyrics into a structured, model-agnostic music prompt with arrangement, mix texture, and exclusions. Not for audio prep/licensing (media-asset-prep), narrative video scripts, or browser motion (web-motion-video)."
metadata:
  category: video
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Music Prompting

Translate a rough musical brief, mood notes, instrumentation goals, or section-tagged lyrics into a compact, model-agnostic generation prompt that controls arrangement, groove, mix space, and exclusions without contradictions.

## Scope and Routing

Use this skill when authoring or refining text prompts and lyric sheets for music generation. Route audio loudness normalization, ducking, transcoding, or stock licensing to `media-asset-prep` and browser motion timelines to `web-motion-video`; keep editorial video scripting separate.

## Decision Workflow

1. **Classify the track role first.** Decide whether the cue is a standalone instrumental, a dialogue-safe underscore bed, or a vocal track with lyrics. Underscore beds keep the 1–4 kHz band open with steady dynamics; standalone cues need a clear arc.
2. **Translate references into musical traits.** Replace vague labels ("cinematic", "vibey") and artist or song references with observable attributes: primary genre and era, BPM, meter, groove, harmony, instruments, and recording texture. Keep copyrighted artist and track names out of the final generation string.
3. **Assemble the six-slot prompt in front-weighted order.** Place core identity tokens first so encoders lock onto genre and pulse:
   - **Genre and era:** one primary style plus at most one compatible fusion.
   - **Tempo, meter, and groove:** explicit BPM, time signature, and rhythmic pocket.
   - **Harmony and mood:** tonal center or mode plus emotional register.
   - **Instrumentation and roles:** four to six instruments spanning rhythm, bass, harmony, and lead (plus vocal timbre if vocal).
   - **Dynamic arc:** how density enters, peaks, and resolves across sections.
   - **Mix texture and exclusions:** room tone, stereo width, saturation, and concrete `no ...` bans.
4. **Enforce vocal and lyric discipline.** For instrumentals, state `instrumental only` upfront and repeat `no vocals, no choir, no spoken word` in exclusions. For vocal tracks, normalize tags (`[Intro]`, `[Verse]`, `[Chorus]`, `[Bridge]`, `[Instrumental Break]`, `[Outro]`), keep bracketed cues brief, preserve the user's lyrics unless edits were requested, and verify line syllables fit the target BPM.

Consult [Prompt Structure Reference](references/prompt-structure.md) for slot tables, mood-to-parameter mappings, lyric pacing heuristics, contradiction checks, and worked examples.

## Output and Verification Gate

Deliver a primary generation caption (45–95 words), an optional separate negative-exclusion line when supported, and the cleaned section-tagged lyric block when vocal.

Before returning the prompt, verify:
- Every style, tempo, instrument, and exclusion from the brief is preserved.
- Zero sonic contradictions remain (such as lo-fi tape roll-off paired with bright club mastering, or solo piano paired with a full rock rhythm section).
- Vocal versus instrumental intent is unambiguous in both the main caption and exclusions.
- No copyrighted artist names or song titles appear in the generation text.
