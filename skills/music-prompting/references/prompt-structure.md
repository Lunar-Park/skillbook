# Prompt Structure Reference

Use this reference to convert informal briefs into deterministic, model-agnostic music prompts without bloated adjectives or conflicting production cues.

## 1. The Six-Slot Prompt Blueprint

Keep the prompt ordered from broadest structural anchors to finest mix constraints. Most text-to-music encoders weight early tokens heavily, so burying genre or tempo at the end weakens adherence.

| Slot | Role in Prompt | Strong Concrete Tokens | Weak Tokens to Replace |
| :--- | :--- | :--- | :--- |
| 1. Genre & Era | Establishes rhythmic grammar and timbre palette | `1970s analog library funk`, `minimalist chamber electronics`, `90s boom-bap instrumental` | `cool`, `fresh`, `modern vibes` |
| 2. Tempo, Meter & Groove | Locks pace and rhythmic subdivision | `96 BPM`, `4/4`, `swung 16th-note pocket`, `half-time backbeat`, `straight eighth-note motorik pulse` | `medium speed`, `nice beat`, `energetic` |
| 3. Harmony & Mood | Sets chord color and emotional tension | `D Dorian`, `minor seventh vamp`, `suspended fourth resolutions`, `wistful and restrained` | `emotional`, `deep`, `cinematic` |
| 4. Instrumentation & Roles | Assigns clear jobs across the frequency spectrum | `felt upright piano chords`, `muted electric bass`, `brushed snare`, `warm cello melody` | `lots of instruments`, `full sound` |
| 5. Dynamic Arc | Prevents static loops or chaotic drops | `opens sparse with piano and pulse, adds warm bass at chorus, strips back to solo motif at outro` | `good buildup`, `exciting ending` |
| 6. Mix Texture & Exclusions | Shapes room tone and blocks unwanted tropes | `dry close-mic room, subtle tape warmth, wide stereo pads; instrumental only, no vocals, no risers, no heavy sidechain pumping` | `high quality`, `best mix`, `professional` |

Keep the primary caption between **45 and 95 words**. Past roughly 110 words, secondary instruments and negative constraints frequently drop out or blend unpredictably.

## 2. Translating Subjective Briefs and References

When a user supplies mood words or artist/soundtrack references, extract the musical mechanics and discard the proper nouns.

| Brief Shorthand | Tempo & Meter | Harmonic & Rhythmic Mechanics | Instrumentation Palette | Mix Space |
| :--- | :--- | :--- | :--- | :--- |
| "Warm lo-fi focus" | `78–86 BPM`, `4/4`, swung 16ths | Jazz minor 9th and major 7th voicings, unhurried 4-bar loop | Rhodes electric piano, muted fingerstyle bass, dusty vinyl-textured rimshot and kick, soft guitar harmonics | Narrow-to-medium stereo, rolled-off highs above 10 kHz, subtle tape wow |
| "Tense heist / ticking clock" | `112–122 BPM`, `4/4` or `5/4`, crisp 16th pulse | Pedal-tone minor ostinato, chromatic tension without full resolution | Staccato pizzicato strings, dry analog synth arpeggio, muted woodblock/rim click, deep sub pulse | Dry and surgical, tight transients, minimal reverb wash |
| "Clean documentary underscore" | `92–104 BPM`, `4/4`, gentle eighth-note pulse | Open fifths, add9 chords, slow harmonic rhythm (1 chord per 2 bars) | Felt piano, soft acoustic guitar arpeggios, light shaker, warm upright bass | Wide soft low-mids, deliberate dip in 1–4 kHz so speech cuts through |
| "Retro synthwave drive" | `108–118 BPM`, `4/4`, driving straight eighths | Natural minor progressions (i–VI–III–VII), octave bassline | Sawtooth arpeggiator, punchy gated-reverb snare, analog poly-synth brass pads, chorus electric guitar | Wide 1980s plate reverb on drums, glossy top end, punchy low-mid foundation |
| "Intimate acoustic folk" | `84–96 BPM`, `3/4` or `6/8`, human micro-timing | Diatonic major with borrowed iv or suspended chords | Fingerpicked steel-string acoustic guitar, warm double bass, subtle wooden room percussion | Close-miked natural wood resonance, unprocessed dynamics, no sheen |

