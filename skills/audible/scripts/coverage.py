"""Check a proposed pivot against a separately recorded dependency inventory."""
import argparse
import json
import sys
from graphlib import TopologicalSorter, CycleError
from pathlib import Path


def label(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "?", "unknown", "unassigned", "tbd", "todo", "none"
    }


def labels(items):
    return isinstance(items, list) and all(map(label, items)) and len(items) == len(set(items))


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"repeated key {key}")
        obj[key] = value
    return obj


def check(doc):
    if not isinstance(doc, dict) or set(doc) != {"changed", "consumers", "plan"}:
        raise ValueError("expected changed, consumers and plan")
    roots, graph, plan = doc["changed"], doc["consumers"], doc["plan"]
    if not labels(roots) or not roots or not isinstance(graph, dict) or not isinstance(plan, dict):
        raise ValueError("supply changed IDs, a consumer map and a plan map")
    for node, children in graph.items():
        if not label(node) or not labels(children):
            raise ValueError(f"invalid inventory at {node}")
    impacted = set()
    queue = roots.copy()
    while queue:
        key = queue.pop()
        if key in impacted:
            continue
        if key not in graph:
            raise ValueError(f"missing inventory for {key}, use [] for an inspected leaf")
        impacted.add(key)
        queue.extend(graph[key])

    gaps, order = [], TopologicalSorter()
    for key in sorted(impacted):
        row = plan.get(key)
        if not isinstance(row, dict):
            gaps.append(f"{key} uncovered")
            continue
        if set(row) - {"owner", "action", "proof", "recovery", "after"}:
            gaps.append(f"{key} unexpected fields")
        for field in ("owner", "proof", "recovery"):
            if not label(row.get(field)):
                gaps.append(f"{key} missing {field}")
        if row.get("action") not in ("keep", "bridge", "switch", "hold", "retire later"):
            gaps.append(f"{key} missing or invalid action")
        after = row.get("after")
        if not labels(after) or set(after) - impacted:
            gaps.append(f"{key} invalid prerequisites")
            continue
        order.add(key, *after)
        if row.get("action") != "hold":
            for dependency in after:
                previous = plan.get(dependency)
                if isinstance(previous, dict) and previous.get("action") == "hold":
                    gaps.append(f"{key} depends on held {dependency}")
    for key in sorted(set(plan) - impacted):
        gaps.append(f"{key} outside impact map")
    try:
        sequence = list(order.static_order())
    except CycleError as error:
        gaps.append("circular prerequisites " + " -> ".join(error.args[1]))
        sequence = []
    return gaps, sorted(impacted), sequence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="local JSON map, see references/coverage.md")
    args = parser.parse_args()
    try:
        gaps, affected, sequence = check(json.loads(
            args.file.read_text(encoding="utf-8"), object_pairs_hook=unique))
    except (ValueError, OSError, RecursionError) as error:
        print(f"Invalid map — {error}", file=sys.stderr)
        return 2
    print("Affected — " + ", ".join(affected))
    if gaps:
        print(*gaps, sep="\n")
        return 1
    print("Proposed review order — " + " → ".join(sequence))
    print("Declared coverage only. Check evidence, acceptance and authority separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
