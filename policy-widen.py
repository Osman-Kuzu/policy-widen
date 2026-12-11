#!/usr/bin/env python3
"""Print IAM actions added between two JSON policies, and resources that became *."""
import json
import sys
from pathlib import Path


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    return [str(value)]


def collect(doc):
    actions, resources = set(), set()
    statements = doc.get("Statement", [])
    if isinstance(statements, dict):
        statements = [statements]
    for st in statements:
        actions.update(as_list(st.get("Action")))
        resources.update(as_list(st.get("Resource")))
    return actions, resources


def main(argv):
    if len(argv) != 3:
        print("usage: python policy-widen.py <old.json> <new.json>", file=sys.stderr)
        return 2
    old_a, old_r = collect(json.loads(Path(argv[1]).read_text(encoding="utf-8")))
    new_a, new_r = collect(json.loads(Path(argv[2]).read_text(encoding="utf-8")))
    lines = []
    for action in sorted(new_a - old_a):
        lines.append(f"action added: {action}")
    if "*" in new_r and "*" not in old_r:
        lines.append("resource widened to *")
    if not lines:
        print("policy-widen: no added action and resource did not become *")
        return 0
    for line in lines:
        print(line)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
