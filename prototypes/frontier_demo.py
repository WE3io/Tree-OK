#!/usr/bin/env python3
"""Frontier-of-mastery and remediation-path demo on the Marble Skill Taxonomy.

Runs against the vendored snapshot in vendor/os-taxonomy — no setup, no
dependencies. This is the "see it in five minutes" companion to
research/04-question-foundations/02-computer-science-data.md.

Examples:
    # What is a learner ready for after mastering everything up to age 6?
    python3 prototypes/frontier_demo.py --mastered-through-age 6

    # Everything a learner must master before a target topic, in teaching order
    python3 prototypes/frontier_demo.py --path "Equivalent fractions"

    # Verify the vendored snapshot against its manifest checksums
    python3 prototypes/frontier_demo.py --verify

Design rules demonstrated (see decisions/0002):
  * hard edges gate readiness; soft edges only annotate
  * suggestions are ranked by centrality (foundational-ness) and capped —
    the full frontier is an internal construct, never a to-do list
"""
import argparse
import hashlib
import json
import sys
from collections import defaultdict, deque
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "vendor" / "os-taxonomy" / "data"


def load():
    topics = json.loads((DATA / "topics.json").read_text())["topics"]
    deps = json.loads((DATA / "dependencies.json").read_text())["dependencies"]
    return topics, deps


def verify():
    manifest = json.loads((DATA / "manifest.json").read_text())
    ok = True
    for name, meta in manifest["files"].items():
        digest = hashlib.sha256((DATA / name).read_bytes()).hexdigest()
        status = "OK" if digest == meta["sha256"] else "MISMATCH"
        ok &= digest == meta["sha256"]
        print(f"  {status:8} {name}")
    print("snapshot intact" if ok else "snapshot MODIFIED — do not trust analysis")
    return 0 if ok else 1


def frontier(topics, deps, mastered_ids, limit):
    prereqs = defaultdict(list)
    for e in deps:
        prereqs[e["topicId"]].append((e["prerequisiteId"], e["strength"]))
    ready = [
        t for t in topics
        if t["id"] not in mastered_ids
        and all(p in mastered_ids for p, s in prereqs[t["id"]] if s == "hard")
    ]
    ready.sort(key=lambda t: -t["centrality"])
    print(f"mastered: {len(mastered_ids)} topics -> frontier: {len(ready)} topics ready")
    print(f"top {min(limit, len(ready))} suggestions (by centrality):\n")
    for t in ready[:limit]:
        soft = [p for p, s in prereqs[t["id"]] if s == "soft" and p not in mastered_ids]
        note = f"  ({len(soft)} soft prereq(s) still open)" if soft else ""
        print(f"  [{t['subject']}] {t['name']}  (ages {t['ageRangeStart']}-{t['ageRangeEnd']}, "
              f"centrality {t['centrality']:.2f}){note}")
        print(f"      first evidence of mastery: {t['evidence'][0] if t['evidence'] else '-'}")


def remediation_path(topics, deps, target_name):
    byid = {t["id"]: t for t in topics}
    matches = [t for t in topics if target_name.lower() in t["name"].lower()]
    if not matches:
        sys.exit(f"no topic matching {target_name!r}")
    target = matches[0]
    if len(matches) > 1:
        print(f"note: {len(matches)} matches, using '{target['name']}' "
              f"(ages {target['ageRangeStart']}-{target['ageRangeEnd']})\n")

    prereqs = defaultdict(list)
    for e in deps:
        prereqs[e["topicId"]].append((e["prerequisiteId"], e["strength"]))

    # collect transitive prerequisites, then order by depth (teaching order)
    needed, stack = set(), [target["id"]]
    while stack:
        for p, _ in prereqs[stack.pop()]:
            if p not in needed:
                needed.add(p)
                stack.append(p)

    depth = {}

    def d(node):
        if node not in depth:
            depth[node] = 0  # placeholder guards against pathological cycles
            depth[node] = max((d(p) + 1 for p, _ in prereqs[node]), default=0)
        return depth[node]

    sys.setrecursionlimit(10000)
    ordered = sorted(needed, key=d)
    print(f"'{target['name']}' (ages {target['ageRangeStart']}-{target['ageRangeEnd']}) "
          f"has {len(needed)} transitive prerequisites.\nteaching order (level: topic):\n")
    for tid in ordered:
        t = byid[tid]
        print(f"  L{d(tid):>2}  [{t['subject'][:4]}] {t['name']}")
    print(f"\n  L{d(target['id']):>2}  TARGET: {target['name']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mastered-through-age", type=int, metavar="N",
                    help="simulate a learner who mastered every topic with ageRangeEnd <= N")
    ap.add_argument("--path", metavar="TOPIC", help="show ordered prerequisites for a topic (substring match)")
    ap.add_argument("--limit", type=int, default=10, help="max frontier suggestions to show (default 10)")
    ap.add_argument("--verify", action="store_true", help="check vendored snapshot against manifest checksums")
    args = ap.parse_args()

    if args.verify:
        sys.exit(verify())
    topics, deps = load()
    if args.path:
        remediation_path(topics, deps, args.path)
    elif args.mastered_through_age is not None:
        mastered = {t["id"] for t in topics if t["ageRangeEnd"] <= args.mastered_through_age}
        frontier(topics, deps, mastered, args.limit)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
