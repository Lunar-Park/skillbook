# Skillbook

by Lunar Park · **23 standalone skills** for coding, design, media and working with agents. Install only what you use. The library also includes the `/align` shortcut and two aliases for `/rage` (`/xqc` and `/rage-prompt`).
100% original work. Flat folders. Concise routers. Standard-library Python tooling. Works in an empty folder or an active repo.

`Claude Code` · `Codex` · `Gemini CLI` · `OpenClaw` · `MIT License` · `Python 3.9+`

> **Agents:** read [SKILL_INDEX.md](SKILL_INDEX.md) first, then open only the single `SKILL.md` that matches the task.

---

## Start in 15 seconds (Claude Code)

One clone, one install command, one prompt. Drop `--apply` to preview first without writing anything.

```sh
git clone https://github.com/Lunar-Park/skillbook.git && cd skillbook
python3 -I tools/install_skills.py --runtime claude --apply
```

Open Claude Code (or start a fresh session so it picks up `~/.claude/skills`) and run:

```text
/rage Double-clicking Pay on slow Wi-Fi orders two couches. Can you fix it in checkout.ts and add a regression test? Leave the billing API alone.
```

Using another runtime, picking specific skills, or copying one skill into a single project?

```sh
# Codex (~/.codex/skills) or Gemini CLI (~/.gemini/skills) or shared ~/.agents/skills
python3 -I tools/install_skills.py --runtime codex --apply
python3 -I tools/install_skills.py --runtime gemini --apply

# Install just specific skills (automatically pulls required sibling skills like xqc -> rage)
python3 -I tools/install_skills.py --runtime claude --skill grill-me --skill director --skill xqc --apply

# Copy one self-contained skill directly into a project directory
python3 -I tools/install_skills.py --target ./.claude/skills --mode copy --skill grill-me --apply

# Plain shell (no script)
mkdir -p ~/.claude/skills && ln -sfn "$(pwd)/skills/grill-me" ~/.claude/skills/grill-me
```

---

## What `/rage` actually outputs

Explicit opt-in only (`/rage`, `/xqc`, or `/rage-prompt`). Stays completely dormant on normal requests until you invoke it. Silently sharpens a casual bug note with real engineering mechanics and a pass/fail proof check, delivers it at full volume, and locks every original constraint in place so volume never escalates spend, agents, or scope.

**Draft**

> Double-clicking Pay on slow Wi-Fi orders two couches. Can you fix it in checkout.ts and add a regression test? Leave the billing API alone.

**Output from `/rage`**

```text
LOCK IN. GO GO GO GO. One panicked double-click on airport Wi-Fi and checkout ships TWO COUCHES. Nobody asked for a surprise sectional. Kill this jank in checkout.ts.

Read the raw Pay handler first — NO "I'll check that" yapping. Find the actual race (async pending state set after an await, click plus form-submit double-firing, or a slow-RTT retry firing twice) and gate it with a synchronous in-flight latch BEFORE the first await. Release the latch in finally on genuine failure so a network error never bricks Pay forever. A 500ms setTimeout debounce is cringe slop that breaks at 501ms.

Show proof: a delayed-response regression test that fails today (two orders) and passes after (one order), plus clean error-recovery retry. ONE CLICK STORM. ONE COUCH. GO GO GO GO.

HARD LOCKS: Fix in checkout.ts and add a regression test. Leave the billing API alone.
```

**Boundary check** — Scope, outcomes and constraints unchanged.
Spend, tools, workers, access and authority unchanged. All approval gates remain.

---

## Try `/caveman` after `/rage`

Type `/caveman` by itself to boil down the last exchange. Give it a goal and it walks through the shortest test a person could try. No flags. Use `$caveman` in Codex.

Imagine the desktop test for the checkout bug above. Two fast clicks on slow Wi-Fi produced one order. Nobody has tested mobile or shipped the fix. Ask `/caveman Did we ship?`

```text
NO. NOTHING SHIPPED.
ME HAMMER PAY TWICE ON DESKTOP.
ONE COUCH.
NO SURPRISE SECTIONAL.
MOBILE STILL UNTESTED.
```

The voice lasts one reply unless you ask to keep it going. [Read the skill](skills/caveman/SKILL.md).

## When the fire dies down

Try `/bonk` after a long session. It gives you one sleepy, lowercase caveman reply. Use `$bonk` in Codex. It works on its own.

> You spent six months building a tool that saves two minutes a day.

```text
two minute.
many day.
many minute.
```


Need someone to check the phone? Try `/comms Draft a brief for mobile QA. No sends or code changes.`

> Desktop passed. In the mobile simulator, double-tap Pay before the mock response returns. Report the revision, request count and order count. Leave the code untouched. One couch, please.

---

## Quick examples across the library

### Empty-folder workflow skills (`/grill-me`, `/director`, `/extract`, `/audit`, `/level-up`, `/align`)

