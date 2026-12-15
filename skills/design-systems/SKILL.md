---
name: design-systems
description: "Architect three-layer design tokens, W3C DTCG JSON, CSS variables, type/spacing/elevation scales, light/dark parity, and component specs. Exclude banners or brand voice (brand-and-visual-design), page styling or UX audits (ui-ux-craft), and slide decks (slide-decks)."
metadata:
  category: design
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Design Systems

Architect durable design systems grounded in three-layer W3C DTCG tokens, mathematical scales, theme parity, and unambiguous component specifications.

## Scope and Routing

Stay in this skill for:
- **Token architecture**: primitive, semantic, and component layers in W3C DTCG JSON and CSS custom properties.
- **Foundational scales**: OKLCH color ramps, typography, spacing/density, radii, z-index, elevation, and motion tokens.
- **Theme parity**: light, dark, high-contrast, and multi-brand semantic mappings.
- **Component specs**: anatomy, orthogonal prop APIs, state matrices, token bindings, ARIA/keyboard contracts, and localization rules.

Route elsewhere when the task shifts:
- Brand voice, identity guidelines, or marketing/print banners -> `brand-and-visual-design`.
- Styling a single app screen or running UX/WCAG audits -> `ui-ux-craft`.
- Pitch decks or 16:9 presentations -> `slide-decks`.

## Workflow

### 1. Define System Boundaries
Confirm three constraints before authoring tokens or specs:
1. **Platforms**: web CSS only, or cross-platform (web, iOS, Android, Figma) requiring canonical W3C DTCG JSON.
2. **Theme and brand axes**: light/dark, high-contrast, density modes (`compact`, `comfortable`), or multi-brand skins.
3. **Scope**: foundational token library only, or full primitive component specs.

### 2. Build Layered Tokens and Scales
Read [Token Architecture](references/token-architecture.md) to enforce:
- Three-tier separation: **Tier 1 Primitive** (raw values) -> **Tier 2 Semantic** (intent and theme boundary) -> **Tier 3 Component** (scoped overrides only when justified).
- W3C DTCG JSON (`$value`, `$type`, `$description`, `{alias}`) compiled to CSS custom properties.
- Perceptually uniform OKLCH ramps, composite typography tokens, 4px spacing scales, surface-lightness dark elevation, and reduced-motion fallbacks.

### 3. Specify Components as Contracts
Read [Component Specifications](references/component-specs.md) when specifying reusable primitives. Define:
- Purpose and non-goals versus neighboring primitives.
- Named structural slots, orthogonal `variant`/`size`/`tone` props, and complete state matrices (`default`, `hover`, `active`, `focus-visible`, `selected`, `disabled`, `loading`, `invalid`).
- Exact semantic token bindings, WAI-ARIA keyboard/focus rules, 24px+ / 44px touch targets, and RTL/overflow behavior.

### 4. Enforce Non-Negotiable Rules
- Never bind components directly to raw hex values, pixel literals, or Tier 1 primitives.
- Name semantic tokens by **purpose** (`color.bg.surface`), never appearance (`color.bg.white`).
- Add Tier 3 component tokens sparingly to avoid unnecessary alias bloat.

## Verification Check

Before shipping, verify:
1. **Alias integrity**: every alias resolves cleanly with zero circular references or orphaned primitives.
2. **Mode parity**: every semantic token has complete mappings across all modes.
3. **Contrast proof**: every semantic foreground/background pair passes WCAG 2.2 AA (>= 4.5:1 text, >= 3:1 UI/focus) in every mode.
4. **Zero raw leakage**: component specs reference semantic or component tokens exclusively.
5. **Versioning readiness**: renames or removals carry deprecation aliases and semver classification.
