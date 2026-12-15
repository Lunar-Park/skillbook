# Narrative and Layouts

Use this reference to structure persuasive slide narratives, match claims to 16:9 layout archetypes, style executive charts, and build crisp HTML/CSS or Markdown presentations that never overflow.

## 1. Narrative Blueprints by Deck Type

Choose the narrative arc that fits the audience's decision context rather than defaulting to chronological storytelling.

### Executive / Board Decision Deck (Answer-First Pyramid)
1. **Title & Context**: decision requested, date, owner.
2. **Executive Recommendation**: state the proposed decision and expected impact on Slide 2 (SCQA: Situation -> Complication -> Answer).
3. **Supporting Pillars (3-5 slides)**: one quantified pillar per slide proving why the answer wins.
4. **Tradeoffs, Risks, and Mitigations**: candid failure modes and concrete guardrails.
5. **Implementation Plan & Decision Close**: milestones, owners, budget/headcount ask, and the exact sign-off required.
6. **Appendix**: raw tables, sensitivity models, and methodology kept off the main path.

### Pitch / Strategy Deck
1. **Opening Thesis**: crisp problem + category shift in one concrete sentence.
2. **Pain and Why Now**: measurable cost of the status quo and the catalyst making change urgent.
3. **Solution Proof**: concrete demonstration or product artifact rather than abstract claims.
4. **Traction and Unit Economics**: cohort behavior, retention, or revenue proof with clean baselines.
5. **Market Wedge and Expansion**: bottom-up addressable wedge before broader expansion.
6. **Differentiation / Moat**: structural advantage vs. real alternatives (never a self-serving all-checkmarks matrix).
7. **Team and Execution Track Record**: why this team uniquely ships this problem.
8. **Ask and Next Milestones**: exact resources requested tied to verifiable 12-18 month outcomes.

### Technical / Architecture Review
1. **Context, Goals, and Non-Goals**: explicit scope fence before boxes and arrows.
2. **Current Bottleneck / Evidence**: latency, cost, reliability, or maintainability data.
3. **Proposed Architecture**: high-level system flow (max 7-9 nodes per slide).
4. **Key Tradeoffs and Alternatives Rejected**: concise comparison table explaining why Option B won over A and C.
5. **Failure Modes, Migration, and Rollout**: blast radius, observability, rollback plan.
6. **Open Decisions**: exact questions needing reviewer alignment.

## 2. Assertion-Evidence Discipline

- **Action titles over topic labels**:
  - Weak: "Q3 Support Metrics"
  - Strong: "Automated triage cut median first-response time by 62% in Q3"
- **Cap title height at 2 lines**: if a title wraps to three lines, tighten the verbs or split the slide.
- **Word budgets**:
  - Live talk slides: **30-50 words max** on canvas; put nuances, anecdotes, and transition lines inside speaker notes.
  - Async read-ahead slides: **60-90 words max**, chunked into 2-3 scannable callout blocks with bold lead-ins—never uninterrupted prose paragraphs.
- **Pacing rhythm**: insert a high-contrast section divider or single-metric slide every 4-6 dense evidence slides so the audience visually resets.

## 3. 16:9 Canvas Grid and Layout Archetypes

Design every slide to a strict `16:9` coordinate frame (typically `1280x720` logical pixels):
- **Safe margins**: `64-80px` horizontal and `48-64px` vertical (`~6-7%` outer breathing room).
- **Consistent header zone**: optional small uppercase section eyebrow (`12-14px`) + crisp action title (`30-38px`, bold, tight leading `1.12-1.2`).
- **Subtle footer zone**: source citation on bottom-left (`13-14px` muted ink), slide number on bottom-right; hide both on cover and section dividers.

### Eight Reusable Layout Archetypes

