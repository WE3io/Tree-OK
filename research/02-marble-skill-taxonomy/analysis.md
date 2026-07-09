# Marble Skill Taxonomy (open-source release)

Source: X post by Lionel Mora (@lionel_mora), captured 2026-07-09, 18:52 ([`assets/`](assets/)) · Repo: [withmarbleapp/os-taxonomy](https://github.com/withmarbleapp/os-taxonomy) · Released 2026-07-08.

## The announcement

Following "the amazing reaction to the Marble Curriculum," Marble open-sourced it. Engagement at capture: 215 replies · 976 reposts · 6.8K likes · **797K views**. Credits @guillaume_boni for building it; @withmarbleapp will keep investing in it. Framing: *"Getting AI and kids education right is likely one of the hardest and most important problems to crack over the next decade"* — a common, open, buildable basis is critical.

## What the repo actually contains

Pure data — no runtime. JSON + JSON Schemas + a dependency-free validator (`scripts/validate.mjs`).

| File | Contents |
|---|---|
| `data/topics.json` | **1,590 micro-topics** (`mt_…` ids): type, subject, domain, name, description, age range, graph `centrality`, mastery `evidence` criteria, parent-facing `assessmentPrompt` (with `{{name}}` placeholder), standards links. |
| `data/dependencies.json` | **3,221 prerequisite edges** — 2,025 `hard` / 1,196 `soft`, each with a one-line reason. |
| `data/curriculum-standards.json` | **7 curricula, 3,261 standards, 1,859 topic↔standard links** (NGSS, Common Core ELA/Math, UK National Curriculum, C3, IB PYP PSPE). |
| `data/clusters.json` | **183 parent-friendly summaries** per (subject, domain, age band). |
| `data/manifest.json` | Counts + SHA-256 checksums. |

**Topic types:** 810 conceptual · 512 procedural · 144 meta · 75 language · 49 representational.
**Subjects:** Science 547 · Math 503 · English 286 · History 90 · Personal & Social Development 88 · Life Skills 37 · Computing 21 · Learning to Learn 18.
**Age span:** 4–15.

## Our verification (2026-07-09)

- `node scripts/validate.mjs` → **passes** (structure, referential integrity, codes-only invariant, checksums).
- Independent check ([`verify-taxonomy.py`](verify-taxonomy.py)): the dependency graph is a **true DAG** — all 1,590 topics topologically sort, zero cycles, zero isolated topics, zero malformed age ranges.

## Notable details

- **Licensing is share-alike:** ODbL-1.0 (database) + CC-BY-SA-4.0 (content). Building on it creates obligations — see question 4.1 in [`../03-fields-and-questions.md`](../03-fields-and-questions.md).
- **Careful IP handling:** UK NC and Common Core ship full standard text; **NGSS, C3, and IB ship codes-only** pending rights clearance (`PROVENANCE.md` documents each source's terms). Any product surfacing full NGSS/C3/IB text inherits that clearance problem.
- **Coverage is uneven:** only 1,859 standard links across 1,590 topics — many topics (e.g. Computing/AI ones) have empty `standards`. Computing (21) and Learning to Learn (18) are thin.
- **What the graph does NOT encode:** difficulty calibration, time-on-task, spaced repetition, motivation. It gives *order*, not *pacing*.
- **Deliberately excluded from the release:** embeddings, child mastery beliefs (PII), teaching research, visualizations — a signal of what Marble considers its moat, and a reference point for our own data-governance line.
- Generated from an internal DB via an export tool (`exportTaxonomy.mjs`, referenced but not shipped). `generatedAt: 2026-07-08`.

## Why it matters to us

This is a free, validated, standards-anchored **prerequisite DAG of primary learning** — potentially our curriculum backbone, replacing months of authoring. Day-one computable features: frontier-of-mastery detection, remediation paths (reverse topological walk), priority ordering via centrality. The layers it lacks (pacing, difficulty, learner-state) are exactly where our proprietary value would sit.

## Open questions for the team

Start with [`../03-fields-and-questions.md`](../03-fields-and-questions.md) — especially the Education (§1), Data (§2), and Law/IP (§4) questions.
