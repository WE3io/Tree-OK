# Related fields, and 3 strategy questions per field

> Working answers to every question below now live in [`04-question-foundations/`](04-question-foundations/) — start there; this doc remains the question index.

Both source posts sit at the intersection of several professional and academic fields. For each field, three questions relevant to our AI education startup, generated with a hybrid of three thinking lenses applied in a fixed order:

1. **First principles** — what raw asset do these posts actually give us, stripped of hype? *(the opportunity)*
2. **Second-order / systems thinking** — what does building on it cause downstream? *(the strategy)*
3. **Inversion** — what would make this asset hurt us instead? *(the risk)*

Reduced to first principles: Marble gives us a **free, validated, standards-anchored prerequisite DAG of primary learning**. The Instagram post gives us a **live demonstration of how knowledge-graph visuals travel on social media** — including how engagement is manufactured with unverifiable claims.

## The fields

- **Education & Learning Sciences** — curriculum design/mapping; standards & policy (NGSS, Common Core, DfE, C3, IB); learning progressions & prerequisite modeling; mastery/competency-based learning; assessment design & psychometrics; AI in education (adaptive learning, ITS, knowledge tracing); primary pedagogy.
- **Computer Science & Data** — knowledge representation & ontologies; graph theory & algorithms (DAGs, topological sort, centrality); data engineering & open-data publishing (JSON Schema, integrity, checksums, versioning); data visualization; software engineering practice.
- **Knowledge Management** — PKM (Obsidian, second brain, Zettelkasten, MOCs); information architecture.
- **Law & Intellectual Property** — open licensing (ODbL, CC BY-SA, OGL, purpose-limited CCSS, NGSS trademark); rights clearance & provenance; data governance & child privacy (COPPA, GDPR-K).
- **Media, Marketing & Communication** — content marketing & growth systems; virality mechanics; media literacy & misinformation; open-source as marketing / devrel.
- **Cognitive Science** — cognitive development & age-banding; concept learning; conceptual vs. procedural vs. representational knowledge.

The common thread: **representing knowledge as a graph** — personal content-production knowledge in one post, a formal standards-aligned map of childhood learning in the other, both leveraged as viral social content.

---

## 1. Education & Learning Sciences

1. **(First principles)** Which parts of our product roadmap were budgeted for "build a curriculum model" — and how much of that is now a solved problem if we adopt Marble's DAG as our backbone? The `evidence` and `assessmentPrompt` fields are pre-written learning objectives and formative-assessment starters for 1,590 concepts.
2. **(Second order)** If we compute personalized learning paths from the prerequisite graph, how do we handle the pedagogy the graph *doesn't* encode — difficulty calibration, time-on-task, spaced repetition, motivation? A DAG gives *order*, not *pacing*; what data do we generate ourselves to fill that layer, and does that become our proprietary moat?
3. **(Inversion)** Where would Marble's judgment calls actively mislead our learners? Hard/soft edges and age bands are one team's opinion ("it's not perfect"); which subjects do we audit against learning-progressions research first — especially the thin ones (Computing: 21 topics, Learning to Learn: 18)?

## 2. Computer Science & Data

1. **(First principles)** What can we compute from the graph on day one — frontier-of-mastery detection (all prerequisites met, topic not yet mastered), remediation paths via reverse topological walk, priority ordering via `centrality` — and which becomes our first shippable feature?
2. **(Second order)** If Marble releases v2 with changed IDs or restructured edges, what breaks? Should we design an anti-corruption layer now — our own stable concept IDs mapped to theirs, manifest checksums as version pins — so upstream churn never forces a user-data migration?
3. **(Inversion)** What happens when a learner's actual knowledge contradicts the graph — a child who mastered a topic while "missing" a hard prerequisite? If our algorithms treat the DAG as ground truth rather than a prior updated by evidence (e.g. Bayesian knowledge tracing over the graph), where does the product feel rigid or insulting?

## 3. Knowledge Management

1. **(First principles)** People are demonstrably fascinated by knowledge as an explorable graph (both posts). What would a learner- or parent-facing "map of your child's learning" look like, and do Marble's 183 clusters give us the ready-made grouping layer for it?
2. **(Second order)** If teachers/parents can annotate and extend the graph (notes, custom topics, local curriculum), we're building a PKM tool on a shared taxonomy — how do we architect the boundary between the canonical open layer and the private user layer so contributions can flow upstream without leaking user data?
3. **(Inversion)** When does graph visualization become theater? The Instagram vault was stunning and almost certainly fake — what design tests distinguish "this map helps a parent decide" from "this map is engagement bait"?

## 4. Law & Intellectual Property

1. **(First principles)** ODbL 1.0 and CC-BY-SA 4.0 are both **share-alike** — if we build on Marble's data and improve it (our own edges, difficulty ratings, new topics), exactly which additions must we publish under the same terms, and does the ODbL "produced work" carve-out let our app outputs stay proprietary while only database improvements are shared?
2. **(Second order)** Marble ships NGSS, C3, and IB as codes-only because they couldn't clear rights — if we display full standard text to US teachers (a near-certain feature request), we inherit that clearance problem. Do we budget for WestEd/NCSS licensing conversations now, and what's the interim UX (link out rather than display)?
3. **(Inversion)** What's our exposure if we *ignore* the licensing layers — an engineer bulk-imports the data and we later can't untangle ODbL-derived records from proprietary ones? Marble excluded child mastery data as PII; what's our equivalent data-governance line (COPPA, GDPR-K, state student-privacy laws) before we collect our first learner record?

## 5. Media, Marketing & Communication

1. **(First principles)** Both posts prove the same distribution insight: a rotating knowledge-graph visual plus a bold claim earns six-figure organic reach (797K views on the Marble post). What visual artifact does *our* product naturally generate — a child's learning map, a mastery constellation — that becomes our repeatable, honest version of the format?
2. **(Second order)** Marble open-sourced explicitly as a growth and credibility move — goodwill, contributors, and press in one release. What could we open-source that recruits the community we need (difficulty calibrations? an assessment item bank?) without giving away the moat?
3. **(Inversion)** The Instagram post manufactured virality with an unverifiable "leaked" claim and a "whether verified or not" hedge — the playbook we must *not* copy in education, where trust is the whole business. What's our editorial red line, and how do we make our claims (learning outcomes especially) verifiable by default?

## 6. Cognitive Science

1. **(First principles)** Marble's five knowledge types (conceptual / procedural / representational / language / meta) imply different teaching and assessment strategies — should our AI tutor's interaction design branch on this field, e.g. explanation-and-example for the 810 conceptual topics vs. practice-and-feedback for the 512 procedural ones?
2. **(Second order)** The age bands encode developmental assumptions (span 4–15). If our AI adapts to the child in front of it rather than the band, we accumulate data on where the bands are wrong — is "empirically corrected developmental sequencing" a research asset we deliberately instrument for, possibly as publishable work that builds academic credibility?
3. **(Inversion)** Where could an AI tutor built on this graph harm learning — enforcing prerequisites so strictly it bores an advanced learner, treating a `soft` edge as a gate, or running `assessmentPrompt` checks so often that assessment crowds out play? What do cognitive-load and motivation research say our guardrails should be for ages 4–7, where the graph starts?