| Archetype | Best For | Structural Pattern | Content Cap |
| --- | --- | --- | --- |
| **1. Cover / Divider** | Opening thesis or major chapter break | Full-bleed calm dark or accent ground, large display headline, concise subtitle | <= 15 words |
| **2. Hero KPI** | Highlighting 1-3 decisive metrics | Oversized tabular numeral (`64-96px`), delta label, 1-line plain implication | 1-3 metrics max |
| **3. Asymmetric Split** | Pairing narrative insight with visual proof | `40%` concise key points left, `60%` chart, screenshot, or diagram right | 3 concise points + 1 visual |
| **4. Annotated Chart** | Quantitative evidence and trends | Full-width chart (`65-75%` height) with 1-2 callout annotations pointing directly at inflection points | 1 focal series, 1 takeaway |
| **5. Compact Matrix** | Tradeoffs, vendor/option comparisons, pricing tiers | Clean table with subtle row dividers, bold column headers, muted tint on recommended column | Max 4 columns x 5 rows; <= 6 words/cell |
| **6. Horizontal Process** | Timelines, funnels, staged rollouts | 3-5 numbered columns with bold milestone outcomes and clear directional flow | Max 5 steps |
| **7. Architecture / Flow** | Systems, data pipelines, org/decision flows | Clean left-to-right or top-to-bottom SVG/diagram with grouped subsystem zones | Max 7-9 nodes per slide |
| **8. Decision / Next Steps** | Closing alignment and Q&A backdrop | 3-column action grid (Decision, Owner, Target Date) or concise takeaway summary | 3-4 concrete actions |

## 4. Data-Ink and Chart Craft

Executive charts fail when raw BI defaults are pasted straight onto slides:
- **Direct labeling beats legends**: place series names and key values directly next to bars or line endpoints so eyes never bounce back and forth.
- **Pre-attentive focus**: draw the focal series in the single brand accent color; push baseline and competitor series into quiet neutral gray (`#94a3b8` or similar).
- **Honest scales**: bar and column charts **must** start at zero; label units (`$M`, `%`, `ms`) on the subtitle or axis once rather than repeating cluttered strings on every tick.
- **Strip chart junk**: remove heavy gridlines (keep 3-4 faint horizontal guides at most), drop 3D effects, drop pie charts beyond 2-3 slices (use horizontal sorted bars instead), and always include a concise bottom-left source and timeframe line.
- **Color-blind safe encoding**: never pair red and green without redundant shape, direct label, or luminance contrast.

## 5. HTML/CSS and Markdown Slide Engineering

When building standalone HTML/CSS decks, lock geometry so slides never reflow unpredictably across laptop screens and projectors:

```css
:root {
  --slide-w: 1280px;
  --slide-h: 720px;
  --pad-x: 72px;
  --pad-y: 56px;
}

.slide {
  width: var(--slide-w);
  height: var(--slide-h);
  aspect-ratio: 16 / 9;
  padding: var(--pad-y) var(--pad-x);
  display: grid;
  grid-template-rows: auto 1fr auto;
  gap: 28px;
  box-sizing: border-box;
  overflow: hidden; /* enable only after verifying zero clipping */
  font-variant-numeric: tabular-nums;
}

@media print {
  @page {
    size: 1280px 720px; /* or 16in 9in */
    margin: 0;
  }
  .slide {
    break-after: page;
    page-break-after: always;
    box-shadow: none;
  }
  .deck-controls {
    display: none;
  }
}
```

### Practical Build Guardrails
- **Viewport scaling**: scale the fixed `1280x720` stage cleanly into the browser viewport with CSS `transform: scale(min(100vw / 1280, 100vh / 720))` (or container query units `cqi`) so typography, charts, and diagrams keep identical line wraps on every display.
- **Keyboard and presenter ergonomics**: bind `ArrowRight` / `Space` / `PageDown` (next), `ArrowLeft` / `PageUp` (previous), `Home` / `End`, and an optional speaker-notes toggle (`N`) plus slide index hash (`#slide-4`) for deep linking.
- **Overflow verification**: temporarily inspect each slide with `overflow: visible` and subtle container outlines during build—never hide overflowing text with silent `overflow: hidden` clipping.
- **Projection contrast**: conference-room projectors wash out faint pastels and light grays; keep body copy near `#111827` on `#ffffff` (or `#f8fafc` on `#0f172a`) targeting >= 7:1 contrast where possible, and never below 4.5:1.
