---
name: audible
description: "Trace downstream impact and reassign duties when a live plan changes direction."
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Audible

When one player blitzes, who takes their coverage? Follow the responsibility that moved until every affected outcome has an owner. A changed premise can require several coordinated adjustments even when the goal stays the same.

## Read the field

Write the previous assumption, new evidence, old and new win conditions and what must remain true. Distinguish a suggestion from an approved change. Check the latest plan, live work, outstanding approvals, drafts and queued jobs. Identify the last reversible checkpoint. If evidence is uncertain, test the assumption or state the fork first.

## Walk the consequences

Start with the changed contract. Trace producers, consumers and their consumers until you reach observable behavior. Look in code, configuration, fixtures, schedules, documentation, integrations and team assignments. Search both current and previous names. For every edge ask what breaks, who inherits the old duty, what can continue unchanged and which test catches a silent failure. Separate observed dependencies from suspected ones. Treat a display label, routing alias and credential identity as distinct contracts. Never infer an identity migration from a rename.

Draw a before → after map. Mark each affected item **keep**, **bridge**, **switch**, **hold** or **retire later**. Include owner, successor where needed, prerequisites, proof and recovery. Walk backward too. Does each duty still have exactly one accountable owner? Is somebody waiting on their own output? Group cycles behind a compatibility step or stop. Do not infer safety from a complete-looking inventory.

For a nontrivial plan, use the optional [offline coverage check](references/coverage.md) to catch gaps in the proposed map. Use a table if no interpreter is available.

## Call the switch

Explain the smallest safe sequence. Establish compatibility first, update consumers in dependency order, prove continuity with old and new inputs, then consider retiring the bridge separately. Explicitly name in-flight work whose results need rechecking against the new plan. Preserve unrelated work, history, identities and existing permissions.

A proposed audible stays a proposal. If authorized to act, recheck the baseline, coordinate affected owners at safe checkpoints and require acknowledgement before dependent work crosses the switch. Avoid competing writes. Stop if ownership is missing, an approval no longer applies or recovery is unproven. State the rollback trigger and what remains safe to use. Verify the end-to-end outcome before calling the change complete.
