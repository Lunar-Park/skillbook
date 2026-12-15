---
name: audit
description: "Run an evidence-based, read-only reliability audit of a project, workspace, or agent workflow across Context, Tools, Verification, and Maintenance. Scores only verified evidence and works in any folder with zero special repo layout. Use qa-review for a single artifact and true-north or align for intent drift."
argument-hint: "[folder, repository, or workflow to audit]"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Audit

Measure **verified operational reliability** — whether a workspace, repo, or workflow actually works on evidence a stranger could check, not on stale docs or confident claims. Works immediately in any directory, including a brand-new or empty folder, with zero special config files or frameworks required.

## Core stance

- **Read-only.** Never edit source files, install packages, run mutating jobs, send messages, or apply fixes during the audit. Report findings first.
- **Evidence or zero.** Label every check **Verified**, **Documented-unverified**, **Missing**, **Stale**, or **Conflicting**, citing an exact `file:line` or read-only command result. A file's existence, a stored env var name, or a "last updated" line proves nothing on its own.
- **Never pad the score.** Something you could not verify is a verification gap — neither a defect nor credit.

## Score four pillars (25 points each)

1. **Context and entry points (25 pts)** — Can a fresh session find the real goal, entry docs, architecture map, and active constraints without hitting dead links, duplicate manuals, or conflicting rules?
2. **Tools and integrations (25 pts)** — Do the declared scripts, CLIs, configs, and external hooks exist, match the current environment, and execute cleanly in read-only or `--help`/dry-run checks?
3. **Verification and guardrails (25 pts)** — Do automated tests, linters, type checks, or reproducible proof checks actually run and fail on broken inputs rather than silently passing?
4. **Maintenance and hygiene (25 pts)** — Are generated indexes, lockfiles, secrets boundaries (`.gitignore`, no tracked keys), and handoff notes current instead of drifting out of sync?

In an empty folder, score honestly against the active workflow or prompt the user supplied (missing files score `0` as factual gaps rather than crashing on missing templates).

## Output format

Lead with the **Total score (`X/100`)**, **Pillar breakdown**, and the **Top 3 reliability blockers** ranked by real failure risk, followed by the evidence table (`Pillar | Check | Status | Evidence`). Only save the report to a local `.md` file if the user asks.

See [Scoring rubric](references/scoring-rubric.md) for point bands, read-only check examples, and borderline scoring rules.
