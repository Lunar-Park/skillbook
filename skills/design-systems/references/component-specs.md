# Component Specifications

Use this reference to author implementation-ready, framework-agnostic specifications for reusable design system primitives. A complete spec removes guesswork between design, engineering, accessibility, and localization.

## 1. Required Spec Sections

Every design system component specification must include these eight sections:

1. **Purpose and non-goals**: when to choose this component vs. adjacent primitives.
   - Example: *Dialog* interrupts the workflow for a critical decision or short focused form; use *Popover* for non-blocking contextual controls anchored to a trigger, and *Drawer* for deeper secondary editors or filters that benefit from vertical height.
2. **Structural anatomy**: numbered parts/slots mapped to semantic DOM roles.
3. **Orthogonal props API**: clean axes that compose without combinatorial explosion.
4. **Interaction state matrix**: explicit styling and behavior across every valid state.
5. **Token bindings**: exact Tier 2 or Tier 3 token map with zero hardcoded values.
6. **Accessibility and keyboard contract**: WAI-ARIA roles, attributes, focus rules, and key bindings.
7. **Content, overflow, and localization**: string expansion, truncation, wrapping, and RTL logical layout.
8. **Hit targets and responsive rules**: pointer size minimums and breakpoint adaptation.

## 2. Orthogonal Props Design

Never fuse independent concerns into one prop value (for example, `style="smallDangerGhost"`). Split into clear orthogonal axes:
- **`variant`** (visual emphasis): `primary | secondary | ghost | outline`
- **`tone`** (semantic intent): `neutral | accent | danger | success`
- **`size`** (height, padding, typography): `sm | md | lg`
- **State props** (boolean or enum): `disabled`, `loading`, `selected`, `invalid`, `readOnly`

Document mutually exclusive or forbidden combinations explicitly (for example, `loading` preserves button width to avoid layout shift and suppresses click handlers while keeping focusability via `aria-disabled="true"` when appropriate).

## 3. Worked Specification Example: `Button`

### Anatomy
1. `root`: `<button type="button">` interactive host (or styled `<a>` when navigating to a URL—never a `<div>`).
2. `icon-leading` (optional): `16px` (`sm`/`md`) or `20px` (`lg`), `aria-hidden="true"`.
3. `label`: primary visible text (or `aria-label` required when `iconOnly` is true).
4. `icon-trailing` (optional): disclosure chevron or external-link indicator, `aria-hidden="true"`.
5. `spinner` (when `loading`): centered progress indicator replacing or overlaying content while holding original inline box width.

### Size and Hit-Target Matrix

| Size | Min Visual Height | Horizontal Padding | Gap | Typography Token | Min Hit Target |
| --- | --- | --- | --- | --- | --- |
| `sm` | `32px` | `space.inline.sm` (`12px`) | `6px` | `type.body.sm` | `32x32px` (expand invisible tap area to `44px` on touch devices) |
| `md` | `40px` | `space.inline.md` (`16px`) | `8px` | `type.body.md` | `40x40px` |
| `lg` | `48px` | `space.inline.lg` (`20px`) | `8px` | `type.body.md` | `48x48px` |

All sizes exceed the WCAG 2.2 AA SC 2.5.8 minimum target size of `24x24 CSS px` and align with `44px` comfortable touch ergonomics.

### State and Token Binding Matrix (`variant="primary"`)

| State | Background Token | Foreground Token | Border Token | Focus / Shadow |
| --- | --- | --- | --- | --- |
| `default` | `color.action.primary.bg` | `color.action.primary.fg` | `transparent` | `elevation.flat` |
| `hover` | `color.action.primary.bg.hover` | `color.action.primary.fg` | `transparent` | `elevation.flat` |
| `active` | `color.action.primary.bg.active` | `color.action.primary.fg` | `transparent` | `scale(0.98)` (motion-safe only) |
| `focus-visible` | Current state bg | `color.action.primary.fg` | `transparent` | `2px solid color.focus.ring`, `outline-offset: 2px` |
| `disabled` | `color.bg.disabled` | `color.fg.disabled` | `color.border.disabled` | `cursor: not-allowed` |
| `loading` | `color.action.primary.bg` | `transparent` (label hidden visually, width preserved) | `transparent` | `aria-busy="true"` |

Repeat the exact matrix format for `secondary`, `ghost`, and `tone="danger"` variants, and include `invalid`, `read-only`, and `placeholder` rows for form inputs.

## 4. Accessibility and Keyboard Contract Standards

Reference WAI-ARIA Authoring Practices Guide (APG) patterns directly in every interactive component spec:

- **Buttons & Links**: `Enter` and `Space` activate `<button>`; `Enter` activates `<a href>`. Never swap roles visually without preserving expected keyboard semantics.
- **Form Fields (`Input`, `Select`, `Textarea`, `Checkbox`)**:
  - Permanent visible `<label for="...">` bound programmatically (never placeholder-only).
  - Associate helper copy and error messages via `aria-describedby` (error ID first so screen readers announce failure immediately).
  - Set `aria-invalid="true"` only after validation fails, never on untouched initial render.
  - Group checkboxes and radios inside `<fieldset>` + `<legend>`.
- **Composite Widgets (`Tabs`, `Menu`, `Listbox`, `RadioGroup`)**:
  - Implement **roving `tabindex`** (`tabindex="0"` on active item, `-1` on siblings) so `Tab` moves cleanly across the widget while `Arrow` keys, `Home`, and `End` move inside it.
- **Overlays (`Dialog`, `Drawer`, `Popover`, `Tooltip`)**:
  - `Dialog` / modal `Drawer`: `role="dialog"`, `aria-modal="true"`, `aria-labelledby`, focus moves inside on open, trapped while open, `Escape` closes, focus returns cleanly to invoking trigger on close.
  - `Tooltip`: opens on both hover **and** keyboard focus (`focus-visible`), stays open when pointer hovers over tooltip text (WCAG 1.4.13 Content on Hover or Focus), dismissible via `Escape`, never contains interactive links or buttons (use `Popover` for interactive content).

## 5. Content, Overflow, and Internationalization Rules

Specs fail in production when tested only with three-letter English labels:
- **String expansion**: reserve capacity for +30% to +40% longer translated labels (e.g., German, French, Finnish). Define whether labels wrap cleanly (preferred for headings, table headers, and radio options) or truncate with ellipsis + accessible full-text reveal (only for constrained badges or single-line nav items).
- **Logical CSS properties**: specify `padding-inline-start`, `margin-inline-end`, `border-inline-start`, and `inset-inline-end` instead of `left`/`right` so right-to-left (`dir="rtl"`) locales mirror automatically.
- **Directional iconography**: flip directional arrows, back chevrons, and progress icons in RTL; keep universal symbols (checkmarks, search magnifiers, media play triangles, clocks) unflipped.
- **Data stability**: apply `font-variant-numeric: tabular-nums` to numeric counters, timers, badges, and price/metric cells inside components so updates never jitter neighboring columns.
