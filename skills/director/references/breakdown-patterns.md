# Breakdown patterns

Worked patterns for structuring messy multi-part requests cleanly on one agent (or preparing optional human-approved handoffs).

## Untangling a voice dump

**Messy input:**
> "Fix the double-charge bug in checkout.ts, also check if our pricing page mentions annual billing, wait actually don't deploy anything today, maybe look at redesigning the footer later, and make sure tests pass before we merge."

**Clean breakdown:**
- **T1 — Check pricing page for annual billing** | Owner: `This agent` | Depends on: `None` | Gate: `None` (read-only)
- **T2 — Fix double-charge bug in `checkout.ts` + add regression test** | Owner: `This agent` | Depends on: `None` | Gate: `None` (local code + tests)
- **T3 — Merge / deploy changes** | Owner: `User` (approval) | Depends on: `T2` passing tests | Gate: **Explicit hard lock ("don't deploy today")**
- **Parked idea:** Footer redesign (not scheduled; untouched unless requested).

Notice how the late `"don't deploy anything today"` attaches as a hard lock on `T3` and never gets buried, while the footer tangent stays cleanly parked.

## Solo execution vs. explicit delegation

| Mode | When to use | What Director outputs |
| --- | --- | --- |
| **Single agent (default)** | Always, unless the user explicitly asks to split across multiple agents or teammates. | Ordered task list for `This agent`, clear proof checks, explicit approval stops. |
| **User-approved handoff** | Only when the user explicitly asks to prepare briefs for separate people or workers. | Self-contained handoff brief per task containing: exact user words + shared hard locks, verified context/paths, missing inputs, and required proof of done. Never dispatches automatically. |

## Check-in discipline

- **Short beats exhaustive:** 3–5 lines covering what is ready now, what is blocked, and at most 3 decisions.
- **Verify before claiming done:** If summarizing progress, inspect actual local artifacts or diffs rather than repeating an earlier plan. Label anything you could not inspect as unverified.
- **Preserve user wording on constraints:** Repeat hard locks verbatim on every affected task so nothing softens during execution.
