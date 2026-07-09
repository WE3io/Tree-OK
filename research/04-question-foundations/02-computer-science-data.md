# 2 · Computer Science & Data — foundations

## Q2.1 — What can we compute on day one, and what ships first?

**Working answer: all three candidate features work today — verified against the real data.**

Demonstrated on the actual dataset (2026-07-09):

- **Frontier-of-mastery:** simulate a learner who has mastered the 104 topics with `ageRangeEnd ≤ 6` → **166 topics** sit on the hard-prerequisite frontier ("Monitoring Comprehension", "Prepositions", "Joining Words with 'And'"…), 246 counting never-gated root topics. One set-intersection per learner; trivially fast at this scale (1,590 nodes / 3,221 edges fits in memory whole). Runnable: [`prototypes/frontier_demo.py`](../../prototypes/frontier_demo.py).
- **Remediation paths:** reverse topological walk works — "Decimals and fractions (age 11+)" resolves to **79 transitive prerequisites**, orderable by depth. The longest chain in the graph is 28 levels, so paths stay human-comprehensible.
- **Priority ordering:** `centrality` behaves as a foundational-ness score — the top of the list is one-to-one counting (1.0), "How Many in Total?" (0.97), pencil grip (0.665). Weight remediation by it so we fix load-bearing gaps first. (Caveat: History outlier, see doc 01, Q1.3.)

**Recommendation: ship frontier-of-mastery first.** It's the visible "aha" (here's exactly what your child is ready to learn and why), it forces us to build the mastery-state model that everything else needs, and remediation + prioritization then come almost free. One design rule from the start: **hard edges gate, soft edges only rank** (soft-edge reasons in the data are "supports/enriches" statements, not gates — e.g. *"Capital letter formation supports correct sizing in joined writing"*).

**Team decisions:** what counts as "mastered" for frontier purposes (all `evidence` criteria? threshold? decay over time?); whether the frontier is parent-facing, tutor-internal, or both at launch.

## Q2.2 — What breaks on a Marble v2, and what does the anti-corruption layer look like?

**Working answer: without isolation, everything user-facing breaks — the fix is one mapping table and a version pin, built before the first learner record.**

If `mt_…` ids leak into our learner records, a v2 with renamed/split/merged ids forces a migration of *user data*. The layer:

1. **Our stable concept id** (`we3_…`) is the only id learner data ever references.
2. **Mapping table** `we3_id ↔ (taxonomyVersion, mt_id)` — on v2, only this table changes; splits/merges become 1-to-N rows with a review queue.
3. **Version pin:** ingest only via the manifest's SHA-256 checksums (already shipped in `data/manifest.json`); our DB records which pinned snapshot it was built from. `CHANGELOG.md` says dataset releases are versioned independently of taxonomy `version` — expect churn.
4. **Overlay tables, not forks:** our corrections (edge fixes, new topics, difficulty) live as overlays referencing `we3_id`, so upstream updates merge instead of colliding — and the ODbL boundary stays visible (doc 04, Q4.1).

Cost: a day now. Cost of retrofitting after launch: a user-data migration with legal review attached.

**Team decisions:** none blocking — this is a "just do it" unless someone objects to the overlay architecture.

## Q2.3 — What happens when a real learner contradicts the graph?

**Working answer: treat the DAG as a prior, never as ground truth — and log every contradiction as training data.**

Design principles:

- **Evidence beats topology.** If a child demonstrates a topic's `evidence` criteria, they've mastered it — regardless of "missing" prerequisites. The graph then *suggests* checking the skipped hard prerequisites (a gap may resurface later), it never *denies* the mastery.
- **Bayesian knowledge tracing over the graph:** mastery of a topic raises the probability its prerequisites are also mastered (they're implied), and modestly raises readiness of what it unlocks. This turns each observation into inference across the neighborhood instead of one boolean.
- **Contradiction log:** every "mastered X without hard-prereq Y" event is a data point against edge X←Y. Aggregated, this is empirical edge validation — the strongest contribution we could eventually send upstream, and evidence for our own edge-correction overlay (doc 01, Q1.3).
- **Failure mode to avoid:** the "insulting lock" — a UI that tells an advanced 6-year-old they can't try fractions because pencil grip isn't checked off. Hard edges gate *recommendations*, not *access* (see doc 06, Q6.3).

**Team decisions:** the mastery-probability threshold at which we stop recommending prerequisite checks; whether contradiction data is shared upstream (aggregate, anonymized) or held as moat.
