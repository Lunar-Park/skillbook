---
name: true-north
description: Compare a project checkpoint against the user’s original intent, goals, corrections and constraints across the session to catch drift, missed requests and unrequested scope. Use qa-review for artifact defects.
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# True North

A build can pass every test while solving the wrong problem. Check the user’s intent before committing more effort. Stay read-only by default. Report the smallest correction and leave the work intact during the check.

## Reconstruct the request

Read the full available session, starting with the user’s first request. Trace later decisions, pivots and corrections. Consult the current brief or whiteboard if present. Record the desired outcome, audience, explicit constraints and non-goals. Keep earlier requirements unless a later decision changes them. Distinguish confirmed direction from brainstorms, examples and suggestions the user never accepted.

If context is missing, identify the gap. Avoid treating a summary as proof that the user approved a change.

## Inspect the checkpoint

Read the actual files, diffs, exports or other outputs produced so far. Check the version and identify what was due at this checkpoint. Separate scheduled later work from omissions. Plans and completion claims alone establish no progress.

## Build the Alignment Matrix

Give each core ask and constraint its own row. Include unexpected additions. For each row, cite the request or correction, the observed evidence and one status.

- **Met** — the output demonstrably satisfies the ask.
- **Partial** — some required part is present, with a named gap or unverified element.
- **Missed** — a due requirement is absent.
- **Drifted / Unasked addition** — the work replaces a choice, changes a constraint or adds scope without direction.

## Call the verdict

Choose **Aligned**, **Minor drift** or **Off course** according to impact on the intended outcome. Lead with the verdict and shortest concrete adjustment, then show the matrix. When two live directions genuinely conflict, ask one question that resolves the fork. If aligned, say what evidence supports proceeding.

Use the [drift rubric and checkpoint template](references/drift-rubric.md) to judge borderline cases.
