---
name: level-up
description: "Identify the single highest-impact improvement to a workflow or project, choose the lowest autonomy that solves it (deleting unneeded work before automating), and prove the gain with a concrete before/after check. Works in any folder with zero special repo layout."
argument-hint: "[pain point, audit finding, or workflow to improve]"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Level Up

Pick **one** constraint worth fixing right now, solve it at the **lowest autonomy that works**, and prove the improvement with a measurable check. Works immediately in any repository or an empty folder — no special config files, registries, or operating framework required.

## 1. Locate the real bottleneck

Read whatever real evidence exists first: a recent `/audit` scorecard, failing test output, repetitive shell commands, or the user's stated friction. If starting in an empty folder with only a vague goal ("make my workflow faster"), ask **one** focused question to pinpoint the most frequent or costly failure before proposing anything.

Ignore cosmetic polish while a recurring reliability or time sink remains open.

## 2. Delete before automating

Always walk the autonomy ladder from the bottom up and stop at the **first rung that removes the pain**:

0. **Delete or simplify** — stop doing an unnecessary step outright. Deleting wasted work beats automating it.
1. **Checklist or template** — a short written guardrail or copyable prompt if judgment is still required.
2. **Deterministic script, linter, or test** — fast, repeatable local code with zero model randomness.
3. **One-shot human-approved agent workflow** — invoked deliberately when synthesis or judgment is needed.
4. **Scheduled or background automation** — **only** when lower rungs fail, inputs are bounded, and rollback is verified.

## 3. Lock the before/after proof first

Before editing anything, state in three lines:
- **Target bottleneck** and why it beats alternative candidates.
- **Chosen rung** on the ladder (and why a higher rung is unnecessary).
- **Measurable proof check** — the exact baseline failure or manual cost today and what observable result proves the fix worked.

Ask for explicit approval before making irreversible changes, installing dependencies, changing CI/schedules, or touching external systems.

## 4. Ship one verified improvement

Implement **only** that single change. Run the agreed proof check, compare baseline against observed output, and report what changed, what improved, and any remaining limit. Do not bundle unrelated refactors.

See [Improvement ladder](references/improvement-ladder.md) for worked examples across all five rungs and common over-automation traps.
