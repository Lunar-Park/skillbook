# Coverage check

Record the inventory **before** drafting the replacement assignments. In a private scratch folder save a JSON file like this one. Run Python 3.9+ with `python3 -I <skill-folder>/scripts/coverage.py <map.json>`.

```json
{
  "changed": ["binary"],
  "consumers": {"binary": ["launcher"], "launcher": ["nightly"], "nightly": []},
  "plan": {
    "binary": {"action":"bridge","owner":"Builder","after":[],"proof":"Both names start the same build","recovery":"Keep previous binary"},
    "launcher": {"action":"switch","owner":"Integrator","after":["binary"],"proof":"Open existing project with new name","recovery":"Restore previous launcher"},
    "nightly": {"action":"keep","owner":"Operator","after":["launcher"],"proof":"Dry run resolves old name once","recovery":"Use old launcher"}
  }
}
```

List every duty as a separate ID. Include unchanged consumers. An empty list means you checked that leaf. Trace from each changed ID to everyone relying on it. A shared dependency can form a cycle. Separately record prerequisite IDs under `after` for the review sequence, which must be acyclic. Split bridge creation from its later removal if needed.

Each affected duty gets one accountable owner, an action (keep, bridge, switch, hold, retire later), a specific proof and a recovery step. A held row can have a review position but cannot release another active step.

Exit 2 means unreadable or malformed input. Exit 1 means a planning gap. Exit 0 means the declared map passed structural checks. A missing real-world edge, a made-up owner, an inadequate test or a missing approval can still invalidate it. Never execute the proposed order automatically.
