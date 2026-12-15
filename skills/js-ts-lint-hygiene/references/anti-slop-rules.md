# High-Signal Anti-Slop Rules for JS/TS

Good lint hygiene focuses on defects that hide broken behavior, silently degrade type safety, or leave maintenance drag behind—especially patterns commonly introduced by rushed patches and LLM-generated edits. Keep cosmetic formatting delegated to a dedicated formatter (see [linter-integration.md](linter-integration.md)) and spend lint budget on high-signal rules.

## Baseline TypeScript Strictness (`tsconfig.json`)

Linters cannot compensate for a permissive compiler configuration. Verify these flags first:

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "verbatimModuleSyntax": true,
    "noEmit": true
  }
}
```

- `strict: true` enables `noImplicitAny`, `strictNullChecks`, `useUnknownInCatchVariables`, `strictFunctionTypes`, `strictBindCallApply`, `strictPropertyInitialization`, and `noImplicitThis`.
- `noUncheckedIndexedAccess: true` widens `arr[i]` and `record[key]` to `T | undefined`, surfacing missing bounds checks without encouraging `!` assertions.
- `verbatimModuleSyntax: true` enforces explicit `import type` so erased types never emit stray runtime imports.
- `exactOptionalPropertyTypes: true` is valuable on greenfield packages, though often noisy on legacy codebases; adopt per-package when appropriate.

---

## Seven High-Signal Slop Categories

### 1. Swallowed Errors and Floating Promises

**Failure mode:** `try { ... } catch {}` hides failures, `catch (err) { return null; }` erases context, and unawaited promises trigger unhandled rejections or race conditions.

| Tool | Rules |
| --- | --- |
| **ESLint / `@typescript-eslint`** | `no-empty`, `no-promise-executor-return`, `@typescript-eslint/no-floating-promises` (type-aware), `@typescript-eslint/no-misused-promises` (type-aware), `@typescript-eslint/only-throw-error` (type-aware), `@typescript-eslint/return-await` (`in-try-catch`) |
| **Oxlint** | `eslint/no-empty`, `eslint/no-promise-executor-return`, `promise/catch-or-return`, `typescript/no-floating-promises` (requires `--type-aware`), `typescript/no-misused-promises` (requires `--type-aware`) |
| **Biome** | `suspicious/noEmptyBlockStatements`, `correctness/noUnusedVariables` (catches ignored `catch (err)` bindings); pair with `tsc`/ESLint for full cross-file async type-checking unless using Biome's type-aware rules |

**Refactor pattern:**

```ts
// Slop: silent catch + fire-and-forget async write
function saveDraft(id: string, body: string) {
  try {
    writeCache(id, body); // returns Promise<void>, never awaited
  } catch {}
}

// Clean: await async work and preserve error context
async function saveDraft(id: string, body: string): Promise<void> {
  try {
    await writeCache(id, body);
  } catch (cause) {
    throw new Error(`Failed to persist draft ${id}`, { cause });
  }
}
```

When an async side effect is intentionally detached (for example, background telemetry), handle rejection explicitly (`void flushMetrics().catch(reportError)`) rather than ignoring the promise.

---

### 2. `any` and Unsafe `as` Type-Escape Hatches

**Failure mode:** Reaching for `: any`, `as any`, `as unknown as T`, or `{ ... } as Config` silences the compiler at the exact boundaries where external inputs (JSON, HTTP payloads, env vars) need validation.

| Tool | Rules |
| --- | --- |
| **TypeScript** | `noImplicitAny: true` (via `strict: true`) |
| **ESLint / `@typescript-eslint`** | `@typescript-eslint/no-explicit-any`, `@typescript-eslint/no-unsafe-assignment`, `@typescript-eslint/no-unsafe-member-access`, `@typescript-eslint/no-unsafe-call`, `@typescript-eslint/no-unsafe-return`, `@typescript-eslint/no-unsafe-argument`, `@typescript-eslint/consistent-type-assertions` (`objectLiteralTypeAssertions: "never"`), `@typescript-eslint/no-unnecessary-type-assertion` |
| **Oxlint** | `typescript/no-explicit-any`, `typescript/consistent-type-assertions`, `typescript/no-unnecessary-type-assertion` (`--type-aware`) |
| **Biome** | `suspicious/noExplicitAny` |

**Refactor pattern:**

```ts
// Slop: trusts unparsed JSON via cast and masks missing fields on literal
const raw = JSON.parse(input) as UserConfig;
const defaults = { retries: 3 } as UserConfig;

