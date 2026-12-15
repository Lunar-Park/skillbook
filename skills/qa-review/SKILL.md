---
name: qa-review
description: "Review finished work before shipping: compare outputs against reference materials, inspect the real artifact, retest fixes and report concrete defects. Use true-north for session-wide intent drift."
metadata:
  category: dev
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# QA review

Decide whether the delivered work meets the brief. Use the shortest checks that reveal what the recipient will actually see or experience.

1. **Compare to references first.** Put the final result beside each supplied screenshot, brief, mockup, spec or approved version. Match the view, input and version. List every concrete difference. Separate intentional improvements supported by the brief or a decision from unintended mismatches. Flag uncertain changes. If no reference exists, say so and use the stated acceptance criteria.
2. **Inspect the real artifact.** Open the built app, rendered frame, playable build or generated file. Run the actual command and inspect its output. A summary, build log or mock alone cannot establish a pass.
3. **Check behavior.** Verify the explicit acceptance checks. Try the main flow, empty and error states where applicable, and one meaningful edge case. Describe each defect with the steps, expected result, observed result and user impact.
4. **Retest like for like.** Keep the failed control case. Record **earlier failure → change made → matched retest → remaining limit**. Repeat the original input under the same conditions on the fixed version. A different example cannot clear the failure.
5. **Give a verdict.** Use **Pass** when required checks hold, **Pass with notes** for minor issues that leave acceptance intact, or **Fail** for a blocker or insufficient evidence to accept. Distinguish missing proof from a confirmed defect.

Follow the verdict with **Differences vs references**, **Defects** (blocking first, then minor), **Verified checks** with observed results, and **What was NOT tested**. Keep empty sections to a word.

## Optional detail

Open only the guide matching the deliverable.

- [Code and CLI](references/code-and-cli.md)
- [UI and design](references/ui-and-design.md)
- [3D, game and video](references/3d-game-and-video.md)
- [Documents and skills](references/docs-and-skills.md)
