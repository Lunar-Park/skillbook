# Integrating Existing JS/TS Linters Cleanly

Every repository already carries conventions, editor hooks, and CI expectations. Audit what exists first, assign non-overlapping ownership across tools, and verify deterministically before changing CI gates.

## 1. Repository Inventory Checklist

Read these files before editing configs or suggesting packages:

1. **`package.json` & lockfile**: Inspect `scripts` (`lint`, `typecheck`, `format`, `check`), `devDependencies`, `type` (`module` vs `commonjs`), `workspaces`, `packageManager`, and lockfile (`pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `bun.lock`). Always run commands through the repo's package manager.
2. **TypeScript**: Read `tsconfig.json` and any referenced `tsconfig.*.json` files (`composite`, `references`, `strict`, `include`/`exclude`).
3. **ESLint**: Look for `eslint.config.{js,mjs,cjs,ts,mts,cts}` (ESLint v9+ flat config) or legacy `.eslintrc*` + `.eslintignore`. Do not silently force an ESLint v8-to-v9 migration unless asked; tighten rules inside the existing format first.
4. **Oxlint**: Look for `.oxlintrc.json` or `oxlintrc.json` and check whether `eslint-plugin-oxlint` is installed.
5. **Biome**: Look for `biome.json` or `biome.jsonc` and note its `$schema` version (Biome v1 uses `files.ignore`; Biome v2 uses `files.includes` with `!` negations).
6. **Formatters, hooks, and CI**: Check `.prettierrc*`, `prettier.config.*`, `.editorconfig`, `.husky/`, `lint-staged`, and `.github/workflows/*.yml`.

---

## 2. Single-Owner Responsibility Boundaries

Prevent tool conflicts by assigning each job to exactly one tool:

| Responsibility | Choose One Owner | Conflict Trap to Avoid |
| --- | --- | --- |
| **Formatting** (whitespace, quotes, wrapping) | Prettier **or** Biome formatter | Never run ESLint stylistic formatting rules alongside Prettier/Biome, and never run Prettier and Biome formatter on the same files. |
| **Fast structural linting** | Oxlint **or** Biome **or** ESLint | When combining Oxlint + ESLint, disable overlapping ESLint rules via `eslint-plugin-oxlint` so diagnostics never duplicate. |
| **Type-aware semantic linting** | `typescript-eslint` (`projectService`) **or** Oxlint `--type-aware` | Running type-aware rules over untyped root `.js`/`.mjs` config files causes parser errors unless JS files disable type-checked rules. |
| **Full type checking** | `tsc --noEmit` (or `tsc -b --noEmit`) | Neither Oxlint, Biome, nor ESLint replaces full TypeScript compilation checking. |

---

## 3. Clean Integration Topologies

Pick the topology that matches the repository's existing stack instead of ripping out working tooling.

### Topology A: ESLint v9 Flat Config + `typescript-eslint` + Prettier

Best when the repo already uses ESLint and Prettier and needs type-aware anti-slop enforcement.

```js
// eslint.config.mjs
import eslint from "@eslint/js";
import tseslint from "typescript-eslint";
import eslintConfigPrettier from "eslint-config-prettier";

export default [
  {
    ignores: ["dist/**", "build/**", "coverage/**"],
  },
  eslint.configs.recommended,
  ...tseslint.configs.recommendedTypeChecked,
  {
    linterOptions: {
      reportUnusedDisableDirectives: "error",
    },
    languageOptions: {
      parserOptions: {
        projectService: true,
        tsconfigRootDir: import.meta.dirname,
      },
    },
    rules: {
      "no-console": ["error", { allow: ["warn", "error"] }],
      "no-empty": ["error", { allowEmptyCatch: false }],
      "no-useless-catch": "error",
      "@typescript-eslint/no-explicit-any": "error",
      "@typescript-eslint/no-non-null-assertion": "error",
      "@typescript-eslint/consistent-type-assertions": [
        "error",
        { assertionStyle: "as", objectLiteralTypeAssertions: "never" },
      ],
      "@typescript-eslint/ban-ts-comment": [
        "error",
        {
          "ts-ignore": true,
          "ts-nocheck": true,
          "ts-expect-error": "allow-with-description",
          minimumDescriptionLength: 10,
        },
      ],
      "@typescript-eslint/no-unused-vars": [
        "error",
        {
          argsIgnorePattern: "^_",
          varsIgnorePattern: "^_",
          caughtErrorsIgnorePattern: "^_",
        },
      ],
    },
  },
  {
    // Prevent projectService parser errors on untyped JS config/scripts
    files: ["**/*.{js,mjs,cjs}"],
    ...tseslint.configs.disableTypeChecked,
  },
  {
    // Scoped exception for CLI output or script entrypoints
    files: ["scripts/**", "src/cli/**"],
    rules: {
      "no-console": "off",
    },
  },
  // Always keep prettier config LAST to disable formatting conflicts
  eslintConfigPrettier,
];
```

### Topology B: Fast-First Layering — Oxlint + ESLint (or Oxlint + `tsc`)

Best for large repositories where ESLint alone is slow, or projects wanting millisecond pre-commit feedback while keeping ESLint's type-aware rules.

1. Run **Oxlint** first for syntax, correctness, `unicorn`, and `promise` checks (`.oxlintrc.json`):

```json
{
  "$schema": "./node_modules/oxlint/configuration_schema.json",
  "plugins": ["typescript", "unicorn", "promise"],
  "categories": {
    "correctness": "error",
    "suspicious": "warn"
  },
  "rules": {
    "eslint/no-empty": "error",
    "eslint/no-debugger": "error",
    "eslint/no-console": ["error", { "allow": ["warn", "error"] }],
    "eslint/no-useless-catch": "error",
    "typescript/no-explicit-any": "error",
    "typescript/no-non-null-assertion": "error",
    "typescript/ban-ts-comment": "error",
    "typescript/no-extraneous-class": "error"
  },
  "ignorePatterns": ["dist/**", "build/**", "coverage/**"]
}
```

2. If ESLint remains in the repo for type-aware or framework-specific rules, append `eslint-plugin-oxlint` near the end of `eslint.config.mjs` (right before `eslintConfigPrettier`) so ESLint skips rules Oxlint already enforces:

```js
import oxlint from "eslint-plugin-oxlint";

