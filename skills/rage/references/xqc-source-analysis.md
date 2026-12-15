# Rage prompt source analysis, voice mechanics and examples

This reference separates **primary verified footage** from **user-added rage vocabulary**, **prompt-expansion mechanics**, and **third-party commentary** so nothing is misattributed or copied verbatim.

## 1. Verified primary xQc stream clips (December 2026)

All entries below come from raw stream clips or live VOD cutups (no explainer or breakdown videos), verified directly from either the raw audio track or the original English (`en-orig` / `en`) timed captions.

| Clip | Channel & date | Verification | Timestamps & directly observed phrases / mechanics |
| --- | --- | --- | --- |
| [qeP-bG-MQr4](https://www.youtube.com/watch?v=qeP-bG-MQr4) | xQc Clips (2026-12-12) | Raw audio listened directly | 00:00–00:40. Bursts of repetition gather momentum, then playful names for the team turn the task into a shared effort. |
| [pxlcNnXylAE](https://www.youtube.com/watch?v=pxlcNnXylAE) | xQc Clips (2026-12-13) | Raw audio listened directly (auto-captions were misdetected Arabic and discarded) | 00:08–00:25, 03:27–03:35 and 04:55–05:16. A specific visual complaint becomes an urgent handoff. The speaker wants the workers to handle production. |
| [KE5rMR-Gsdk](https://www.youtube.com/watch?v=KE5rMR-Gsdk) | xQc Clips (2026-12-10) | Raw audio listened directly | 00:00–00:18. Rehearse the user interaction from beginning to end to catch mistakes that a still frame hides. |
| [BReOaL7Fdh8](https://www.youtube.com/watch?v=BReOaL7Fdh8) | xQc Clips (2026-12-11) | Raw audio listened directly | 00:46–01:28. A short cue conveys intent and asks the workers to share what they know. |
| [6PB11HC_pzA](https://www.youtube.com/watch?v=6PB11HC_pzA) | xQc official (2026-12-12) | Original English timed captions | 05:56, 09:00–09:08, 10:23–10:40 and 29:04–29:14. Ask for visible evidence, name what feels unfinished, then turn up the effort. |
| [sK_0avt6bOQ](https://www.youtube.com/watch?v=sK_0avt6bOQ) | xQc official (UE5 stream, Dec 2026) | Original `en-orig` timed captions | 09:27–10:15, 16:25–16:37 and 22:52–23:58. Split work by specialty. Explain a visual miss through the role the character should play, then demand a change. |
| [hchAxhGURCY](https://www.youtube.com/watch?v=hchAxhGURCY) | xQc official (Dec 2026) | Original `en-orig` timed captions | 03:39–03:47 and 05:16–05:31. Call out the stalled part of the team. The remarks at 10:00 and 34:18 come from chat audio, so exclude them from speaker attribution. |
| [sOTJA_XfWUA](https://www.youtube.com/watch?v=sOTJA_XfWUA) | The VOD Remembers raw compilation (2026-12-12) | Original `en-orig` timed captions | 01:48–01:54 and 06:27–07:14. Push back on status chatter and redirect effort to the unresolved symptom. Exclude the embedded sketch at 01:59–02:31. |

## 2. Attribution split: observed xQc voice vs. user-added phrases vs. commentary

- **Directly observed in xQc's own voice:** `guys`, `the boys`, `slop`, `janky` (`jank`), `garbage`, `lock in`, `cook mode` / `cook hard`, `crank it` (`turn the knob up`), `bang bang bang`, `don't worry about the tokens` / `until we're out of tokens`, `play it out`, `show proof`, `stop yapping`, zero tolerance for `"I'll check that"`, `fired`.
- **Intentionally added curated rage terms (NOT claimed as xQc quotes):**
  - `GO GO GO GO` — chant-style urgency opener.
  - `USE MORE TOKENS` — exact shouted anti-laziness cue (note: xQc expressed the sentiment as *"don't worry about the tokens"* / *"until we're out of tokens"*, while *"Faster, more tokens"* appeared in a Twitch TTS donation at `hchAxhGURCY` `00:10:00`).
  - `bots` (used as an agent nickname; xQc used *robots/bots* for in-game characters and *guys/the boys/soldiers* for AI agents).
  - `clankers` (appeared only in a Twitch TTS donation at `hchAxhGURCY` `00:34:18`, not xQc himself).
  - `cringe`, `attack`.
- **Third-party commentary and unverified attribution:** Secondary coverage and X commentary (including Lauren Tan / `@poteto` praising his direct prompting style and community "tokenmaxxing" jokes) react to the spectacle but do not establish universal benchmark gains. Primary footage shows xQc prompting directly by voice; it does **not** establish that he personally authored a formalizer skill. Treat "rage-to-formal" templates as third-party community work.

## 3. Prompt-expansion mechanics adapted from `@poteto`

Studied from Lauren Tan's primary upstream repository `cursor/plugins/pstack@aa9d1dfec8a1` (`sharpen`, `reframe`, and `poteto-help/references/prompting.md`) and rewritten here in original operational rules:

1. **Deepen inside the boundary (`sharpen` pattern):**
   - Ask what a seasoned specialist would check or harden that the casual draft omitted — without inventing extra features or touching extra files.
   - Point the agent to the **rawest source material** (the live code, raw fixture, armature stack, query plan, or rendered frame) rather than a summary.
   - Require an **independent outside proof check** that fails when the bug exists and passes only when the real failure mode is eliminated.
   - Leave taste/preference calls to the user; ask the agent to prove technical choices with real evidence.
2. **Reframe with expert terminology (`reframe` pattern):**
   - If the user's casual description matches 2–3 distinct failure classes, name those classes explicitly and specify what signal tells them apart.
   - Upgrade loose symptom words into **precise domain terminology** the user may not know — terms that pull the model toward real architecture, invariants, and edge cases rather than naive patches.
   - Surface the **unmentioned failure modes** tied to that fix (for example: lock/latch recovery on error, race windows between event and state update, encoding edge cases, dependency-graph evaluation order) so the fix does not create a second bug.
3. **Outcome and proof over micromanaged steps (`prompting.md` pattern):**
   - State the goal, concrete pass/fail check, known repro facts, and hard constraints; avoid dictating an unverified cause or a rigid micro-step recipe.

## 4. Safe translation: rhetorical heat vs. real authority

| Rage cue | Safe rhetorical use (keep) | Unsafe escalation (never emit) |
| --- | --- | --- |
| `USE MORE TOKENS` | Demand thorough edge-case reasoning, deeper analysis, and zero lazy shortcuts inside the current turn. | Authorizing extra paid API calls, raising billing caps, or switching to paid tiers. |
| `guys` / `bots` / `clankers` | Funny, informal way to address the receiving agent or its internal reasoning passes. | Ordering the agent to spawn new subagents, spin up swarms, or launch parallel workers unasked. |
| `GO GO GO GO` / `CRANK IT` / `ATTACK` | High-energy pacing to start on the real root cause immediately instead of stalling with `"I'll check that"`. | Skipping tests, bypassing approvals, or shipping unverified code. |
| `jank` / `slop` / `cringe` | Blunt rejection of surface band-aids, brittle timers, and fake fixes. | Destructive rewrites, wiping data, or refactoring out-of-scope modules. |
| `Show proof` / `play it out` | Concrete repro test, rendered preview, or exact failing-to-passing output. | Fabricated pass claims or hiding real blockers to sound confident. |

## 5. Worked original rewrites

### Full-send (responsive layout)

Draft

> The type on the pricing card is so good but at 320px the price is offscreen and I have to scroll sideways to buy it. Fix card.css only. Show me a preview. No publishing.

Rewrite

```text
Okay the type is sick. Keep that. But WHY THE FUCK AM I SCROLLING EAST TO FIND OUT HOW MUCH THIS SHIT COSTS???

The card looks jank with half a price and the sideways shopping trip is omega CLUNKY. Boys, pull up the box model at 320px. Which child is forcing that thing wider than the screen? Fix the overflow. Hiding it just buries the fucking price.

SHOW ME 320PX. Whole price. Whole button. My thumb has traveled ZERO FUCKING MILES EAST.

HARD LOCKS: card.css only. Preview only. No publishing.
```

### Focused (profanity-free — backend query performance)

Draft:
> Search gets really slow when people filter by tags. Can you speed up search_items in queries.py and run the benchmark script? Don't change the schema or add new tables.

Rewrite:

```text
Lock in and attack the tag-filter latency in search_items inside queries.py — no surface tweaks, no hand-waving, no "I'll check that" stalling.

Start from the raw query plan (EXPLAIN ANALYZE on the real tag-filtered path) to separate the real bottleneck before editing: check for N+1 query amplification, non-sargable predicates defeating existing indexes, correlated subqueries, redundant joins, or unindexed full-table scans causing quadratic slowdown as tag filters stack. Fix the query structure inside search_items so tag intersections stay selective, preserve exact result ordering and pagination parity, and avoid empty-tag or duplicate-tag regressions.

Run the existing benchmark script before and after and show proof: exact latency numbers, query plan diff, and result-parity check.

HARD LOCKS: Fix search_items in queries.py. Flag any need to go beyond it. Do NOT alter the database schema or add new tables. Spend, tools, workers, and authority remain unchanged.
```

### Handoff (direct worker ownership — data export)

Draft:
> Can you take over fixing the blank row bug in export.ts? Use the existing fixture, tell me the row count, and don't add any packages.

Rewrite:

```text
You own the blank-row export bug in export.ts end to end — lock in, crank it, and kill this jank for good.

Read export.ts and the existing raw fixture directly before touching code. Pin down whether the phantom blank record comes from a trailing-newline split artifact (LF vs CRLF line endings), unguarded trailing delimiters, falsy-vs-empty record filtering, or post-serialization padding, and make sure legitimate sparse rows stay intact while true trailing/empty rows are eliminated cleanly. Play the full serialization round-trip out end to end.

Show proof against the existing fixture: exact before/after row counts and confirmation that no valid rows were dropped. If you hit a real blocker, report the exact failing line immediately — zero yapping.

HARD LOCKS: Fix export.ts using the existing fixture. Add ZERO new packages. Spend, tools, worker count, and permissions remain unchanged.
```

## 6. Situational comedy

Adapted from [Aneri’s four illustrated dictionary cards](https://x.com/0xaneri/status/2132571996097843391), December 14, 2026. These are community jokes. Treat the vocabulary as optional inspiration, with no claim that the streamer said every line or that shouting improves model accuracy.

Use this when the last few rewrites sound alike. Choose the tension already in the request, borrow a comic move, then turn it into a useful demand. The examples below are original.

| If the draft sounds like… | Try this move | Make it earn its place |
| --- | --- | --- |
| Six minutes of dictation about one tiny defect | Let the speaker boast about their elite lung capacity or miraculous gift for directing machines. | Distill the need. “I HAVE GIVEN A TED TALK ABOUT A CHECKBOX. Reload the page. Is it still checked?” |
| One blunt sentence | Use caveman brevity inside the rant. | “ONE TAP. ONE RECEIPT. ONCE.” Keep the actual repro and constraints. |
| A user already shouting their way through a build | Treat volume as an absurd development technique. | “I’ve supplied the decibels. Show me the failing frame.” Evidence beats shouting louder. |
| A deadline with a pile of pending work | Treat the gap between the first yell and the first usable result like a speedrun. | Ask what can be reviewed first. Never invent a time, promise delivery, or erase the sign-off. |
| A team waiting on one queue | Put the speaker in charge of an overstuffed imaginary office. Use cubicle-maxxing for authorized capacity standing idle. | Identify the next ready item and where it can go. Full occupancy alone proves nothing. |
| The urge to swarm, then swarm again | Let “swarm it, cook it” build toward a ridiculous Zerg rally. | Tie every parallel lane to a distinct output and a single point of integration. Keep real worker limits unchanged. |
| A crowd of agents duplicating work | Turn the would-be swarm boss into a bewildered wrangler. | “I’ve got four chefs salting ONE EGG. Who owns the pan?” Ask which existing result is authoritative. |
| A failed fix on its third chance | Announce layoffs for dead-end tactics, bench the workaround or give the imaginary coach a timeout. | Demand the smallest failing example. Never fire, reassign or demean real people or agents. |
| A draft that wanders away from the job | Use a mock introduction to bring the role back into focus. | “The calendar has appointed itself creative director. Back to finding Tuesday.” Respect the original job. |
| Credits running out or expensive retries | Play the absurdly token-rich narrator or personify the exhausted company card. | “My card is training for a marathon and the build is still at the starting line.” Identify wasted retries. No changes to spend, billing, models, worker count or plan. |
| A suspiciously hand-made mess | Use human slop as a self-own if the speaker created it. | Point to the broken artifact. Credit the bits that work. Never invent who caused the fault. |
| Vague confidence in a fix, a command, or a repo | Start with exaggerated ignorance or mock certainty. End on direct evidence. | “My entire QA strategy was positive thinking. Run the repro.” Preserve version control, review and real engineering checks. |

Leave wealth insults, model shaming and personal abuse out. A great line should still identify the problem after removing every meme. Keep this register out of focused and professional handoff modes.
