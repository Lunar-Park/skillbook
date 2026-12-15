---
name: slide-decks
description: "Structure and build pitch, executive, or technical slide decks in HTML or Markdown with one-claim-per-slide pacing, chart takeaways, 16:9 hierarchy, and legibility checks. Exclude single banners (brand-and-visual-design), app UIs (ui-ux-craft), and token systems (design-systems)."
metadata:
  category: design
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Slide Decks

Turn ideas, memos, and data into crisp, high-contrast 16:9 presentations structured around one claim per slide rather than dense documents on rectangles.

## Scope and Routing

Stay in this skill for:
- **Narrative structuring**: pitch decks, executive decision decks, technical architecture reviews, and talks.
- **Slide builds**: standalone HTML/CSS 16:9 decks, Markdown slides (Marp, Slidev, Reveal), and structured outlines with speaker notes.
- **Presentation craft**: 16:9 grid hierarchy, chart takeaway styling, layout pacing, and legibility/overflow checks.

Route elsewhere when the task shifts:
- Single marketing graphics, social cards, heroes, or print banners -> `brand-and-visual-design`.
- Interactive web application UIs or usability/WCAG audits -> `ui-ux-craft`.
- Multi-app design token systems or UI component specs -> `design-systems`.

## Workflow

### 1. Lock Presentation Mode
Confirm four constraints before drafting:
1. **Delivery mode**: **live talk** (sparse visual anchors + speaker notes) versus **async read-ahead** (self-contained scannable takeaways).
2. **Decision or outcome**: the exact conclusion, approval, or shift in understanding required.
3. **Slide and time budget**: allow 1-2 minutes per spoken slide; push raw tables into an appendix.
4. **Output format**: standalone HTML/CSS deck, Markdown slides, or structured outline.

### 2. Build the Assertion Spine First
Read [Narrative and Layouts](references/narrative-and-layouts.md) before writing slide bodies:
- Write every slide title as a **complete takeaway claim** ("Automated triage cut median response time 62%"), never a generic topic label ("Support Metrics").
- Enforce **one claim per slide**; split slides joining two unrelated conclusions.
- Verify that reading slide titles in order tells the entire argument cleanly.

### 3. Vary 16:9 Layouts and Chart Focus
Map each claim to a layout archetype in [Narrative and Layouts](references/narrative-and-layouts.md) (cover/divider, hero KPI, asymmetric split, annotated chart, compact matrix, process flow, architecture diagram, decision close):
- Never repeat identical bullet walls back-to-back; vary visual density to reset attention.
- Highlight one focal data series in brand accent, mute reference series in neutral gray, label values directly, and cite units and sources.
- Close on a concrete **Decision / Next Steps** slide that stays useful during Q&A instead of a hollow "Thank You" card.

## Verification Check

Before delivering any deck, verify:
1. **Story-spine scan**: titles alone read as a complete executive summary with zero generic placeholders.
2. **Density check**: live slides stay around 30-50 words; read-ahead slides stay scannable without prose blocks.
3. **16:9 overflow check**: every slide fits `1280x720` and `1920x1080` with zero clipped titles, bleeding tables, or overlapping footers.
4. **Back-of-room legibility**: body text >= 18-20pt (20px+ on 1280x720), captions >= 14px, contrast >= 4.5:1 (target >= 7:1 for projectors).
5. **Export readiness**: keyboard navigation and `@media print` / PDF breaks output cleanly one 16:9 slide per page.