## 3. Arrangement and Frequency-Budget Rules

Over-specifying instruments creates cluttered, smeared audio. Budget the mix like an arranger:

- **One low-end anchor:** choose either electric bass, upright bass, synth sub, or low cello — rarely two competing low-end instruments simultaneously.
- **One mid-range harmonic bed:** piano, acoustic guitar, Rhodes, or warm synth pad.
- **One rhythmic driver:** drum kit, hand percussion, pulse synth, or strumming pattern.
- **One lead voice (optional):** solo instrument or lead vocal. For voiceover beds, omit the lead melody entirely or keep it sparse between phrases so the 1–4 kHz speech intelligibility band stays open.

## 4. Section-Tagged Lyrics Discipline

When generating a vocal song, pair the style caption with clean section-tagged lyrics.

### Canonical Section Tags
Use plain square brackets on their own lines:
- `[Intro]`
- `[Verse 1]`, `[Verse 2]`
- `[Pre-Chorus]`
- `[Chorus]`
- `[Bridge]`
- `[Instrumental Break]`
- `[Outro]`

Optional concise arrangement directions can sit inside the tag after a hyphen, e.g. `[Chorus - drums enter full, stacked backing harmonies]` or `[Bridge - strip back to solo piano and intimate lead vocal]`. Avoid full paragraphs inside brackets; some models attempt to sing verbose prose.

### Lyric Hygiene and Singability
- **Preserve user lyrics verbatim** unless the user asked for lyric writing or meter edits.
- **Check syllable density against BPM:**
  - Slow (`65–85 BPM`): roughly 6–10 syllables per bar for clear phrasing.
  - Mid-tempo (`90–118 BPM`): roughly 8–12 syllables per bar.
  - Up-tempo (`120–140 BPM`): concise 5–9 syllable lines with crisp stressed consonants prevent slurred delivery.
- **Strip non-vocal markup:** remove Markdown bold/italics, emojis, stage-play character colons (`Singer:`), and parenthetical footnotes unless parentheses explicitly mark sung backing ad-libs like `(hold on)`.

## 5. Negative Exclusions and Contradiction Checks

State exclusions concretely using musical terms rather than abstract complaints ("no bad sound").

- **Single-field engines:** append a compact semicolon clause at the end of the caption:
  `instrumental only; no vocals, no vocal chops, no EDM risers, no trap hi-hats, no heavy distortion.`
- **Dual-field engines (caption + negative prompt):** keep positive instrumentation in the main caption and list excluded traits cleanly in the negative field:
  `vocals, choir, spoken word, trap hi-hats, sub drops, brass stabs, harsh brickwall limiting, abrupt fade-out`

### Common Contradictions to Catch Before Delivery

| Conflicting Pair | Why It Fails | Resolution |
| :--- | :--- | :--- |
| `lo-fi dusty tape` + `sparkling ultra-modern pop master` | High-frequency roll-off fights airy top-end sheen | Choose one spectral aesthetic and align drum texture to match |
| `solo acoustic piano` + `driving four-on-the-floor kick and synth bass` | Arrangement scope disagrees with ensemble count | Change to `piano-led electronic track` or remove the rhythm section |
| `dialogue-safe background bed` + `soaring electric guitar solo` | Lead instrument masks 1–4 kHz vocal intelligibility | Replace lead solo with subtle sustained texture or sparse motif |
| `strictly instrumental` + unremoved `[Verse]` lyrics | Model forces vocals to satisfy the lyric sheet | Ask whether to drop lyrics or allow vocals before finalizing |
| `145 BPM` + `sleepy ambient drift` | Pulse speed contradicts perceived stillness | Use `72 BPM half-time feel` or remove BPM for beatless ambient |

## 6. Worked Examples

