#!/usr/bin/env python3
"""Independent integrity checks for the Marble Skill Taxonomy.

Complements the dataset's own `scripts/validate.mjs` with graph-level checks:
DAG property (no cycles), isolated topics, age-range sanity, and summary stats.

Usage:
    git clone --depth 1 https://github.com/withmarbleapp/os-taxonomy.git
    python3 verify-taxonomy.py os-taxonomy
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

data = Path(sys.argv[1] if len(sys.argv) > 1 else "os-taxonomy") / "data"
topics = json.loads((data / "topics.json").read_text())["topics"]
deps = json.loads((data / "dependencies.json").read_text())["dependencies"]

ids = {t["id"] for t in topics}

# DAG check via Kahn's algorithm: every topic sorts iff there are no cycles.
adj = defaultdict(list)
indegree = Counter()
for e in deps:
    adj[e["prerequisiteId"]].append(e["topicId"])
    indegree[e["topicId"]] += 1
queue = [i for i in ids if indegree[i] == 0]
sorted_count = 0
while queue:
    node = queue.pop()
    sorted_count += 1
    for nxt in adj[node]:
        indegree[nxt] -= 1
        if indegree[nxt] == 0:
            queue.append(nxt)

linked = {e[k] for e in deps for k in ("topicId", "prerequisiteId")}
bad_ages = [t["id"] for t in topics if t["ageRangeStart"] > t["ageRangeEnd"]]

print(f"topics: {len(topics)}, edges: {len(deps)}")
print(f"DAG (no cycles): {sorted_count == len(ids)} ({sorted_count}/{len(ids)} sorted)")
print(f"isolated topics (no edges): {len(ids - linked)}")
print(f"malformed age ranges: {len(bad_ages)}")
print(f"edge strengths: {dict(Counter(e['strength'] for e in deps))}")
print(f"topic types: {dict(Counter(t['type'] for t in topics))}")
print(f"age span: {min(t['ageRangeStart'] for t in topics)}-{max(t['ageRangeEnd'] for t in topics)}")

ok = sorted_count == len(ids) and not bad_ages and not (ids - linked)
sys.exit(0 if ok else 1)
