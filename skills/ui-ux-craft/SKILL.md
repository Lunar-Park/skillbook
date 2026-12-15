---
name: ui-ux-craft
description: "Style accessible web/mobile/desktop UIs (CSS/Tailwind, forms, dialogs, tables, dark mode) and run heuristic UX, WCAG 2.2 AA contrast, keyboard, focus, and state audits. Exclude token systems (design-systems), brand/banners (brand-and-visual-design), and slides (slide-decks)."
metadata:
  category: design
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# UI and UX Craft

Build tactile, accessible application interfaces across web, mobile, and desktop, and diagnose usability, WCAG 2.2 AA accessibility, keyboard, focus, and edge-state defects.

## Scope and Routing

Stay in this skill for:
- **Interface styling**: CSS/Tailwind layout rhythm, responsive views, dark mode, forms, dialogs, drawers, tables, navigation, and motion restraint.
- **UX and accessibility audits**: heuristic critiques, WCAG 2.2 AA reviews, contrast and target-size checks, keyboard/focus audits, and empty/loading/error state inspections.

Route elsewhere when the task shifts:
- Multi-app token architectures, W3C DTCG JSON, or reusable component specs -> `design-systems`.
- Brand voice, identity guidelines, or marketing/print banners -> `brand-and-visual-design`.
- Pitch decks or 16:9 slide presentations -> `slide-decks`.

## Workflow

### 1. Select Operating Mode
- **Build or style an interface**: read [Interface Styling](references/interface-styling.md) for spatial rhythm, modern CSS/Tailwind patterns, dark-mode calibration, focus rings, and production patterns for forms, dialogs, and tables.
- **Audit an existing screen or flow**: read [UX Evaluation](references/ux-evaluation.md) for heuristic inspection, WCAG 2.2 AA criteria, keyboard walkthroughs, five-state audits, and severity-ranked findings.
- **Refactor a rough UI**: run the UX evaluation **first** so structural usability and accessibility failures get fixed before cosmetic polish.

### 2. Apply Core Craft Guardrails
- **Native HTML before ARIA**: choose `<button>`, `<a href>`, `<label>`, `<dialog>`, and `<table>` before building custom roles and synthetic handlers.
- **Hierarchy by spacing and tone**: align on a 4px/8px grid, cap prose at 55-75ch, use `tabular-nums` for aligned data, and reserve strong accent fills for one primary action per view.
- **Design all five states up front**: implement ideal, empty, loading, error, and extreme-content (long strings, narrow widths) states together.
- **Preserve focus and motion safety**: style visible `:focus-visible` outlines (>= 3:1 contrast) and gate spatial transitions behind `prefers-reduced-motion`.

## Verification Check

Before shipping or closing an audit, verify:
1. **Keyboard-only pass**: reach, operate, and dismiss every control (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrows) with zero focus traps or sticky-header occlusion.
2. **WCAG 2.2 AA check**: >= 4.5:1 normal text, >= 3:1 large text and UI/focus contrast, >= 24x24 CSS px targets (44px touch target), and zero color-only cues.
3. **Reflow and zoom check**: clean layout from `320px` mobile to `1440px+` desktop and at `200%` zoom with zero unintended horizontal scroll.
4. **Dark-mode parity**: lifted neutral surfaces, crisp subtle borders, readable muted ink, and matched `color-scheme` controls.
5. **Five-state coverage**: empty, loading, error, and long-text edge cases behave cleanly without layout jump or dead ends.