### Example A: Dialogue-Safe Explainer Underscore (Instrumental)

**Brief:** "Need something clean and optimistic for a 90-second product walkthrough with voiceover. Not cheesy corporate ukulele. Keep energy moving without distracting from speech."

**Primary Caption:**
> Minimalist electronic documentary underscore, 102 BPM, 4/4, crisp muted eighth-note pulse. Warm F major add9 harmony with gentle optimistic motion. Soft felt piano motif, restrained analog bassline, light brushed shaker, and subtle plucked marimba accents. Opens sparse with pulse and piano, adds warm low-end lift at the midpoint, and resolves cleanly on a held tonic chord. Dry, focused studio mix with open 1–4 kHz mid-range for voiceover clarity; instrumental only, no vocals, no ukulele, no handclaps, no whistling, no aggressive risers.

**Negative Prompt (optional separate field):**
> vocals, humming, choir, ukulele, whistling, handclaps, EDM drops, harsh lead synth, heavy reverb wash, brickwall compression

---

### Example B: Mid-Tempo Indie Electro-Pop (With Section-Tagged Lyrics)

**Brief:** "Wistful late-night synth-pop song, warm female vocal, driving bass, starts small and opens wide on the chorus. Keep my lyrics exact."

**Primary Caption:**
> Indie electro-pop, 114 BPM, 4/4, steady driving eighth-note pulse with tight backbeat. A minor, wistful and nocturnal mood. Warm breathy female alto lead vocal, pulsing analog synth bass, shimmering Juno-style poly-synth pads, crisp dry electronic kick and snare, and clean chorus-drenched electric guitar counter-melody in the chorus. Intimate sparse verse opening into a wide, lush layered chorus, brief synth-led instrumental break, and calm fading outro. Polished warm analog-digital hybrid mix, balanced low end, intimate vocal presence; no rap verses, no dubstep wobble, no harsh auto-tune artifacts.

**Negative Prompt (optional separate field):**
> rap, screamed vocals, heavy pitch-correction artifacts, trap hi-hats, dubstep bass, orchestral brass, muddy low-mids

**Normalized Lyrics Block:**
```text
[Intro - pulsing synth bass and soft pad]

[Verse 1 - intimate vocal, minimal drums]
Sodium streetlights blur along the glass
Every late train carries what we left back
Counting quiet stations while the city cools
Holding onto signals breaking through the static

[Chorus - full drums enter, wide pads and vocal harmonies]
Stay on the line until the morning clears
We can turn the noise into something near
Every mile between us hums in gold
Meet me where the quiet starts to glow

[Instrumental Break - clean chorus guitar and warm synth motif]

[Outro - strip back to pad and soft vocal fade]
Stay on the line until the morning clears
```

---

### Example C: Rhythmic Tension Cue From Vague Mood Notes

**Brief:** "Make a tense thinking cue like a heist planning montage, ticking momentum, serious tone, definitely not blockbuster trailer horns."

**Primary Caption:**
> Minimalist rhythmic thriller score, 118 BPM, 4/4, taut straight 16th-note ticking groove. C minor pedal-tone harmony with restrained chromatic tension. Crisp muted woodblock and rim click pulse, tight pizzicato double bass, dry staccato analog synth sequence, and subtle low cello sustain building underneath. Gradually layers rhythmic density every eight bars without exploding into a climax, ending on a crisp dry stop. Tight, surgical close-mic studio mix with wide rhythmic percussion panning; instrumental only, no vocals, no brass braaams, no booming taiko drums, no orchestral swells.

## 7. Delivery Template

Present the final handoff cleanly so the user can copy-paste without manual cleanup:

```markdown
### Primary Prompt
<single cohesive 45–95 word caption>

### Negative Prompt (if supported)
<comma-separated excluded elements>

### Lyrics (vocal tracks only)
<verbatim lyrics with normalized [Section] tags>

### Brief Mapping Notes
- Tempo & role: <why this BPM/mix pocket fits the brief>
- Exclusions enforced: <key constraints preserved>
```
