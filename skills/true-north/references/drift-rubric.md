# Drift rubric

## Test the weakest assumption

| Failure mode | Check | Smallest correction |
| --- | --- | --- |
| Easier proxy | The goal was faster checkout. Did anyone measure the full flow or only page load? | Check completion time end to end. |
| Polishing the wrong thing | The user needs an editable document. Is the only output a beautiful PDF? | Supply the editable original. |
| Brainstorm became a requirement | Did “maybe add a gallery” ever become a decision? | Keep the idea optional and flag work it displaced. |
| Hard constraint disappeared | Can the promised offline workflow finish with the network disabled? | Identify the first required online step and restore offline behavior. |
| Excess abstraction | Did a one-off import grow into a framework with new dependencies? | Return to the requested input and output. Identify avoidable dependencies. |

A routine implementation detail within the agreed boundary usually needs no separate approval. Flag an addition when it changes the user’s experience, costs, obligations, constraints or agreed deliverable.

## Weigh consequences

- **Aligned** means the due outcomes and constraints have evidence. Separately note work intentionally reserved for later.
- **Minor drift** means a local omission or addition leaves the main outcome and hard constraints intact.
- **Off course** means the wrong outcome, a violated hard constraint or a major missing deliverable. One decisive breach outweighs many completed details.

If decisive evidence is unavailable, label the verdict provisional and state the check needed. Avoid declaring absence on the basis of inaccessible files.

## Compact recap

```md
**<Verdict>** — <main consequence>. <Smallest correction or reason to proceed>.

| Ask or constraint and source | Checkpoint evidence | Status | Gap |
| --- | --- | --- | --- |
| <confirmed request> | <path, diff or observed behavior> | <status> | <specific gap or none> |

<Only if unresolved, one question identifying the conflicting choices.>
```
