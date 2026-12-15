# Token Architecture

Use this reference to design three-layer token systems, author W3C Design Tokens Community Group (DTCG) JSON, compile CSS custom properties, and define mathematical scales with light/dark parity.

## 1. Three-Layer Token Hierarchy

Separating raw values from design intent lets themes, brands, and density modes swap without rewriting component code.

| Layer | Role | Naming Pattern | Example | Direct Component Use? |
| --- | --- | --- | --- | --- |
| **Tier 1: Primitive** | Context-free palette, numeric scales, font stacks | `<category>.<scale>.<step>` | `color.slate.900`, `space.4` | **No** (referenced only by Tier 2) |
| **Tier 2: Semantic** | Intent-driven roles; the theme-switching boundary | `<category>.<role>.<variant>.<state>` | `color.bg.canvas`, `color.action.primary.bg.hover` | **Yes** (default binding layer) |
| **Tier 3: Component** | Scoped overrides for independent theming or density | `<component>.<slot>.<property>.<state>` | `button.primary.bg.default` | **Yes** (only when justified) |

### Anti-Patterns to Reject
- **Visual-appearance semantic names**: `color.bg.white` breaks the moment dark mode turns that surface charcoal. Use `color.bg.surface` or `color.bg.canvas`.
- **Primitive leakage**: writing `var(--ds-blue-600)` inside a card or button couples the component to a single palette hue.
- **Premature Tier 3 bloat**: duplicating every semantic token into `card.bg`, `panel.bg`, `tile.bg`, `sheet.bg` when all four simply mean `color.bg.surface` creates bloat without design value. Introduce a Tier 3 token only when a component must diverge across themes/densities or expose a dedicated theming hook.

## 2. W3C DTCG JSON and CSS Compilation

Store canonical tokens in W3C DTCG format (`$type`, `$value`, `$description`, `{group.token}` aliases) so a single source compiles cleanly to CSS custom properties, Swift, Kotlin, and design tools.

### Canonical DTCG Source (Excerpt)

```json
{
  "color": {
    "$type": "color",
    "neutral": {
      "50":  { "$value": "oklch(0.985 0.003 260)" },
      "100": { "$value": "oklch(0.960 0.004 260)" },
      "200": { "$value": "oklch(0.905 0.006 260)" },
      "700": { "$value": "oklch(0.370 0.012 260)" },
      "900": { "$value": "oklch(0.205 0.012 260)" },
      "950": { "$value": "oklch(0.145 0.010 260)" }
    },
    "accent": {
      "400": { "$value": "oklch(0.710 0.145 255)" },
      "600": { "$value": "oklch(0.545 0.195 255)" },
      "700": { "$value": "oklch(0.465 0.180 255)" }
    }
  },
  "semantic": {
    "color": {
      "$type": "color",
      "bg": {
        "canvas":  { "$value": "{color.neutral.50}",  "$description": "Primary page ground." },
        "surface": { "$value": "{color.neutral.100}", "$description": "Raised card and panel ground." }
      },
      "fg": {
        "primary": { "$value": "{color.neutral.950}", "$description": "Default body and heading ink." },
        "muted":   { "$value": "{color.neutral.700}", "$description": "Secondary metadata ink." }
      },
      "action": {
        "primary": {
          "bg": {
            "default": { "$value": "{color.accent.600}" },
            "hover":   { "$value": "{color.accent.700}" }
          },
          "fg": { "$value": "{color.neutral.50}" }
        }
      },
      "focus": {
        "ring": { "$value": "{color.accent.600}", "$description": "Keyboard focus outline (>= 3:1)." }
      }
    }
  }
}
```

### Compiled CSS Custom Properties with Mode Parity

```css
:root {
  color-scheme: light dark;

  /* Tier 1 Primitives (internal) */
  --ds-p-neutral-50: oklch(0.985 0.003 260);
  --ds-p-neutral-100: oklch(0.960 0.004 260);
  --ds-p-neutral-200: oklch(0.905 0.006 260);
  --ds-p-neutral-700: oklch(0.370 0.012 260);
  --ds-p-neutral-850: oklch(0.245 0.012 260);
  --ds-p-neutral-900: oklch(0.205 0.012 260);
  --ds-p-neutral-950: oklch(0.145 0.010 260);
  --ds-p-accent-400: oklch(0.710 0.145 255);
  --ds-p-accent-500: oklch(0.625 0.175 255);
  --ds-p-accent-600: oklch(0.545 0.195 255);
  --ds-p-accent-700: oklch(0.465 0.180 255);

  /* Tier 2 Semantics (light default) */
  --ds-color-bg-canvas: var(--ds-p-neutral-50);
  --ds-color-bg-surface: var(--ds-p-neutral-100);
  --ds-color-bg-overlay: #ffffff;
  --ds-color-border-subtle: var(--ds-p-neutral-200);
  --ds-color-fg-primary: var(--ds-p-neutral-950);
  --ds-color-fg-muted: var(--ds-p-neutral-700);
  --ds-color-action-primary-bg: var(--ds-p-accent-600);
  --ds-color-action-primary-bg-hover: var(--ds-p-accent-700);
  --ds-color-action-primary-fg: var(--ds-p-neutral-50);
  --ds-color-focus-ring: var(--ds-p-accent-600);
}

[data-theme="dark"] {
  --ds-color-bg-canvas: var(--ds-p-neutral-950);
  --ds-color-bg-surface: var(--ds-p-neutral-900);
  --ds-color-bg-overlay: var(--ds-p-neutral-850);
  --ds-color-border-subtle: oklch(0.310 0.010 260);
  --ds-color-fg-primary: var(--ds-p-neutral-50);
  --ds-color-fg-muted: oklch(0.750 0.008 260);
  --ds-color-action-primary-bg: var(--ds-p-accent-400);
  --ds-color-action-primary-bg-hover: var(--ds-p-accent-500);
  --ds-color-action-primary-fg: var(--ds-p-neutral-950);
  --ds-color-focus-ring: var(--ds-p-accent-400);
}
```

