# UX Evaluation

Use this reference to audit an existing web, mobile, or desktop interface for usability friction, WCAG 2.2 AA accessibility defects, keyboard/focus failures, and missing edge states.

## 1. Heuristic Usability Inspection

Walk the primary user task end-to-end and test against high-leverage usability heuristics:

1. **Visibility of system status**: does every action confirm receipt within ~100ms (pressed state, optimistic update, or subtle pending state)? Do operations taking > 1s show progress or clear status without freezing the UI? Are unsaved edits unmistakable?
2. **Match with user mental model**: do labels, categories, and workflows mirror the user's domain language rather than internal database tables or engineering jargon?
3. **User control and freedom**: can users easily cancel, step back, undo destructive/bulk actions, or dismiss overlays without losing typed form data?
4. **Consistency and standards**: do primary actions, destructive buttons, icons, and navigation behave identically across screens? Are clickable elements visually distinct from static badges?
5. **Error prevention**: does the UI prevent mistakes before validation fires (sane defaults, clear input formatting hints, disabled impossible date ranges, confirmation friction proportional to irreversibility)?
6. **Recognition over recall**: are selected filters, active workspace/account context, field labels, and keyboard shortcuts visible where needed rather than hidden in memory?
7. **Signal-to-noise and progressive disclosure**: are rarely used settings tucked behind secondary drawers or expandable sections so primary tasks stay obvious?

## 2. WCAG 2.2 AA High-Signal Audit Checklist

Test these criteria directly—they catch the overwhelming majority of real-world accessibility failures:

| Criterion | Requirement | Common Failure to Catch |
| --- | --- | --- |
| **1.1.1 Non-text Content** | Informative images/icons have concise alt text or `aria-label`; decorative SVGs use `aria-hidden="true"`. | Icon-only close, edit, or sort buttons announced simply as "button". |
| **1.4.1 Use of Color** | Status, errors, active tabs, and links never rely on hue alone. | Red input border with no error text/icon; inline links distinguished only by faint color shift. |
| **1.4.3 / 1.4.11 Contrast** | Text >= `4.5:1` (`3:1` for >= 24px or >= 18.66px bold); UI borders, icons, focus rings >= `3:1`. | Pale placeholder-gray input borders (`1.8:1`), low-contrast muted text in dark mode, light button text over pastel fills. |
| **1.4.4 / 1.4.10 Resize & Reflow** | Clean layout at `200%` zoom and `320 CSS px` width with zero horizontal page scroll (except two-dimensional tables/maps). | Fixed pixel container widths, clipped buttons inside fixed-height headers, overlapping modals. |
| **2.1.1 / 2.1.2 Keyboard** | Every interactive control operable by keyboard alone; zero keyboard traps. | Clickable `<div>`/`<span>` rows, hover-only action menus, custom dropdowns ignoring `Escape`/arrows. |
| **2.4.7 / 2.4.11 Focus Visible & Not Obscured** | Visible focus indicator on every tabbable element; sticky headers, toolbars, or cookie banners never completely cover the focused item. | `outline: none` resets; `scroll-margin-top` missing under sticky headers so focused inputs slide underneath. |
| **2.5.7 Dragging Movements** | Any drag-and-drop (kanban, reordering, sliders) provides a single-pointer alternative. | Sortable list with no "Move up / Move down" buttons or keyboard/menu reorder option. |
| **2.5.8 Target Size (Minimum)** | Pointer targets >= `24x24 CSS px` (or sufficient spacing from neighboring targets); `44x44px` recommended on touch. | Tiny `14x14px` dismiss "x" buttons tightly clustered inside chips or compact table rows. |
| **3.3.1 / 3.3.3 / 3.3.7 Errors & Redundant Entry** | Plain-language error message naming the field and fix; multi-step flows do not force re-typing previously submitted values. | Generic "Invalid input" toast at top of screen; clearing password/form fields on failed submit. |
| **4.1.2 / 4.1.3 Name, Role, Value & Status** | Accurate ARIA states (`aria-expanded`, `aria-checked`, `aria-current`) and polite live regions (`role="status"`) for async updates. | Filter result counts, saved toasts, or inline validation banners updating silently for screen readers. |

## 3. Keyboard Walkthrough Protocol

Put the mouse aside and execute this exact sequence on every screen:
1. Press `Tab` from the top of the document: verify logical top-to-bottom, start-to-end visual focus order and a working "Skip to main content" link on multi-nav pages.
2. Activate controls with `Enter` (links, buttons) and `Space` (buttons, checkboxes).
3. Open menus, tabs, dialogs, and comboboxes: verify `Arrow` navigation where applicable, `Escape` dismissal, and clean focus restoration back to the triggering control.
4. Scroll to the middle of the page and `Shift+Tab` upward: verify sticky navbars never obscure the focused control (`scroll-margin-top` set on anchors and form controls).

## 4. Five-State Resilience Audit

Inspect every page, card, list, and async widget across all five states:

1. **Ideal**: realistic multi-line data, varied aspect-ratio avatars/thumbnails, natural variation in row density.
2. **Empty**: distinguish **first-time empty** (explains what belongs here + single primary creation CTA) from **zero-search/filter results** (states active filter cause + one-click "Clear filters" reset).
3. **Loading**: delay skeletons or spinners ~200-300ms so fast responses do not flash; match final component geometry so Cumulative Layout Shift stays near zero; disable duplicate destructive submissions while preserving user context.
4. **Error**: explain what failed in plain language, keep every user-entered value intact, and offer a direct recovery action ("Retry", "Download local backup", "Adjust date range"). Never expose raw stack traces or dead-end modal loops.
5. **Stress / Extreme**: test 80-character unspaced strings/URLs (`overflow-wrap: anywhere` / `min-w-0`), zero vs. 500 items, slow/flaky network double-clicks, `320px` narrow mobile width, `200%` text zoom, dark mode, and `prefers-reduced-motion: reduce`.

## 5. Severity-Ranked Audit Output Format

Always deliver audit findings as an actionable, prioritized report rather than vague commentary:

- **Critical (P0)**: blocks core task completion, causes data loss, or fails WCAG 2.2 Level A/AA outright (inaccessible keyboard flow, invisible focus, severe contrast failure, missing error recovery).
- **Major (P1)**: causes repeated user hesitation, misleading affordances, broken mobile reflow, missing empty/loading states, or partial accessibility friction.
- **Minor (P2)**: visual alignment polish, microcopy tightening, spacing consistency, or subtle dark-mode border refinement.

Format each finding with five concrete columns:
`Severity | Location / Component | Criterion (Heuristic or WCAG SC) | User Impact | Concrete Remediation`
