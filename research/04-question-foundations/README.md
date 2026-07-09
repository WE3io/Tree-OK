# Question foundations

Working answers to the 18 questions in [`../03-fields-and-questions.md`](../03-fields-and-questions.md) — one doc per field. Each question gets a **working answer** (grounded, where possible, in computation on the actual Marble dataset — see [`../02-marble-skill-taxonomy/verify-taxonomy.py`](../02-marble-skill-taxonomy/verify-taxonomy.py) and the "Dataset facts" boxes), a **recommendation**, and the **decisions the team still owns**.

These are foundations, not conclusions. Disagree in a PR.

| Doc | Field | Headline finding |
|---|---|---|
| [01-education-learning-sciences.md](01-education-learning-sciences.md) | Education & Learning Sciences | Adopting Marble replaces most of a curriculum-authoring workstream, but **49% of topics have no standards link** and the Computing subject contains **zero programming** — audit before trusting. |
| [02-computer-science-data.md](02-computer-science-data.md) | Computer Science & Data | Frontier detection, remediation paths, and centrality-based prioritization work today (demo numbers inside). Wrap the dataset in an anti-corruption layer from day one. |
| [03-knowledge-management.md](03-knowledge-management.md) | Knowledge Management | Clusters give a ready-made map grouping layer — but only for 5 of 8 subjects. Canonical/private layer split proposed. |
| [04-law-ip.md](04-law-ip.md) | Law & IP | Share-alike is manageable via the ODbL produced-work carve-out **if** we architect the boundary now. Interim rule: never display NGSS/C3/IB full text. |
| [05-media-marketing.md](05-media-marketing.md) | Media, Marketing & Communication | The honest version of the viral graph format is the learner's own map. Proposed editorial red lines. |
| [06-cognitive-science.md](06-cognitive-science.md) | Cognitive Science | Branch tutor interaction on the 5 knowledge types; treat age bands as priors; guardrails for ages 4–7 proposed. |

## Dataset facts referenced throughout

Computed 2026-07-09 against os-taxonomy v1 (`generatedAt: 2026-07-08`):

- 1,590 topics · 3,221 edges (2,025 hard / 1,196 soft) · verified DAG, no cycles, no isolated topics.
- **Standards coverage is uneven:** English 86%, PSD 57%, Math 54%, Science 46%, **History / Life Skills / Computing / Learning to Learn 0%**. 772 topics (49%) have no standards link.
- **Centrality top-15 is dominated by early-years Math/English** (one-to-one counting = 1.0, pencil grip = 0.665). One outlier: "Modern Archaeology and Egyptian Ethics" (History, ages 10–12) at 0.473.
- Graph shape: 100 root topics, 327 leaves, longest prerequisite chain **28 levels** (ending at "Relative Motion"). Only **5% of edges cross subjects**.
- Demo: "Decimals and fractions (age 11+)" has **79 transitive prerequisites**. Mastering the 104 topics with ageRangeEnd ≤ 6 puts **166 topics** on the hard-prerequisite frontier (246 counting never-gated root topics — run `prototypes/frontier_demo.py --mastered-through-age 6`).
- Clusters cover only **5 of 8 subjects** (none for Computing, Life Skills, Learning to Learn); age bands 5–10.
- Computing (21 topics) is **all conceptual AI literacy** — no programming, algorithms, or data representation. Learning to Learn (18) is a clean metacognition progression.
