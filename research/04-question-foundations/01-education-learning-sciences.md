# 1 · Education & Learning Sciences — foundations

## Q1.1 — How much of "build a curriculum model" does Marble solve for us?

**Working answer: roughly the first 60–70% of the authoring workstream, unevenly.**

What we get for free, per topic: a name, plain-language description, age band, mastery `evidence` criteria (typically 2–4 observable behaviors), a parent-voiced `assessmentPrompt`, a knowledge-type tag, and its position in a reasoned prerequisite graph. That is the expensive, judgment-heavy part of curriculum authoring — for 1,590 topics across 8 subjects.

What we do **not** get:

- **Standards anchoring is half-real.** The X post says "anchored in the US and UK curriculums, standard by standard," but only 51% of topics carry a standards link (English 86%, Math 54%, Science 46%, **History/Life Skills/Computing/Learning to Learn: 0%**). For four subjects the alignment claim is aspirational.
- **No teaching content.** Topics say *what* to master, not *how* to teach it. All instructional material, examples, exercises, and item banks are ours to build.
- **No difficulty/pacing layer** (see doc 02 and Q1.2).

**Recommendation:** adopt Marble as the backbone for **Math, English, and Science** (85% of topics, strongest standards coverage) and treat the other five subjects as "Marble-inspired drafts" requiring our own authoring pass.

**Team decisions:** (a) confirm which subjects our MVP needs; (b) reallocate whatever curriculum-authoring budget existed toward the layers Marble lacks (items, pacing, teaching content).

## Q1.2 — The graph gives order, not pacing. What fills that layer, and is it our moat?

**Working answer: yes — this layer is the moat, and it's built from learner interaction data Marble deliberately withheld.**

Marble's manifest lists what they excluded from the open release: *embeddings, child mastery beliefs (PII), teaching research, visualizations*. That list is effectively their moat statement — and a map of ours. The graph is a static prior; the value layer is dynamic:

| Missing layer | How we generate it |
|---|---|
| Difficulty calibration | Item-response data from our own assessments (IRT per topic) |
| Time-on-task | Session telemetry per topic per age |
| Retention / spacing | Scheduled re-checks of `evidence` criteria → forgetting curves per topic type |
| Motivation / engagement | Completion vs. abandonment on paths, per child |
| Edge validity | Empirical pass rates of learners who skipped a "hard" prerequisite (see Q2.3) |

**Recommendation:** instrument for all five from the first user. Store them keyed to **our** concept IDs (doc 02, Q2.2) so the moat layer is cleanly separable from the ODbL layer (doc 04, Q4.1).

**Team decisions:** which single layer to calibrate first (suggest difficulty — it feeds assessment quality immediately); what our minimum-data bar is before we let a layer influence path decisions.

## Q1.3 — Where would Marble's judgment calls mislead learners? What do we audit first?

**Working answer: audit found concrete problems already. Priority: Computing, then the centrality outliers, then hard-edge spot checks.**

Findings from this pass:

1. **Computing is not a computing curriculum.** All 21 topics are conceptual AI literacy ("AI in Daily Life", "Deepfakes", "Bias in AI Systems"). There is no programming, no algorithms beyond "Step-by-Step Instructions", no data representation — i.e., it does **not** cover the UK NC Computing programme of study (which mandates programming from KS1) and has 0% standards links. Excellent AI-literacy strand; do not present it as "Computing."
2. **Centrality outlier smell:** "Modern Archaeology and Egyptian Ethics" (History, ages 10–12) ranks #8 in the whole graph at 0.473, among early-counting topics. Either History's subgraph funnels through it artificially or edge quality there is off — inspect its edges before using centrality for prioritization in History.
3. **Learning to Learn holds up.** The 18 metacognition topics form a sensible 5→11 progression ("Asking for Help" → "Setting Learning Goals"). Thin but usable.
4. **Age bands cluster oddly** (289 topics start at 7, 308 at 9 — authoring in waves, not a smooth developmental curve). Treat bands as ±1-year priors, not gates (doc 06, Q6.2).

**Recommendation:** a structured audit, in order: (1) Computing — decide rename-vs-extend; (2) all topics with centrality z-score outliers within their subject; (3) random-sample 50 hard edges per core subject against learning-progressions literature (Common Core progressions docs, NGSS foundation boxes) and score the `reason` field's plausibility.

**Team decisions:** who owns the audit rubric; whether audit fixes go upstream as PRs to Marble (visibility + goodwill; see doc 05, Q5.2) or stay in our overlay.
