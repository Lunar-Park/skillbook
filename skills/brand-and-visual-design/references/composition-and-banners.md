# Composition and Banners

Use this reference to critique visual layouts and engineer marketing, social, website hero, display ad, and print banners that communicate instantly and survive real-world cropping.

## 1. First-Principles Composition

### Single Focal Anchor
A viewer's eye needs an unmistakable entry point within half a second. Establish **one** primary anchor through scale contrast (2.5x+ difference over secondary elements), tonal contrast, or isolation in negative space. When a headline, hero illustration, badge burst, and giant button all shout at equal visual weight, nothing wins.

### Reading Geometry and Balance
- **Z-pattern**: suited to sparse marketing banners, hero sections, and display ads (top-left brand mark or hook -> top-right visual cue -> diagonal sweep through focal imagery -> bottom-right CTA or anchor).
- **F-pattern / left-anchored grid**: suited to text-heavier editorial cards and feature announcements where scanning starts along a strong vertical left edge.
- **Asymmetrical balance**: more dynamic than dead-center symmetry for editorial and product banners; counter a heavy visual mass on one side with crisp typographic hierarchy and generous negative space on the opposite side.
- **Centered symmetry**: reserve for formal announcements, single-statement posters, or square cards where the subject sits cleanly on axis.

### Gestalt Grouping and Alignment
- **Proximity beats boxes**: place related items (eyebrow + headline + short subhead) tight together and separate unrelated groups (headline block vs. CTA or logo) with at least 2x that internal gap. Avoid wrapping every group in heavy card borders.
- **Hard alignment discipline**: every element must share an invisible vertical or horizontal alignment line with at least one other element. Never center a headline above left-aligned body copy on the same narrow column.
- **Active negative space**: keep 30-45% of the banner uncluttered. Empty canvas frames the subject and creates perceived authority; cramming edge-to-edge reads as low-trust discount clutter.

### Text Legibility Over Photography and Gradients
Never place naked text directly across busy highlights or high-frequency foliage/faces:
1. **Find or build quiet zones**: crop or extend photography so clean sky, wall, or shallow depth-of-field sits behind typography.
2. **Use eased directional scrims**: apply a multi-stop linear gradient from the text edge fading smoothly to transparent (for example, dark `rgba(10,12,16,0.78)` at 0%, `0.42` at 45%, `0` at 80%) rather than a harsh uniform gray rectangle.
3. **Verify worst-case pixel contrast**: measure contrast against the **brightest** pixel behind light text (or darkest pixel behind dark text) to guarantee >= 4.5:1 for standard copy and >= 3:1 for display headlines (>= 24px or >= 18.66px bold).

## 2. Three-Element Banner Architecture

Most banners fail by trying to act as a brochure. Restrict the canvas to three roles:
1. **Hook**: 3-7 words stating the concrete claim or offer. Cut filler adjectives.
2. **Anchor**: one product visual, portrait, graphic motif, or proof metric that makes the hook tangible.
3. **Signature / CTA**: one brand lockup and, when clickable, one unmistakable action label ("Start free audit", "Read the report").

Drop secondary URLs, legal paragraphs, social icon strips, and competing secondary offers unless legally required (in which case set compliance text cleanly in a quiet corner at minimum readable size).

## 3. Channel Specifications and Safe Zones

Always design inside the safe zone so platform overlays, avatars, timestamps, or responsive crops never slice headlines or faces.

| Channel / Format | Master Size (px) | Aspect | Safe-Zone & Crop Rules |
| --- | --- | --- | --- |
| Website Hero | `1920x1080` / responsive | `16:9` (desktop) | Keep headline and primary subject clear of top sticky nav (72-96px) and above the fold (~640-760px height); verify focal point survives narrow mobile portrait crop (`9:16` / `4:5`). |
| Open Graph / Link Card | `1200x630` | `1.91:1` | Keep all text and marks inside a centered `1040x530` box (`>= 80px` horizontal, `>= 50px` vertical margin); test center `1:1` crop for platforms that square-crop previews. |
| Social Square | `1080x1080` | `1:1` | Minimum `80px` outer margin (`920x920` safe interior). |
| Social Portrait Feed | `1080x1350` | `4:5` | Minimum `80px` outer margin; check that key focal anchor still reads if cropped to `1:1` center on profile grids. |
| Stories / Vertical Short Cover | `1080x1920` | `9:16` | Reserve top `250px` (~13%) for profile bar, bottom `380px` (~20%) for captions/CTA pills, and right `140px` edge for reaction buttons. Safe core: `900x1290`. |
| YouTube Thumbnail | `1280x720` | `16:9` | Never place text or key detail in the bottom-right corner (`~220x80px`) covered by the duration badge; design to read cleanly at `320px` feed width. |
| YouTube Channel Art | `2560x1440` | `16:9` | All essential text and logo must stay inside the central `1546x423` universal safe strip visible on mobile and desktop; background art bleeds to `2560x1440` for TV. |
| Display Ad Set | `728x90`, `300x250`, `160x600`, `320x50` | Varied | Add a subtle `1px` border on white/light banners so the ad separates cleanly from white publisher pages; limit `320x50` mobile bars to mark + 3-4 words + button. |

### Print Banners, Posters, and Roll-Ups
- **Color space**: convert final artwork to CMYK (or vendor-specified ICC profile such as Coated FOGRA39 / GRACoL). Neon sRGB greens, blues, and oranges shift duller in CMYK—proof early.
- **Rich black vs. pure black**: use rich black (e.g., `C40 M30 Y30 K100`, respecting printer total ink limit <= 280-300%) for large solid black backgrounds so they do not print muddy gray; use pure `K100` (`C0 M0 Y0 K100`) only for body text and fine lines to avoid multi-plate registration blur.
- **Resolution by viewing distance**:
  - Hand-held flyers/cards (0.3-0.5 m): **300 DPI** at 100% print size.
  - Posters / trade-show roll-ups (1-3 m): **150 DPI** at 100% print size.
  - Large outdoor banners / billboards (5+ m): **72-100 DPI** at full size (keep text and logos vector PDF/EPS whenever possible).
- **Bleed and safe margin**: extend background imagery/color **3 mm (0.125 in)** beyond trim on standard print pieces (25-50 mm hem/pocket allowance on vinyl banners with grommets); keep vital copy at least **6-12 mm** inside the trim edge (and clear of bottom roll-up cassette clamp zones, typically bottom 100-150 mm).

## 4. Four-Step Composition Critique Protocol

Before delivering or approving any graphic, run all four checks in order:
1. **Squint / blur test**: blur the canvas (or zoom out heavily). Can you count 2-3 clear tonal masses and immediately point to Focal Point #1, #2, and #3? If everything merges into mid-tone mush, increase scale and value separation.
2. **25% thumbnail test**: view at a quarter width. If the headline requires leaning in, enlarge display type, shorten the copy, or strengthen figure-ground contrast.
3. **Edge and crop stress test**: overlay the channel's exact safe-zone mask (or print bleed/trim lines). Shift any text, logo, or eye-line that kisses an unsafe edge.
4. **Grid and clutter audit**: trace alignment lines across every block. Remove every decorative badge, divider line, or extra font weight that does not actively improve comprehension.
