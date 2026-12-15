# Writing reusable skills

A skill teaches a repeatable capability — not a persona, backlog, or mandatory framework.

## Keep `SKILL.md` a lean router

Keep `SKILL.md` tight enough to route decisions cleanly: the trigger, the decision it changes,
and the check that proves the result. Move deep procedures, tables, and examples into
`references/<topic>.md` and deterministic checks into `scripts/`. Never nest a `SKILL.md`
inside another skill; runtimes discover one level deep. Aim for 240–480 words (lint warns
above 600 words on local skills and never fails on size).

## Frontmatter and metadata

Use YAML frontmatter with `name` (matching the folder) and `description` (1–1,024 characters)
stating both what the skill does and when to choose a neighbor instead. Every skill carries a
string-valued `metadata:` map:

```yaml
metadata:
  category: dev       # 3d | video | design | research | agents | dev
  origin: local       # local | vendor
  status: active      # active | historical
  scope: public       # public | local
  requires: ""        # space-separated sibling skill names for cross-skill references
  upstream: ""        # required for vendor skills: "owner/repo@commit" or "name@version"
```

When a skill must be explicit opt-in only, pair `disable-model-invocation: true` in `SKILL.md`
frontmatter with `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.

After changing a skill, run:

```sh
python3 -I tools/lint_skills.py
python3 -I tools/build_index.py
python3 -I -m unittest discover -s tools/tests
```

## Helper scripts

- Resolve helper paths relative to the skill folder, never from the current directory or
  hardcoded user home paths.
- Run Python scripts in isolated mode (`python3 -I script.py`) and support `--help`.
- Make no network calls by default and never write caches or run artifacts inside `skills/`.
- Never commit secrets, personal paths, machine names, or private credentials.
