---
name: director
description: "Turn a messy, multi-part prompt or voice dump into structured tasks with clear ownership, dependencies, hard locks, approval gates, and a crisp check-in — works cleanly on a single agent with zero setup. Never implicitly spawns agents or sends external messages."
argument-hint: "<messy request, voice dump, or multi-part brief to structure>"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Director

Turn the full request into a plan one agent can follow. For ordinary work, use this page alone. Keep a simple task simple.

## Read through the last correction

Separate deliverables, questions to investigate, hard constraints and ideas for later. A late “hold off deploying” applies to every affected step. Carry the user's exact limits forward. Flag unclear names, missing inputs or conflicting instructions before relying on a guess. Leave tentative ideas parked.

## Plan the work

For a single action, name the next step and its proof in one line. For multiple tasks, use a compact table.

| ID | Task and proof of done | Owner | Depends on | Approval gate |
| --- | --- | --- | --- | --- |
| T1 | Reproduce the duplicate order with delayed responses | This agent | Local test fixture | None |

Default to **This agent**, working sequentially. Start with the highest-leverage safe check. Mark external, destructive, public, paid, irreversible or genuinely ambiguous steps with an approval gate. Distinguish existing approval from decisions still needed.

**Never implicitly spawn agents, start background workers, send messages, open pull requests, email or deploy.** Delegation and outreach require explicit user authorization. A plan grants no permissions. Verify work against files or observed results and label unverified claims.

## Optional help

Skip references by default. If a specific decision needs help, open only the matching guide. Then return to the plan.

- Need a worked example of a messy brief? [Breakdown patterns](references/breakdown-patterns.md).
- Would extra workers speed this up? [Dispatch](references/dispatch.md).
- Do contributors disagree about the same result? [Huddle](references/huddle.md).
- Does the team need a sequence for an agreed plan? [Playcall](references/playcall.md).

## Check in

For a multi-part plan, close in 3–5 short lines. Give the first safe step, up to three decisions with a recommendation for each, and anything parked. Omit empty categories.
