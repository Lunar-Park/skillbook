---
name: baton
description: "Hand off a whole job to a new owner. Verify state before transferring control."
metadata:
  category: agents
  origin: local
  status: active
  scope: public
  requires: ""
  upstream: ""
---

# Baton

Transfer the whole job, including responsibility for the next decision. The current owner holds it until the receiver can continue safely. A summary is only the packet.

## Freeze a useful checkpoint

Identify the last verified outcome and the first unfinished action. Inspect the live situation within scope. Separate saved work, uncommitted changes, unsaved state, outstanding calls, external effects and proposed work. Record branch and revision or artifact and version, exact working location, inputs, open decisions, protected files and constraints. Include how to find the evidence. Omit credentials and private material outside the receiver's scope.

For each in-flight operation, record its owner, job or receipt ID, where to check completion and the duplicate risk. Leave it running unless instructed otherwise. If a draft is memory-only or a resource is locked, resolve that dependency before handing over writes. Keep the original session recoverable.

## Pass once

Offer a compact packet to the authorized successor, or leave it as a draft. Include the goal in the human's words, decisions already rejected and why, first safe read, next safe write, proof of success, fallback and who must approve. State who still owns the job.

Ask the successor to read back the actual checkpoint, verify access to the working delta, name the next action and identify anything that must not run twice. A branch name alone can hide a missing local patch. Resolve any mismatch first.

## Change ownership

Require one agreed cut point, an explicit acceptance and a single writer. Check whether state moved during the exchange. Refresh the packet if it did. Only claim transfer after the prior owner yields and the successor accepts the same revision. If the route or transfer fails, report who still holds the work, what is blocked and how to resume. Never close a chat or cancel a job just to simulate the handoff.
