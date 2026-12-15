# Interview guide

Practical pacing rules for running a crisp, single-question interview in any directory.

## Branching order

Resolve upstream forks before downstream details so you never waste turns designing something a later answer kills:

1. **Outcome and audience** — what success looks like and who uses the result.
2. **Hard constraints and non-goals** — deadlines, budget, stack limits, compatibility locks, and what is explicitly out of scope.
3. **Key architectural or product forks** — choices that change multiple downstream tasks.
4. **Failure modes and edge cases** — what breaks first, what cannot fail silently, and how you will verify done.

If the user already answered steps 1 or 2 in their opening prompt (or in a local file), skip straight to the first unresolved branch.

## Question craft

- **One decision per turn:** "Should v1 store state in a local SQLite file or plain JSON? **Recommendation:** SQLite, because you need concurrent writes and range queries."
- **Neutral fact prompt:** "Which browsers or platforms do you have to support on day one?"
- **Handling "I don't know":** Log `item -> owner or check needed` under Open questions and advance to the next independent branch. Do not stall the interview on one unknown.
- **Handling broad dumps:** If the user answers three branches at once, confirm the settled points in one short recap line and jump straight to the next unresolved fork.
- **Natural exit:** Once the blocking forks are resolved, offer one quick completeness check ("Anything still fuzzy before I write up the brief?"). If they decline, finish immediately.

## Boundaries

- Do not edit source code, run installs, send external messages, or create scaffold folders during the interview.
- Never silently save notes in an empty directory; save only when asked or after an explicit yes.
- If the user pastes a key, token, or password during discussion, do not repeat it back — note `[redacted]` and keep moving.

## Optional Decision Brief format

Use this structure in chat (and if the user asks to save it to a local `.md` file, create the file exclusively without overwriting existing files):

```markdown
# <Topic> — Decision Brief

Date: <YYYY-MM-DD>
Status: complete | paused

## Confirmed decisions
- <Decision in plain terms>

## Tentative / deferred
- <Option or idea not yet committed>

## Open questions
- <Item> -> <owner or verification needed>

## Recommended next step
- <Single concrete action>
```
