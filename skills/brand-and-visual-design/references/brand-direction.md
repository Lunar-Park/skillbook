# Brand Direction

Use this reference when establishing or refining a brand's strategic territory, verbal voice, visual identity pillars, and practical guidelines.

## 1. Strategic Territory Before Pixels

Generic adjectives ("modern, innovative, trustworthy, clean") produce generic design because no brand claims the opposite. Anchor visual and verbal decisions in concrete tension pairs and clear exclusions.

### Define 3 Tension Pairs ("This, Not That")
Every trait must draw a line against a plausible failure mode:
- **Precise, not clinical**: crisp geometry and concrete nouns, balanced by warm paper neutrals and human phrasing.
- **Editorial, not decorative**: strong typographic contrast and deliberate margins, never ornamental flourishes or gradient noise.
- **Direct, not abrupt**: short sentences that respect the reader's time while still explaining the why behind a constraint.

### Anti-References
Name 2-3 visual tropes common in the category that the brand explicitly rejects (for example: isometric purple SaaS blobs, neon cyber-glow on black, stock handshake photography, or exclamation-heavy cheerleader copy). Anti-references prevent drift faster than moodboards alone.

## 2. Voice and Tone Architecture

**Voice** stays constant across every touchpoint; **tone** flexes with the reader's emotional context.

| Context | Reader State | Tone Calibration |
| --- | --- | --- |
| Hero / campaign | Curious, skeptical, scanning fast | Sharp thesis, specific outcome, zero hedging |
| Onboarding / docs | Focused, trying to finish a task | Plain verbs, numbered steps, calm clarity |
| Error / outage | Blocked, possibly frustrated | Accountable, plain cause, immediate next step, zero jokes |
| Legal / billing | Cautious, evaluating risk | Transparent, literal, no euphemisms |

### Copy Discipline (Before vs. After)
Write concrete rewrites inside every brand guide so writers see the exact delta:
- **Avoid**: "Empowering next-generation teams to seamlessly unlock transformative workflows at scale."
- **Prefer**: "Ship audited releases in ten minutes without waiting on manual staging freezes."
- **Avoid**: "Oops! Something went a little sideways on our end."
- **Prefer**: "Export failed because the CSV exceeded 25 MB. Split the file or switch to streaming sync."

Include a short **lexicon table**: preferred terms, banned buzzwords, capitalization style (sentence case vs. title case), punctuation stance (Oxford comma, restraint on exclamation marks), and numeric formatting conventions.

## 3. Visual Identity Pillars

### Mark and Logo System
Define a compact, resilient lockup family rather than one fragile illustration:
- **Primary lockup**: symbol + wordmark for spacious horizontal contexts.
- **Compact mark / monogram**: square 1:1 emblem that stays legible at 16px favicon and 24px avatar sizes (test stroke weight at small sizes; thin hairlines vanish).
- **Colorway variants**: full-color on light, full-color on dark, single-color dark ink, single-color light ink.
- **Clear space**: derive minimum buffer from an element inside the mark itself (such as the cap-height of the wordmark or the stem width `x`, typically `1x` to `2x` on all sides).
- **Minimum size**: specify exact floor for screen (e.g., 24px height for primary lockup, 16px for mark) and print (e.g., 15 mm width).
- **Explicit misuse rules**: no stretching, unapproved drop shadows, busy un-scrimmed photo placement, recoloring individual strokes, or rotating the lockup.

### Color Roles and Proportion (60 / 30 / 10)
Color creates recognition through proportion, not quantity.
- **Dominant canvas (60%)**: light or dark neutral ground that carries breathing room.
- **Structural support (30%)**: primary ink, muted secondary ink, subtle dividers, and secondary neutral surfaces.
- **Signature brand accent (10%)**: reserved for focal signals, key statements, and selective highlights so it retains punch.

For every palette swatch, document:
1. Role name (never only a poetic name).
2. Values across mediums: HEX and sRGB (plus OKLCH or Display P3 if targeting wide-gamut displays), and CMYK + Pantone/spot notes if print deliverables exist.
3. Approved foreground/background pairings verified at >= 4.5:1 contrast for body copy and >= 3:1 for large headlines and graphic marks.

### Typographic Voice
Select **one to two families** (plus an optional monospace family for data, labels, or code):
- **Display face**: carries personality through distinctive proportions, serif tension, or sharp geometric terminals. Tighten letter-spacing slightly (`-0.02em` to `-0.04em`) and keep line-height compact (`1.05` to `1.18`) at large sizes.
- **Workhorse body face**: prioritizes open counters, unambiguous letterforms (`I`, `l`, `1`), and comfortable legibility at small sizes (`1.45` to `1.6` line-height).
- **Eyebrows and uppercase labels**: only use all-caps for short metadata (1-4 words), scaled smaller than body text with deliberate positive tracking (`+0.06em` to `+0.10em`).
- **Fallback stack**: specify system or metric-compatible web fallbacks so layout shifts stay minimal when custom fonts load.

### Imagery, Illustration, and Graphic Devices
Lock down photographic and illustrative rules so assets from different shoots feel authored by one team:
- **Photography**: state lighting quality (natural directional daylight vs. crisp studio rim light), color temperature, depth of field, human framing (candid action vs. direct portrait), and background cleanliness.
- **Illustration / graphics**: standardize stroke weight, corner radius, perspective mode (flat editorial vs. technical orthographic), and strict adherence to the brand palette.
- **Graphic signatures**: choose at most one or two recurring motifs (e.g., hairline coordinate grids, cropped typographic frames, architectural framing rules) so layouts stay recognizable without visual noise.

## 4. Brand Guideline Deliverable Structure

Match deliverable weight to team size:
- **Brand One-Sheet (early stage / campaign)**: positioning tension pairs, voice rules with 3 before/after examples, lockup variants, 60/30/10 swatch matrix, primary type pairing, and 2 reference layout examples.
- **Full Identity Guide (multi-channel brand)**: adds mark construction/clear space, print/digital color conversion tables, full imagery art direction, graphic motif templates, and channel-specific application demos.

Every guideline section must include at least one concrete **Do / Do Not** visual or textual contrast. Rules stated only as abstract adjectives are ignored in production.
