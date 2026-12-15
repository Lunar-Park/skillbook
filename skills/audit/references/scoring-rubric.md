# Scoring rubric

Evidence-only criteria for scoring workflow and workspace reliability without inventing credit or requiring proprietary templates.

## Evidence labels

| Label | Meaning | Scoring rule |
| --- | --- | --- |
| **Verified** | Directly observed in a real file or read-only command output in this session | Full credit for the check |
| **Documented-unverified** | Claimed in docs or comments, not directly runnable or verified here | Partial or `0` credit; list explicitly as a verification gap |
| **Stale** | Artifact exists but contradicts current code, versions, or dates | Reduced or `0` credit |
| **Conflicting** | Two authoritative files disagree on the same rule or command | `0` credit; flag both citations |
| **Missing** | Required entry point, check, or boundary absent | `0` credit |

## Pillar breakdown (25 points each)

### 1. Context and entry points (25 pts)
- Clear root entry point (`README`, project instructions, or explicit brief): `0–8`
- Active paths and links resolve to real files without dead references: `0–7`
- Single source of truth for rules/constraints (no conflicting manuals): `0–5`
- Explicit scope boundaries and non-goals documented: `0–5`

### 2. Tools and integrations (25 pts)
- Declared runtimes/CLIs/scripts present and runnable (`--version`, `--help`, or dry-run): `0–10`
- Config files parse cleanly and match actual commands: `0–8`
- Failure modes or missing-tool fallbacks documented honestly: `0–7`

### 3. Verification and guardrails (25 pts)
- Automated test suite, linter, or static check runs and passes read-only: `0–12`
- Checks test real failure modes (not empty stubs or tautologies): `0–8`
- Approval gates or dry-run defaults protect destructive/external actions: `0–5`

### 4. Maintenance and hygiene (25 pts)
- Secrets hygiene (no tracked credentials, `.env` ignored, clean sample configs): `0–10`
- Generated outputs, indexes, or lockfiles match source inputs: `0–8`
- Clean working state and understandable next-step notes: `0–7`

## Worked mini-example

> **Score: 62/100** (Context 18/25 · Tools 16/25 · Verification 12/25 · Hygiene 16/25)
> **Top 3 blockers:**
> 1. `README.md:14` tells contributors to run `npm run check`, which is absent from `package.json:6-12` (**Conflicting**).
> 2. `tests/smoke.test.ts` exits `0` without assertions (**Stale/Weak guardrail**).
> 3. `.env.local` is not listed in `.gitignore` (**Missing hygiene boundary**).

Never repair these during `/audit`; hand the single highest-impact fix to `/level-up` or ask which blocker the user wants fixed first.
