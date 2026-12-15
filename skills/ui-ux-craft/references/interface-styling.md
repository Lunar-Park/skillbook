# Interface Styling

Use this reference when implementing or refining application screens, interactive components, dark mode, and responsive layouts with modern CSS or Tailwind CSS.

## 1. Visual Hierarchy and Spatial Rhythm

Great application UIs feel calm and immediate because hierarchy does the heavy lifting without decorative noise.

- **Nested proximity rule**: `inner padding <= sibling gap <= section gap`. Tightly pack a label with its value (`4px`), separate fields inside a form (`16px`), and separate distinct sections (`32-48px`) on a `4px`/`8px` rhythm.
- **Three-step ink scale**: establish clear luminance separation between primary ink (titles, core values), secondary ink (labels, supporting descriptions, still >= 4.5:1), and hairline borders. Avoid five nearly identical shades of mid-gray.
- **Typographic restraint**:
  - Limit each view to 2-3 font weights (regular, medium, semibold) and clear size steps.
  - Constrain narrative prose to `55ch-75ch` (`max-w-prose`) for comfortable scanning.
  - Apply `font-variant-numeric: tabular-nums` (Tailwind `tabular-nums`) to tables, counters, timestamps, prices, and progress readouts so columns stay rock-steady when numbers change.
- **Quiet surfaces over heavy boxes**: separate regions with background luminance shifts and `1px` low-opacity borders rather than thick drop shadows around every widget. Save solid brand-accent fills for one clear primary CTA per view or modal.

## 2. Modern CSS and Tailwind Layout Patterns

- **Flex and Grid overflow trap**: flex and grid children default to `min-width: auto`, which breaks `text-overflow: ellipsis` and blows out narrow viewports. Always add `min-w-0` (`min-width: 0`) on wrapping containers that hold truncated text or responsive charts.
- **Viewport height safety**: use `min-h-dvh` or `min-h-svh` instead of `h-screen` (`100vh`) so mobile browser address bars do not clip sticky bottom actions.
- **Container queries for reusable blocks**: style cards, sidebars, and metric tiles against `@container` width rather than global media queries so the same component adapts seamlessly inside a 320px drawer or a 1200px main column.
- **Stable scrollbars**: add `scrollbar-gutter: stable` on primary scrollable containers so opening a modal or toggling content height never jerks the page horizontally.
- **Focus-visible rings that survive High Contrast mode**:
  ```css
  .interactive:focus-visible {
    outline: 2px solid var(--focus-ring);
    outline-offset: 2px;
  }
  ```
  In Tailwind, pair `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-600` (never bare `outline-none` without a high-contrast replacement). Avoid relying exclusively on `box-shadow` rings, which disappear under Windows Forced Colors unless paired with a transparent outline fallback.
- **Motion discipline**: animate GPU-composited `transform` and `opacity` only (`120-200ms` snappy ease-out); avoid animating `height`, `width`, `top`, or `left`. Gate non-essential animations with `@media (prefers-reduced-motion: no-preference)` or Tailwind `motion-safe:` / `motion-reduce:`.

## 3. Dark Mode Calibration

Dark interfaces fail when pure `#000000` is paired with `#ffffff` text (causing halation) or when light-mode shadows vanish into darkness.

- **Set native chrome parity**: declare `color-scheme: light dark` (or `color-scheme: dark` on dark theme roots) so scrollbars, date pickers, and native form controls harmonize automatically.
- **Stepped neutral grounds**: use a deep charcoal or slate canvas (e.g., `#0b0f14` / `slate-950`), step slightly lighter for cards (`#111827` / `slate-900`), and lighter still for popovers and dialogs (`#1e293b` / `slate-800`) paired with subtle `1px` `rgba(255,255,255,0.08-0.14)` borders.
- **Soften ink and accents**: prefer off-white primary ink (`#f1f5f9` / `slate-100`) and slightly brighter, less hyper-saturated accents that maintain >= 4.5:1 text contrast without vibrating against dark surfaces.
- **Images and avatars**: add a faint inner border (`ring-1 ring-inset ring-white/10`) around dark thumbnails/avatars so edges stay crisp, and tone down glaring pure-white screenshots slightly when appropriate.

## 4. Production Component Patterns

### Forms and Validation
- Always render a visible `<label>` bound with `htmlFor`/`for`; never rely on placeholder text as a label (it vanishes as soon as typing begins and usually fails contrast).
- Connect helper text and validation errors using `aria-describedby`, setting `aria-invalid="true"` only after interaction/submit fails.
- Validate on blur or submit (then clear errors live as the user fixes them)—never scold users with red errors on the first character typed.
- Avoid silently disabling the submit button with no explanation; either allow submit and focus the first invalid field (with an accessible summary banner for long forms), or display clear inline requirements beside the button.

### Dialogs and Drawers
- Prefer native `<dialog>` (opened via `showModal()`) or a vetted accessible primitive that sets `role="dialog"`, `aria-modal="true"`, and `aria-labelledby`.
- Move focus into the dialog on open (first interactive control, or the dialog container/heading if content is purely informational), trap `Tab` inside, close on `Escape`, and restore focus to the invoking trigger on close.
- For destructive confirmations, label the button with the exact verb and object ("Delete 3 invoices") rather than generic "Confirm" or "OK", and place initial focus on the safe cancel option or container rather than the destructive action.

### Data Tables
- Use semantic `<table>`, `<thead>`, `<th scope="col">`, and `<tbody>`. Never rebuild tabular data out of nested `<div>` grids without full grid keyboard support.
- Left-align text columns, right-align numeric/currency columns with `tabular-nums`, and keep row vertical alignment consistent (`align-middle` or `align-top` for multi-line descriptions).
- Wrap wide tables in a focusable scroll region (`overflow-x-auto`, `tabindex="0"`, `aria-label="..."`) with sticky headers (`sticky top-0`) and a subtle edge shadow cue when horizontally scrollable. On narrow mobile viewports, hide non-critical secondary columns or switch to cleanly structured key-value cards.
- Expose sort state programmatically via `aria-sort="ascending" | "descending" | "none"` on `<th scope="col">` with a real `<button>` inside the header cell.

### Action Hierarchy and Touch Ergonomics
- Enforce one primary visual button per toolbar or dialog; demote secondary choices to subtle outline or ghost styling.
- Keep clickable targets at least `24x24 CSS px` (WCAG 2.2 AA minimum) and target `40-44px` on touch controls, separating adjacent icon buttons by at least `8px` to prevent mis-taps.
