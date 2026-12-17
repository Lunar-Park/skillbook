# Playcall

Coordinate an agreed approach with the existing team. If the strategy is still open, identify the unresolved decision first.

Work backward from a result the user can observe. For each owner, identify the starting cue, action, evidence to return and stop condition. Allow independent checks in parallel and serialize writes to shared targets. Name one owner for final verification.

For checkout, the patch owner provides a revision. Desktop and mobile testers can run independently against that revision. Each returns the revision, request count and order count. The owner combines the verdicts only if both tested the same patch. If the code changes, hold the verdict until both results match the current revision.

Return the first eligible move and the conditions that release later steps. A planning request stops there. During authorized execution, recheck prerequisites before each action. Preserve separate approval gates even after technical checks pass.
