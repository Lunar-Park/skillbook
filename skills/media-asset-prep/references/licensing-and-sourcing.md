# Licensing and Sourcing Reference

Treat media rights as build dependencies: every external image, clip, sound, icon, or font needs a verified license on its canonical source page and a matching entry in the project attribution log before it enters a timeline.

## 1. Open and Stock License Decision Matrix

| License / Terms | Commercial Use | Crop / Composite / Edit | Attribution Required | Copyleft / Share-Alike | Key Pitfalls & Checks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CC0-1.0` / Public Domain | Yes | Yes | No (optional courtesy) | No | Does **not** automatically clear trademarked brands, recognizable private individuals, or artwork shown inside a photo. |
| `CC-BY-4.0` (or `3.0`) | Yes | Yes | **Yes** (TASL format + note changes) | No | Must include title, author, source link, license link, and indicate if modified. |
| `CC-BY-SA-4.0` | Yes | Yes | **Yes** | **Yes** | Derivative work generally inherits Share-Alike obligation; avoid mixing into closed commercial videos unless cleared. |
| `CC-BY-NC-4.0` | **No** | Yes | **Yes** | No | Non-commercial includes monetized channels, client work, product marketing, and paid courses. Block for commercial deliverables. |
| `CC-BY-ND-4.0` | Yes | **No** | **Yes** | No | Cropping, color grading, looping, or compositing into a video counts as a derivative work. Unusable for edited video timelines. |
| `MIT` / `ISC` / `Apache-2.0` | Yes | Yes | **Yes** (retain copyright & license notice) | No | Common for icon packs (SVG) and shader/asset libraries. Include license text in `CREDITS.md` or `LICENSES/`. |
| `OFL-1.1` (SIL Open Font License) | Yes | Yes (embedding & subsetting allowed) | **Yes** (copyright notice if redistributing font files) | Derivatives must stay OFL | Never sell standalone font files; respect Reserved Font Names if modifying glyph files. Embedding in rendered video/PDF/web is permitted. |
| Commercial Royalty-Free Stock | Per plan | Per plan | Usually no (check seat/tier) | No | Verify print/broadcast/merch impression caps, single-project vs multi-project seat rules, and archival of the license receipt. |
| Editorial-Only Stock | **Editorial news/commentary only** | Restricted | Often required | No | Never use in advertising, product demos, promos, or endorsements. |

## 2. Asset-Type Sourcing Checklist

### Photos and Video Footage
- Check for **model releases** (identifiable people) and **property releases** (private architecture, recognizable trademarks, logos, packaging) whenever the output is commercial.
- Prefer highest-resolution unwatermarked originals (`ProRes`, high-bitrate `MP4`, lossless `PNG`, or high-quality `JPEG`) from canonical repositories rather than re-compressed social downloads.
- Verify aspect ratio and frame rate before committing so heavy upscaling or awkward cropping is avoided.

### Music and Sound Effects
- Distinguish **composition rights** (songwriter/publisher) from **master recording rights** (performer/label) — both must be cleared.
- Even on open-license tracks, verify whether the creator registered the audio with automated Content ID / fingerprinting systems; document the canonical license URL and proof of download date to resolve false claims quickly.
- Check whether loops require attribution in video descriptions or end credits (`CC-BY`).

### Icons and Vector Graphics
- Prefer clean, MIT/ISC/Apache-2.0/CC0 SVG icon sets with consistent stroke width and `viewBox` coordinates.
- Confirm you do not strip required license notices when bundling an icon set's raw SVG source in a public repository.
- Avoid grabbing brand logos from random icon aggregators; brand marks carry trademark usage guidelines independent of copyright.

### Fonts
- Confirm the font license (`OFL-1.1`, `Apache-2.0`, `MIT`, or commercial desktop/webfont seat) before embedding or distributing `@font-face` files.
- Keep local `.woff2` or `.ttf` files inside the project's asset folder for deterministic offline rendering rather than relying on live CDN fetches that can change metrics or fail offline.

## 3. Canonical Verification Protocol

Never rely on search engine license filters alone — search crawlers routinely mislabel scraped assets.

1. Open the **canonical hosting page** (original repository, museum/archive record, stock item page, or font foundry page).
2. Confirm the exact SPDX identifier or license link, version number, and author/rights holder name.
3. Capture the retrieval date, exact URL, and any license receipt/ID if commercial stock.
4. Immediately log the asset before placing it in `prepped/`.

## 4. Attribution Manifest & Credits Templates

### Machine-Readable Ledger (`assets-manifest.json`)
```json
{
  "project": "explainer-v1",
  "assets": [
    {
      "id": "bg-city-rain",
      "type": "video",
      "local_raw": "raw/bg-city-rain.mp4",
      "local_prepped": "prepped/bg-city-rain-1080p30.mp4",
      "title": "Rain on Downtown Street at Dusk",
      "author": "A. Rivera",
      "source_url": "https://example.org/media/12345",
      "license": "CC-BY-4.0",
      "license_url": "https://creativecommons.org/licenses/by/4.0/",
      "modifications": "Trimmed to 12s, conformed to 1920x1080 30fps CFR, mild contrast lift",
      "attribution_required": true,
      "retrieved_utc": "2026-04-12"
    }
  ]
}
```

### Human-Readable Credits (`CREDITS.md` — TASL Format)
Follow **TASL** (Title, Author, Source, License) plus a brief note of modifications for every `CC-BY` asset:

```markdown
## Media Credits

- **"Rain on Downtown Street at Dusk"** by A. Rivera — [Source](https://example.org/media/12345), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Modified: cropped to 16:9, conformed to 30 fps, color balanced.
- **Inter** typeface by Rasmus Andersson — [Source](https://rsms.me/inter/), licensed under [SIL OFL 1.1](https://openfontlicense.org/).
```

## 5. Ingestion Red Flags (Stop Immediately)

Reject and replace any candidate asset that shows:
- Missing author or unverified "free wallpaper / free sound" repost site with no provenance.
- Ambiguous phrases like "free for personal use" or "royalty-free*" without readable terms.
- Visible stock watermarks, burned-in subtitles, or cropped attribution bars.
- `CC-BY-ND` on any asset you intend to crop, grade, overlay, trim, or loop.
- `CC-BY-NC` on any monetized, branded, promotional, or paid-client deliverable.
