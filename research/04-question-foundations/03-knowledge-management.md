# 3 · Knowledge Management — foundations

## Q3.1 — What does a parent-facing "map of your child's learning" look like, and do Marble's clusters give us the grouping layer?

**Working answer: clusters are the right grouping layer for the map — but they only cover 5 of 8 subjects, and the map must be state-first, not graph-first.**

What the data supports: 183 clusters, each a parent-friendly paragraph per (subject, domain, age band) — e.g. Grammar & Punctuation at age 5: *"Your child is learning the building blocks of writing…"*. That's a ready-made middle zoom level: **subject → domain cluster → topic**, with pre-written parent copy at the middle tier. Gaps: **no clusters for Computing, Life Skills, or Learning to Learn** (we'd author ~30 in Marble's style), and cluster age bands stop at 10 while topics run to 15.

Design stance (informed by the Instagram post): parents don't need the hairball — the full 1,590-node force-directed graph is spectacle, not decision support. The parent map should render **mastery state, frontier, and next steps** on the cluster structure, with the full graph as an optional "explore" view. Both source posts prove the explore view has share value (Q5.1); it just shouldn't be the primary UI.

**Team decisions:** which zoom level is the home screen (recommend: domain clusters with mastery fill + a "ready now" frontier strip); whether we author the ~30 missing clusters immediately or hide uncovered subjects from the map at MVP.

## Q3.2 — If users can annotate/extend the graph, how do we separate the canonical layer from the private layer?

**Working answer: three-layer architecture, decided by *who may see it* — and it's the same boundary the licensing needs (doc 04), so we build it once.**

1. **Canonical layer** — Marble's data, pinned by checksum, immutable, ODbL. Never edited in place.
2. **Our overlay** — corrections, new topics, difficulty/pacing data, authored clusters, all keyed to `we3_id` (doc 02, Q2.2). Partially publishable — by choice (doc 05, Q5.2) or by share-alike obligation (doc 04, Q4.1).
3. **Private user layer** — a teacher's notes, a parent's custom topics, a school's local curriculum mapping, and all learner mastery state. Never publishable, never mixed into layers 1–2, holds all the PII. Marble's own exclusion list ("child mastery beliefs (PII)") is the precedent.

Upstream flow: a user annotation can *propose* an overlay change (e.g. "this edge is wrong"), which goes through our review before entering layer 2 — the same review gate keeps PII and license contamination out.

**Team decisions:** whether user-proposed corrections are in MVP scope at all (suggest: no UI, but log the signal from Q2.3's contradiction data); who reviews overlay changes.

## Q3.3 — When does graph visualization become theater? What design tests keep us honest?

**Working answer: four tests, derived directly from what the fake Obsidian vault fails.**

The Instagram vault is the perfect negative example — beautiful, symmetrical, and (almost certainly) generated for the camera. Tests for any viz we ship:

1. **The decision test.** Name the decision a parent makes differently after seeing it. The frontier strip passes ("start fractions this week"); a rotating hairball fails.
2. **The zoom-truth test.** Every rendered dot must resolve to a real, inspectable thing (a topic with name, evidence, history). The fake vault fails exactly here — its "notes" are filler that exists only to be dots.
3. **The asymmetry test.** Honest data is lumpy. Marble's real graph has a 503-topic Math cluster next to an 18-topic metacognition strand, 100 roots, a 28-level chain — if our render looks like a perfect mandala, we're decorating, not informing.
4. **The screenshot test.** If a screenshot circulates with zero context, is every visible claim still true? (This is the test the "GODMODE" post is engineered to exploit.)

**Recommendation:** adopt these as review criteria for any learner-facing or marketing visualization; theater-only renders are allowed *only* in explicitly-labeled marketing contexts and must still pass test 4.

**Team decisions:** none blocking — adopt or amend the tests.
