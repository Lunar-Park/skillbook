# Improvement ladder

How to choose one concrete improvement and avoid building an automated machine around a step that should be deleted or turned into a 15-line test.

## Autonomy ladder with examples

| Rung | Mechanism | Right fit | Over-engineered mistake to avoid |
| --- | --- | --- | --- |
| **0 · Delete** | Remove a dead step, unused report, or redundant gate | Weekly status doc nobody reads | Building a bot to auto-generate the unread doc |
| **1 · Checklist** | 5-line PR template or release checklist | Low-frequency human judgment calls | Writing a fragile regex validator for subjective taste |
| **2 · Deterministic check** | Unit test, linter rule, pre-commit check, or 30-line script | Broken links, bad YAML, formatting drift, env leaks | Asking an LLM to "remember" to check syntax every turn |
| **3 · On-demand skill/agent** | Explicit prompt/skill invoked by a human | Comparing intent against messy diffs or drafting briefs | Running an unmonitored background daemon |
| **4 · Autonomous loop** | Scheduled CI job or cron with bounded scope + alerts | High-frequency repeatable checks with proven rollback | Deploying autonomy without a baseline metric or stop switch |

## Candidate selection filter

When multiple gaps exist (for example from an `/audit` report), score candidates mentally on three axes:
1. **Frequency × blast radius** — how often it bites or how expensive one miss is.
2. **Reversibility** — can we ship and verify it cleanly in one pass without risky side effects?
3. **Proof clarity** — can we demonstrate a concrete before/after check today?

Pick **one** winner. Park the rest in a short "Not now" list so scope never balloons.

## Done receipt

Close every `/level-up` run with four lines:
- **Bottleneck:** what kept failing or costing time.
- **Change shipped:** exact file, test, script, or deletion.
- **Before → After proof:** observed baseline vs. observed post-change result.
- **Remaining limit:** what is still manual or out of scope.
