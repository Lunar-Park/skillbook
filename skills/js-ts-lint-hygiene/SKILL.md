---
name: js-ts-lint-hygiene
description: "Configure, tighten, and verify JavaScript/TypeScript static analysis (ESLint, Oxlint, Biome, tsc) to eliminate code slop and integrate linters cleanly. Excludes visual or artifact QA (qa-review), intent-alignment reviews (true-north/align), and non-JS/TS languages."
metadata:
  category: dev
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# JS/TS Lint Hygiene

Use this skill to audit existing JavaScript/TypeScript static-analysis tooling, eliminate high-signal code slop, and integrate or tighten linters without breaking working setups or triggering formatter conflicts.

## 1. Detect the Existing Toolchain First

Before proposing config edits or new dependencies, inspect the repository's current files:

- `package.json` (`scripts`, `devDependencies`, `type`, `workspaces`, `packageManager`) and lockfile
- `tsconfig.json` and referenced `tsconfig.*.json` files
- `eslint.config.*` (flat config) or legacy `.eslintrc*`
- `.oxlintrc.json` / `oxlintrc.json` and `biome.json` / `biome.jsonc`
- `.prettierrc*`, `.editorconfig`, and CI workflows

Preserve working tools unless the user explicitly asks to migrate. Assign one clear owner per concern—formatting, fast syntax linting, type-aware linting, and full type-checking—so tools never fight over whitespace or duplicate diagnostics. For config topologies and layering patterns (ESLint flat config, Oxlint + ESLint, Biome + `tsc`, and Prettier handoff), see [references/linter-integration.md](references/linter-integration.md).

## 2. Target High-Signal Slop Categories

Prioritize rules that catch real defects introduced by rushed edits or generated code over cosmetic churn:

1. **Swallowed errors and async leaks**: empty `catch` blocks, floating promises, and misused async callbacks.
2. **Type-safety escape hatches**: explicit or implicit `any`, unsafe `as` casts, and object-literal assertions that hide missing fields.
3. **Non-null assertion abuse**: trailing `!` operators bypassing `strictNullChecks` or unchecked array/map indexing.
4. **Dead code and orphan exports**: unreachable branches, constant conditions, unused bindings, and unreferenced module exports.
5. **Redundant wrapper abstractions**: useless `try/catch` rethrows, static-only classes, trivial constructors, and pass-through wrappers.
6. **Stale or unjustified suppressions**: unused `eslint-disable` comments, `@ts-ignore`, and rule disables lacking rationale.
7. **Debug leftovers**: stray `debugger` statements and unguarded `console.log` calls outside dedicated CLI or logger boundaries.

For concrete rule mappings across TypeScript, ESLint, Oxlint, and Biome plus before/after refactors, see [references/anti-slop-rules.md](references/anti-slop-rules.md).

## 3. Adopt Incrementally on Legacy Repositories

Never flood a legacy repository with mass disable comments or thousands of unmergeable lint errors. Enforce strict rules on changed files or newly refactored modules first, cap remaining warnings with a tightening ratchet (`--max-warnings`), and promote rules from correctness defects to type hygiene in small, reviewable batches.

## 4. Verify Deterministically

A config change is not verified until both positive and negative checks pass:

1. **Clean pass**: Run the repository's typecheck (`tsc --noEmit` or workspace equivalent) and lint commands; confirm exit code `0`.
2. **Negative proof**: Temporarily insert one deliberate violation (such as an empty `catch` block or explicit `any`) in an in-scope file, run the linter, and confirm a non-zero exit naming the expected rule.
3. **Clean restore**: Revert the test violation and re-run typecheck and lint to confirm exit code `0` with no leftover diff.