Every workflow skill works in a completely empty directory with zero scaffolding, config files, or external frameworks:

- **`/grill-me`** — asks **one** dependency-ordered question per turn (labelled recommendation on design trade-offs, neutral on facts), separates Confirmed / Tentative / Open Questions, stops immediately on `"stop"`, and outputs a Decision Brief in chat.
- **`/director`** — turns a messy multi-part prompt (*"fix checkout.ts, check pricing page, hold off deploying today, maybe redesign footer later"*) into ordered tasks, single-agent ownership, dependencies, hard locks attached to every affected step, approval gates, and a 3–5 line check-in — never implicitly spawning agents or sending messages.
- **`/extract`** — takes **only** notes or file paths you explicitly supply, scrubs keys/tokens/URLs/emails/paths via standalone `scripts/extract_draft.py`, deduplicates against optional `--skills-dir`, and stages a `pending-review` draft without scanning accounts or auto-installing.
- **`/audit` + `/level-up`** — `/audit` scores real workspace/workflow reliability (`X/100`, strictly read-only, evidence-or-zero); `/level-up` picks the single highest-impact bottleneck, walks the autonomy ladder from **delete first** before automating, and proves the before/after gain.
- **`/align` + `true-north` + `qa-review`** — `/align` (explicit standalone shortcut reusing `true-north`) compares real files/diffs against your original asks in an Alignment Matrix (`Met` / `Partial` / `Missed` / `Drifted`); `qa-review` compares built outputs against references and enforces matched retests.

### Clean-room Design, Media, Web Motion & Lint Hygiene

- **Visual Design, Systems, Slides & UX:** [`brand-and-visual-design`](skills/brand-and-visual-design/SKILL.md) (brand direction, visual composition, banners), [`design-systems`](skills/design-systems/SKILL.md) (W3C DTCG / CSS primitive→semantic→component tokens), [`slide-decks`](skills/slide-decks/SKILL.md) (one-claim-per-slide narrative decks), [`ui-ux-craft`](skills/ui-ux-craft/SKILL.md) (accessible UI styling + WCAG 2.2 AA evaluation).
- **Audio, Media & Motion Video:** [`music-prompting`](skills/music-prompting/SKILL.md) (model-agnostic music briefs & section-tagged lyrics), [`media-asset-prep`](skills/media-asset-prep/SKILL.md) (license verification + offline FFmpeg/EBU R128 prep & color recovery), [`web-motion-video`](skills/web-motion-video/SKILL.md) (deterministic `t -> state` browser motion graphics, reusable components, headless frame-step renders).
- **Code Hygiene:** [`js-ts-lint-hygiene`](skills/js-ts-lint-hygiene/SKILL.md) (catching LLM-generated JS/TS code slop and integrating existing ESLint, Oxlint, Biome, and TypeScript checks cleanly in CI).

---

## Catalog

### Workflow, Planning & Prompting

| Skill | Invocation | Reach for it when | Depth |
| --- | --- | --- | --- |
| [rage](skills/rage/SKILL.md) | `explicit` (`/rage`) | Rewriting a draft prompt with loud cadence, sharper domain mechanics, and strict hard locks | Voice notes + examples |
| [bonk](skills/bonk/SKILL.md) | `explicit` (`/bonk`) | A quiet, funny update that keeps the facts intact | Standalone |
| [caveman](skills/caveman/SKILL.md) | `explicit` (`/caveman`) | Cut a long update down to the facts or turn a goal into a tiny human walkthrough | Standalone |
| [xqc](skills/xqc/SKILL.md) | `explicit` (`/xqc`) | Opt-in alias invoking `rage` with identical boundaries | Alias (`requires: rage`) |
| [rage-prompt](skills/rage-prompt/SKILL.md) | `explicit` (`/rage-prompt`) | Legacy opt-in alias invoking `rage` | Alias (`requires: rage`) |
| [grill-me](skills/grill-me/SKILL.md) | `auto` (`/grill-me`) | Stress-testing an idea one question at a time into a crisp Decision Brief (empty-folder ready) | Interview guide |
| [director](skills/director/SKILL.md) | `auto` (`/director`) | Turning messy multi-part prompts into tasks, ownership, dependencies, approvals, and a check-in | [Dispatch](skills/director/references/dispatch.md) · [Huddle](skills/director/references/huddle.md) · [Playcall](skills/director/references/playcall.md) |
| [extract](skills/extract/SKILL.md) | `auto` (`/extract`) | Turning explicitly supplied notes into a redacted, deduped `pending-review` skill draft | Standalone `extract_draft.py` + guide |

### Working with agents