// Clean: validate unknown boundary, use `satisfies` for literals
function parseUserConfig(input: string): UserConfig {
  const parsed: unknown = JSON.parse(input);
  if (!isUserConfig(parsed)) {
    throw new Error("Invalid UserConfig payload");
  }
  return parsed;
}

const defaults = {
  retries: 3,
  timeoutMs: 5_000,
} satisfies UserConfig;
```

---

### 3. Non-Null Assertion Abuse (`!`)

**Failure mode:** Chaining `items[0]!`, `map.get(key)!.id`, or `process.env.API_URL!` defeats `strictNullChecks` and converts compile-time nullability errors into runtime crashes.

| Tool | Rules |
| --- | --- |
| **TypeScript** | `strictNullChecks: true`, `noUncheckedIndexedAccess: true` |
| **ESLint / `@typescript-eslint`** | `@typescript-eslint/no-non-null-assertion`, `@typescript-eslint/no-non-null-asserted-optional-chain`, `@typescript-eslint/no-extra-non-null-assertion` |
| **Oxlint** | `typescript/no-non-null-assertion`, `typescript/no-non-null-asserted-optional-chain`, `typescript/no-extra-non-null-assertion` |
| **Biome** | `style/noNonNullAssertion`, `suspicious/noExtraNonNullAssertion` |

**Refactor pattern:**

```ts
// Slop: assumes key exists
const endpoint = endpoints.get(region)!.url;

// Clean: explicit invariant check with actionable error
const target = endpoints.get(region);
if (!target) {
  throw new Error(`No endpoint configured for region "${region}"`);
}
const endpoint = target.url;
```

In test fixtures where an undefined value should immediately fail the test, assert first (`expect(item).toBeDefined()`) or write a small test helper (`must(value, "fixture missing")`) instead of weakening the rule project-wide.

---

### 4. Dead Exports, Unused Bindings, and Unreachable Branches

**Failure mode:** Iterative edits abandon helper functions, leave unused parameters and dead branches behind, or accumulate stale `export` symbols that nobody imports.

| Tool | Rules |
| --- | --- |
| **ESLint / `@typescript-eslint`** | `no-unreachable`, `no-constant-condition`, `@typescript-eslint/no-unused-vars` (disable base `no-unused-vars`; allow `^_` ignore patterns), `@typescript-eslint/no-unnecessary-condition` (type-aware) |
| **Oxlint** | `eslint/no-unreachable`, `eslint/no-constant-condition`, `eslint/no-unused-vars` |
| **Biome** | `correctness/noUnreachable`, `correctness/noConstantCondition`, `correctness/noUnusedVariables`, `correctness/noUnusedImports` |
| **Repo-graph check** | Single-file linters cannot prove an `export` is unused across files. Pair linting with a whole-project dead-code analyzer (such as **Knip**) in CI to detect dead exports, unused files, and orphan dependencies. |

Configure unused-variable patterns consistently so deliberate interface placeholders do not trigger workarounds:

```js
"@typescript-eslint/no-unused-vars": [
  "error",
  {
    argsIgnorePattern: "^_",
    varsIgnorePattern: "^_",
    caughtErrorsIgnorePattern: "^_",
  },
]
```

---

### 5. Redundant Wrapper Abstractions

**Failure mode:** Over-engineered edits add classes with only static methods, constructors that only call `super(...)`, `try/catch` blocks that immediately rethrow untouched errors, unnecessary `Promise.resolve` wrappers inside `async` functions, and single-caller pass-through functions that add indirection without policy or boundary value.

| Tool | Rules |
| --- | --- |
| **ESLint / `@typescript-eslint`** | `no-useless-catch`, `no-useless-return`, `no-else-return`, `@typescript-eslint/no-useless-constructor`, `@typescript-eslint/no-extraneous-class`, `@typescript-eslint/no-unnecessary-type-parameters` (type-aware) |
| **Oxlint** | `eslint/no-useless-catch`, `eslint/no-useless-constructor`, `typescript/no-extraneous-class`, `unicorn/no-useless-promise-resolve-reject`, `unicorn/no-useless-undefined` |
| **Biome** | `complexity/noUselessCatch`, `complexity/noUselessConstructor`, `complexity/noStaticOnlyClass`, `complexity/noUselessLoneBlockStatements` |

**Review check beyond static rules:** Linters catch syntactic boilerplate, not semantic pass-through layers (such as a `BillingFacade` whose methods forward arguments 1-to-1 to `BillingClient` without validation, mapping, or isolation). Inline thin pass-throughs unless they anchor a documented contract or test seam.

---

### 6. Stale or Unjustified Suppression Directives

**Failure mode:** Bare `// eslint-disable-next-line`, file-wide `/* eslint-disable */`, or `// @ts-ignore` comments hide real defects and linger long after the underlying code changes.