## 3. Mathematical Scales and Theme Parity

### Perceptual Color Ramps (OKLCH)
Build 10-to-12-step ramps (`50` through `950`) in OKLCH so equal step indices share consistent perceived lightness across blue, green, amber, and red:
- **Predictable contrast math**: if step `600` (`L ~ 0.54`) passes 4.5:1 against step `50` (`L ~ 0.985`), then every hue's `600` step passes reliably without manual guesswork.
- **Chroma tapering**: reduce chroma (`C`) smoothly at `50-100` and `850-950` so pastel tints stay clean and deep shades stay inside the sRGB gamut.
- **Semantic status roles**: every status (`info`, `success`, `warning`, `danger`) needs four coordinated tokens: `bg-subtle` (banner/badge tint), `border`, `fg` (text on subtle tint, >= 4.5:1), and `solid-bg` + `solid-fg` (high-emphasis badges/actions).

### Light, Dark, and High-Contrast Parity
Dark mode is never a blind inversion of light mode:
- **Elevation via surface lightness**: in light mode, drop shadows separate surfaces; in dark mode, higher layers step lighter (`canvas < surface < overlay`) paired with subtle top/all-side hairline borders.
- **Tuned accent saturation**: slightly lower chroma and higher lightness on dark grounds prevents chromatic vibration and halation.
- **High-contrast mode**: respect `@media (prefers-contrast: more)` and `forced-colors: active` by boosting border contrast (`>= 3:1`), strengthening focus rings, and keeping transparent border/outline fallbacks intact.

### Typography Scale (Composite Tokens)
Bundle `fontFamily`, `fontSize` (in `rem` so user browser zoom works), unitless `lineHeight`, `fontWeight`, and `letterSpacing` per semantic role:

| Role | Size (`rem`) | Line Height | Weight | Tracking | Use |
| --- | --- | --- | --- | --- | --- |
| `type.display` | `clamp(2rem, 1.5rem + 2vw, 3rem)` | `1.1` | `700` | `-0.03em` | Hero and marketing display |
| `type.heading.1` | `1.875rem` (30px) | `1.2` | `650` | `-0.02em` | Page title |
| `type.heading.2` | `1.375rem` (22px) | `1.25` | `600` | `-0.015em` | Section heading |
| `type.heading.3` | `1.0625rem` (17px) | `1.35` | `600` | `-0.01em` | Card or dialog title |
| `type.body.md` | `0.9375rem` (15px) | `1.5` | `400` | `0` | Default interface prose |
| `type.body.sm` | `0.8125rem` (13px) | `1.45` | `400` | `0` | Secondary metadata, helper text |
| `type.label.sm` | `0.75rem` (12px) | `1.3` | `500` | `+0.02em` | Badges, table headers, eyebrows |
| `type.code.sm` | `0.8125rem` (13px) | `1.5` | `400` | `0` | Inline code, IDs, tabular values |

Use fluid `clamp()` only for display headings; keep core application chrome on fixed `rem` steps so dense UIs stay predictable.

### Spacing, Radius, Elevation, Z-Index, and Motion
- **Spacing**: base unit `4px` (`0.25rem`). Provide tight steps for component internals (`0, 2, 4, 6, 8, 12, 16, 20, 24px`) and larger steps for layout cadence (`32, 40, 48, 64, 80, 96px`). Map semantic layout tokens (`space.inset.sm/md/lg`, `space.stack.sm/md/lg`, `space.inline.xs/sm/md`) so density switches (`compact` vs. `comfortable`) update coherently.
- **Border radius**: scale cohesively (`none: 0`, `sm: 4px`, `md: 8px`, `lg: 12px`, `xl: 16px`, `full: 9999px`). Enforce concentric nesting: `inner-radius = max(0, outer-radius - padding)`.
- **Elevation**: limit to 3-4 distinct levels (`flat`, `raised`, `floating`, `modal`) using layered soft shadows (ambient + key shadow) in light mode and surface lightness + border tokens in dark mode.
- **Z-index**: define a strict semantic ladder (`base: 0`, `sticky: 100`, `dropdown: 200`, `overlay: 300`, `modal: 400`, `toast: 500`)—never arbitrary `9999` literals.
- **Motion**: define durations (`instant: 80ms`, `fast: 150ms`, `normal: 220ms`, `slow: 320ms`) and easing curves (`ease.standard`, `ease.enter`, `ease.exit`), with a `@media (prefers-reduced-motion: reduce)` override collapsing spatial travel to `0ms` or subtle opacity fades.

## 4. Token Lifecycle and Governance

- **Semver policy**: adding a new semantic token is a minor change; changing an existing value's perceived contrast or removing/renaming a semantic token is a breaking major change.
- **Deprecation window**: keep removed token names aliased to their replacements with a `"$deprecated": true` metadata flag for at least one minor release cycle before deletion.
- **Automated validation**: run schema checks (valid W3C DTCG types, no circular aliases, full key parity across theme files) and contrast verification against every declared foreground/background pair in CI.
