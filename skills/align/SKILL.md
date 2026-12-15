---
name: align
description: "Explicit /align or $align checkpoint check comparing actual work against the user's original intent, corrections, and constraints to catch drift and unrequested scope. Reuses true-north's alignment method standalone or alongside true-north; use qa-review for artifact defects."
disable-model-invocation: true
argument-hint: "[checkpoint, branch, diff, or deliverable to check]"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Align

A fast, read-only intent-versus-output check before spending another turn in the wrong direction. Works in an empty folder or an active repository. If `true-north` is installed alongside this skill, follow its drift rubric for borderline calls; otherwise use the self-contained protocol below.

## 1. Reconstruct intent

Read the session from the user's first request through every later correction, pivot, constraint, and non-goal (plus any brief or spec in the workspace if present). Separate confirmed requirements from brainstorms or unaccepted suggestions. Note any missing context instead of assuming approval.

## 2. Inspect real output

Check the actual files, diffs, commands, or deliverables produced so far — never accept a plan or status claim as evidence. Distinguish work scheduled for later from something already due and missed. Leave workspace files untouched during the check.

## 3. Alignment Matrix

List each core ask, constraint, and unexpected addition in one row:

| Requirement or constraint | Observed evidence | Status |
| --- | --- | --- |
| `<ask or constraint>` | `<file, diff, or verified check>` | **Met** / **Partial** / **Missed** / **Drifted** |

- **Met** — observed output satisfies the ask.
- **Partial** — present with a named gap or unverified piece.
- **Missed** — required now and absent.
- **Drifted** — replaced a user choice, broke a constraint, or added unrequested scope.

## 4. Call the verdict

Lead with **Aligned**, **Minor drift**, or **Off course** and the smallest concrete correction, followed by the matrix. If two live directions genuinely conflict, ask one sharp question to resolve the fork.
