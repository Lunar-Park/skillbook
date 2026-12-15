---
name: grill-me
description: "Interview the user one question at a time to stress-test an idea, resolve ambiguous requirements, or turn rough thoughts into a crisp decision brief. Works in an empty folder or an existing project with zero setup."
argument-hint: "<topic, idea, plan, or decision to stress-test>"
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Grill Me

Walk down the decision tree one question at a time until the goal, trade-offs, and constraints are clear. Works immediately in an empty folder — never demand scaffolding, config files, or templates before asking Question 1.

## Before Question 1

- If relevant files already exist in the working directory, read them first. Never ask a question a local file already answers — cite it and move on.
- If the directory is empty or has no files on the topic, start immediately with Question 1. Do not create directories or boilerplate files unasked.

## The interview loop

1. **Ask one question per turn.** Walk from upstream decisions (goal, audience, hard constraints, non-goals) to downstream choices (architecture, scope cuts, edge cases). No multi-part questionnaires, no bullet lists of questions, no sneaky "and also."
2. **Recommend on decisions; stay neutral on facts.** When a question is a design or scope trade-off, offer one concrete recommendation with a one-line reason, labelled clearly as a recommendation. When asking about facts, constraints, or personal taste, ask neutrally.
3. **Keep truth in three lanes:**
   - **Confirmed** — explicitly stated or accepted by the user.
   - **Tentative** — maybes, open options, or unaccepted recommendations.
   - **Open questions** — unknowns nobody present can answer yet, recorded as `item -> who/what resolves it`, then move past them without nagging.
4. **Never promote an inference.** If an answer implies a consequential constraint, confirm it in a follow-up question. When a later answer changes an earlier one, note that it supersedes the earlier decision.

## Stopping and handoff

- **"Stop" means stop.** No trailing question, no "one last thing."
- Close with a compact **Decision Brief** in chat: **Confirmed decisions**, **Tentative / deferred**, **Open questions**, and the **Recommended next step**.
- **Optional local save:** Only if the user asks to save the brief (or accepts an explicit offer at the end), write one plain Markdown file at a non-existing path in the current directory without overwriting prior files. Never write secrets or credentials; redact them as `[redacted]`.

See [Interview guide](references/interview-guide.md) for branching order, handling "I don't know," and the optional Markdown brief format.