// Inside exported flat config array, just before eslintConfigPrettier:
...oxlint.buildFromOxlintConfigFile("./.oxlintrc.json"),
```

3. Chain scripts so fast failures stop early:

```json
{
  "scripts": {
    "lint:fast": "oxlint --deny-warnings --report-unused-disable-directives",
    "lint:types": "eslint . --max-warnings=0",
    "lint": "npm run lint:fast && npm run lint:types",
    "typecheck": "tsc --noEmit"
  }
}
```

### Topology C: All-in-One Biome + `tsc --noEmit`

Best when the repository already uses Biome for both linting and formatting. Do not add Prettier or ESLint alongside Biome unless a specific framework plugin requires it. Match `$schema` to the repository's installed Biome version (`biome.json`):

```json
{
  "linter": {
    "enabled": true,
    "rules": {
      "recommended": true,
      "suspicious": {
        "noExplicitAny": "error",
        "noEmptyBlockStatements": "error",
        "noDebugger": "error",
        "noConsole": "error",
        "noExtraNonNullAssertion": "error"
      },
      "style": {
        "noNonNullAssertion": "error"
      },
      "complexity": {
        "noUselessCatch": "error",
        "noUselessConstructor": "error",
        "noStaticOnlyClass": "error"
      },
      "correctness": {
        "noUnusedVariables": "error",
        "noUnusedImports": "error",
        "noUnreachable": "error"
      }
    }
  },
  "formatter": {
    "enabled": true
  },
  "overrides": [
    {
      "includes": ["scripts/**", "src/cli/**"],
      "linter": {
        "rules": {
          "suspicious": {
            "noConsole": "off"
          }
        }
      }
    }
  ]
}
```

Use `"includes"` for Biome v2+ (or `"include"` if the repository is pinned to Biome v1). Keep `biome ci .` paired with `tsc --noEmit` in CI so type errors and cross-file contracts are always checked. For detailed rule rationales and refactors, see [anti-slop-rules.md](anti-slop-rules.md).

### Topology D: Monorepo Workspace Boundaries

- Define shared baseline rules and build ignores (`**/dist/**`, `**/build/**`, `**/.next/**`, `**/coverage/**`) at the root.
- Isolate runtime environments via path overrides (browser DOM globals vs. Node scripts vs. test runners) rather than enabling every global everywhere.
- Use `tsc -b --noEmit` (when `composite: true` project references are configured) or per-workspace `typecheck` scripts so cross-package type breaks surface reliably.

---

## 4. Phased Adoption in Legacy Codebases

Turning on strict anti-slop rules across a multi-year repository in one commit usually stalls review or provokes blanket `eslint-disable` comments. Use one of these phased rollout patterns instead:

1. **Changed-files gate in CI**: Keep the existing repo-wide lint command green while running stricter rules on files touched in the PR:
   ```sh
   git diff --name-only --diff-filter=ACMR origin/main...HEAD -- '*.ts' '*.tsx' '*.js' '*.jsx' | xargs -r npx eslint --max-warnings=0
   ```
2. **Directory ratchet**: Enforce strict rules at `error` in actively maintained packages (`src/core/**`) via config `files`/`includes` overrides, while setting legacy directories to `warn` and capping total warnings with `--max-warnings=<current-count>`. Lower the cap as legacy files are refactored.
3. **Wave-by-wave rule promotion**:
   - **Wave 1 (defects):** `no-debugger`, `no-empty`, `no-unreachable`, `reportUnusedDisableDirectives`, `no-floating-promises`.
   - **Wave 2 (type safety):** `no-explicit-any`, `no-non-null-assertion`, `ban-ts-comment`, `no-unsafe-*`.
   - **Wave 3 (hygiene):** `no-console`, `no-useless-catch`, `no-extraneous-class`, and dead-export pruning (via Knip).

---

## 5. Deterministic Verification Protocol

Run these four steps in order before declaring lint integration complete:

1. **Type check passes**: Run the repository's typecheck command (for example `tsc --noEmit` or `pnpm run typecheck`) and confirm exit code `0`.
2. **Clean lint pass**: Run every configured lint command (`oxlint`, `eslint`, `biome ci`, or `npm run lint`) and confirm exit code `0`.
3. **Tripwire test (negative proof)**: Temporarily introduce one clear violation in an in-scope source file—such as `try { doWork(); } catch {}` or `const probe: any = 1;`—run the linter, and confirm it exits **non-zero** while naming the expected rule and file path. If the linter exits `0`, your `ignores`, file globs, or rule wiring is misconfigured.
4. **Restore and re-verify**: Revert the temporary violation, confirm `git status` / `git diff` contains no test artifacts, and re-run both typecheck and lint to verify exit code `0`. Check that CI workflow commands match the exact scripts verified locally.
