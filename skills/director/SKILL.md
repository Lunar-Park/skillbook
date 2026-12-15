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

Untangle a sprawling request into an executable plan before work drifts or collides. Designed to work immediately on **one agent in an empty folder** — and scales cleanly if the user later chooses to delegate.

## 1. Read the whole dump first

Do not start executing clause 1 before reading the last sentence. A late correction ("actually, hold off on publishing") can change three earlier asks. Classify every piece into four buckets:

- **Actionable task** — concrete deliverable with a verifiable proof of done.
- **Hard lock / constraint** — scope limits, holds, exclusions, or "do not touch" rules. Attach every shared constraint to **every** task it affects.
- **Question / status check** — something that only needs inspection or an answer.
- **Parked idea** — maybes, tangents, or "maybe later" thoughts. Record them explicitly so nothing gets lost, and **never** execute them unasked.

Flag garbled names, missing inputs, or conflicting clauses instead of guessing.

## 2. Build the Execution Plan

Produce one compact table that works identically whether one agent executes every step sequentially or the user later assigns roles:

| ID | Task & proof of done | Owner | Depends on | Approval gate |
| --- | --- | --- | --- | --- |
| `T1` | `<concrete deliverable + check>` | `This agent` (or `User` / `<optional role>`) | `None` | `None` / `<explicit gate>` |

- **Default owner is `This agent` (sequential).** Never invent a fake org chart when one agent can run the sequence cleanly.
- Put **Approval gate** on anything external, destructive, public, paid, irreversible, or genuinely ambiguous.
- Sequence the ready work first (highest-leverage blocker or safe read-only check) while keeping gated steps explicitly parked.

## 3. Hard boundaries (no implicit delegation or outreach)

- **Never implicitly spawn subagents, launch background workers, or send messages/PRs/emails/deploys.** Delegation and external outreach happen only when the user explicitly requests or approves them.
- When reporting status on in-flight work, verify real local files or command outputs where available; mark unverified claims explicitly.

## 4. Close with a crisp Check-In

End with 3–5 scannable lines (readable aloud or in a terminal):
- **Ready now:** the first safe step(s) and execution order.
- **Waiting on you (max 3 decisions):** crisp choices with a one-line recommendation each.
- **Parked ideas:** noted for later, untouched.

See [Breakdown patterns](references/breakdown-patterns.md) for handling conflicting corrections, solo-versus-delegated handoffs, and worked examples.