| When you need to… | Use | Result |
| --- | --- | --- |
| Brief a teammate while keeping the job | [`/comms`](skills/comms/SKILL.md) | A precise request or result |
| Hand the whole job to a fresh session | [`/baton`](skills/baton/SKILL.md) | A checkpoint the new owner can verify |
| Change direction mid-project | [`/audible`](skills/audible/SKILL.md) | A map of affected work, with an [optional offline check](skills/audible/references/coverage.md) |
| Figure out where a project went sideways | [`/halftime`](skills/halftime/SKILL.md) | The turning point, evidence and next play |

Each works in one chat. Contacting teammates or starting workers needs separate permission and the right tools.

### Quality, Reliability & Research

| Skill | Invocation | Reach for it when | Depth |
| --- | --- | --- | --- |
| [audit](skills/audit/SKILL.md) | `auto` (`/audit`) | Read-only, evidence-based reliability audit across Context, Tools, Verification, and Maintenance | Scoring rubric |
| [level-up](skills/level-up/SKILL.md) | `auto` (`/level-up`) | Choosing one high-impact workflow fix at the lowest autonomy (delete first) and proving the gain | Improvement ladder |
| [true-north](skills/true-north/SKILL.md) | `auto` | Comparing a checkpoint against original session asks, corrections, and constraints to catch drift | Drift rubric + matrix |
| [align](skills/align/SKILL.md) | `explicit` (`/align`) | Short standalone entry point reusing `true-north`'s Alignment Matrix without auto-trigger overlap | Standalone shortcut |
| [qa-review](skills/qa-review/SKILL.md) | `auto` | Checking finished code, UI, web, 3D, or video outputs against references with matched retests | 4 domain QA guides |
| [research](skills/research/SKILL.md) | `auto` | Source-checked synthesis with explicit uncertainty and verified links | Core router |

### Visual Design, Systems, Slides & UX

| Skill | Invocation | Reach for it when | Depth |
| --- | --- | --- | --- |
| [brand-and-visual-design](skills/brand-and-visual-design/SKILL.md) | `auto` | Brand identity/voice direction, visual composition hierarchy, and social/web/hero banners | Brand + banner guides |
| [design-systems](skills/design-systems/SKILL.md) | `auto` | Three-layer design token architecture (W3C DTCG / CSS variables), scales, themes, and component specs | Tokens + component specs |
| [slide-decks](skills/slide-decks/SKILL.md) | `auto` | Structuring pitch decks, technical talks, or HTML/Markdown presentations with clear argument flow | Narrative + layout guide |
| [ui-ux-craft](skills/ui-ux-craft/SKILL.md) | `auto` | Styling accessible UI components (CSS/Tailwind, dark mode) and running WCAG 2.2 AA UX evaluations | Styling + UX eval guides |

### Audio, Media, Motion Video & Code Hygiene

| Skill | Invocation | Reach for it when | Depth |
| --- | --- | --- | --- |
| [music-prompting](skills/music-prompting/SKILL.md) | `auto` | Turning a musical brief and optional section-tagged lyrics into a portable structured music prompt | Prompt structure guide |
| [media-asset-prep](skills/media-asset-prep/SKILL.md) | `auto` | Verifying media licenses/attribution and prepping local audio/video/images via FFmpeg & color fixes | Licensing + grading guides |
| [web-motion-video](skills/web-motion-video/SKILL.md) | `auto` | Designing deterministic HTML/CSS/SVG/Canvas motion graphics, reusable components, and headless renders | Timing + render QA guides |
| [js-ts-lint-hygiene](skills/js-ts-lint-hygiene/SKILL.md) | `auto` | Catching JS/TS code slop and integrating ESLint, Oxlint, Biome, and TypeScript cleanly in CI | Anti-slop + integration guides |

---

## Layout & local tooling

```text
skills/<name>/SKILL.md          One flat folder per skill (optional references/, scripts/, agents/)
tools/install_skills.py         Dry-run-first installer (symlink or atomic copy, auto-resolves requires)
tools/lint_skills.py            Validates frontmatter, links, explicit-only flags, and secret patterns
tools/build_index.py            Regenerates SKILL_INDEX.md, catalog.json, and SOURCES.md
tools/tests/                    Self-contained standard-library unittest suite (Python 3.9+)
SKILL_INDEX.md · catalog.json   Generated routing table and machine-readable catalog
```

Run the checks locally:

```sh
python3 -I -B tools/lint_skills.py
python3 -I -B tools/build_index.py --check
python3 -I -B -m unittest discover -s tools/tests -v
```

### Keeping private skills out of git

Add personal skills under `skills/_*` or `skills/*.local`, or set `metadata.scope: local` (or ignore paths in `.git/info/exclude`). The index builder, linter, and installer automatically skip ignored, symlinked, and `scope: local` folders.

---

## License & Attribution

MIT License — see [LICENSE](LICENSE). All 26 skill folders are original Lunar Park work with zero bundled third-party code or imported packs; upstream inspiration credits are recorded separately in [NOTICES.md](NOTICES.md) and [SOURCES.md](SOURCES.md).