| Tool | Configuration / Rules |
| --- | --- |
| **ESLint / `@typescript-eslint`** | `linterOptions: { reportUnusedDisableDirectives: "error" }` (built into ESLint v9 flat config), `@typescript-eslint/ban-ts-comment` (ban `@ts-ignore` and `@ts-nocheck`; require `@ts-expect-error` with `minimumDescriptionLength: 10`). Optionally add `@eslint-community/eslint-plugin-eslint-comments` (`require-description`, `no-unlimited-disable`). |
| **Oxlint** | `typescript/ban-ts-comment` and `--report-unused-disable-directives` CLI flag |
| **Biome** | Built-in `suppressions/unused` diagnostic catches stale `biome-ignore` comments; require explicit rule name and rationale (`// biome-ignore lint/suspicious/noExplicitAny: third-party webhook payload`) |

**Valid suppression example:**

```ts
// @ts-expect-error -- Legacy CJS plugin does not ship TypeScript declarations
import legacyAdapter from "legacy-adapter";
```

Reject file-level disables (`/* eslint-disable */` or `// @ts-nocheck`) in source directories.

---

### 7. Noisy `console` and `debugger` Leftovers

**Failure mode:** Debug traces (`console.log("step 2", payload)`) and `debugger;` statements leak sensitive payloads, break machine-readable CLI stdout, and pollute structured production logs.

| Tool | Rules |
| --- | --- |
| **ESLint** | `no-debugger: "error"`, `no-console: ["error", { allow: ["warn", "error"] }]` (or strict `"error"` when using a structured logger) |
| **Oxlint** | `eslint/no-debugger`, `eslint/no-console` |
| **Biome** | `suspicious/noDebugger`, `suspicious/noConsole` |

Scope exceptions explicitly rather than disabling the rule globally: allow `console` only inside dedicated logger modules (`src/logger.ts`), CLI presentation layers (`src/cli/**`), or maintenance scripts (`scripts/**`).

---

## Severity Calibration

| Priority | Rules | Default Severity |
| --- | --- | --- |
| **Correctness & async bugs** | `no-debugger`, `no-empty`, `no-unreachable`, `no-floating-promises`, `no-misused-promises`, `reportUnusedDisableDirectives` | `error` immediately |
| **Type escapes** | `no-explicit-any`, `no-non-null-assertion`, `ban-ts-comment`, `no-unsafe-*` | `error` on new code; `warn` + ratchet on legacy modules |
| **Hygiene & cleanup** | `no-unused-vars`, `no-useless-catch`, `no-extraneous-class`, `no-console` | `error` with scoped overrides for tests, scripts, and CLI |
| **Cosmetic style** | Indentation, quotes, semicolons, line width, trailing commas | Off in linters; owned strictly by Prettier or Biome formatter |
