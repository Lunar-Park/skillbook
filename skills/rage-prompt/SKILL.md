---
name: rage-prompt
description: "Explicit /rage-prompt or $rage-prompt alias for Rage Prompt. Rewrites a draft using the /rage skill. Never activate implicitly."
disable-model-invocation: true
argument-hint: "<prompt to rewrite> [mode: full-send | focused | handoff]"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: "rage"
  upstream: ""
---

# Rage Prompt alias

Only when explicitly invoked, read [Rage Prompt](../rage/SKILL.md) relative to this skill's directory. Follow it with the original draft and mode unchanged. Use full-send by default. Return the rewrite for review without executing the draft. If the sibling skill is missing, report that `rage` is required.
