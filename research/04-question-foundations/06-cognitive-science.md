# 6 · Cognitive Science — foundations

## Q6.1 — Should the tutor's interaction design branch on the five knowledge types?

**Working answer: yes — it's the highest-leverage low-cost personalization in the dataset, and the type distribution tells us which two modes to build first.**

The distribution: 810 CONCEPTUAL, 512 PROCEDURAL, 144 META, 75 LANGUAGE, 49 REPRESENTATIONAL. Two modes cover 83% of the graph:

| Type | Tutor mode | Grounding |
|---|---|---|
| CONCEPTUAL (810) | Explain → contrast cases → transfer probe ("would this work for…?") | Concept-learning research: examples + non-examples beat definitions |
| PROCEDURAL (512) | Model → guided practice → fade support → retrieval practice | Worked-example effect, then testing effect as fluency grows |
| LANGUAGE (75) | High-frequency spaced exposure + production, short sessions | Vocabulary acquisition is spacing-dominated |
| REPRESENTATIONAL (49) | Translate between representations (number line ↔ symbols ↔ objects) | Representational fluency work (CRA progression) |
| META (144) | Don't teach directly — prompt *around other topics* ("what will you try first?") | Metacognition transfers poorly as standalone lessons |

The META design choice matters most: Marble models metacognition as 18+144 first-class topics, but the research says these are practiced habits, not content. Recommend: META topics become **recurring prompt patterns woven into other sessions**, with mastery inferred from behavior over time — not "lessons."

Assessment should branch the same way (recognize/apply for conceptual, do-it for procedural, produce for language). The `evidence` criteria already read this way per type.

**Team decisions:** MVP scope = 2 modes or 5; whether META topics appear in the parent-facing map at all (they're invisible-by-design in sessions).

## Q6.2 — Age bands encode assumptions. Do we instrument to correct them empirically?

**Working answer: yes, deliberately and from day one — the bands are visibly authored artifacts, and the correction dataset is both product improvement and academic credibility.**

Evidence the bands are priors, not measurements: the start-age distribution comes in waves (256 topics start at 5, 129 at 6, 289 at 7, 147 at 8, 308 at 9) — that's authoring-batch structure, not a developmental curve. Bands also conflate "when curricula schedule it" with "when children can learn it," which are different facts.

Instrumentation is nearly free given doc 01's plan: we already log per-topic mastery attempts with age; the derived asset is a **readiness curve per topic** (P(mastery | age, prerequisites-met)) versus Marble's declared band. Divergences are: better product pacing, an upstream contribution (aggregated), and **publishable learning-progressions research** — the kind of result education-research groups value, which compounds into credibility with schools and hiring.

One caution: readiness curves measured on *our* user base carry selection bias (early adopters' kids ≠ population). Frame findings as "band calibration for our population" until the sample diversifies; don't market them as developmental truths (rule 3, doc 05).

**Team decisions:** whether to pre-register the research intent (cheap, raises credibility, forces rigor); IRB/ethics review path if we ever publish beyond aggregate calibration.

## Q6.3 — Where could a graph-driven tutor harm learning, and what are the guardrails for ages 4–7?

**Working answer: the graph's failure modes are all versions of "the map overrides the child" — five guardrails, three of them structural.**

Failure modes and guardrails:

1. **Prerequisite lockout boring an advanced learner.** Hard edges gate *recommendations*, never *access* (doc 02, Q2.3). A child who wants to try the thing tries the thing; the attempt is itself assessment.
2. **Soft edges treated as gates.** Structural rule already adopted: soft edges rank, never block. The data supports it — soft-edge `reason`s are "supports/enriches" statements.
3. **Assessment crowding out play.** The `assessmentPrompt`s are conversational by design — keep them that way. Guardrail: an **assessment budget** per session (for 4–7: minutes of anything test-shaped kept to a small fraction of session time; mastery inference leans on observation of play/practice rather than quizzing). Testing-effect benefits are real but accrue from *retrieval practice*, which for this age lives inside games, not question batteries.
4. **Frontier pressure.** A frontier of 166 "ready" topics (our demo number) presented as a to-do list is anxiety UX for a parent and a child. Show at most a handful of "ready now" suggestions; the full frontier is an internal construct.
5. **Session design against 4–7 cognitive load:** one new topic per session against the working-memory limits of the age; interleave familiar/new; end on success. The 28-level chains mean early gaps compound — which argues for *frequent low-stakes retrieval of old wins* (spacing), not for more assessment of new material.

The meta-guardrail: motivation research (self-determination theory) says autonomy is a first-class input at this age — the graph proposes, the child disposes. Our differentiation from "graph-driven drill app" is precisely that the DAG runs quietly underneath choice, not visibly on top of it.

**Team decisions:** the assessment-budget number and session length for 4–7 (needs a design spike with real families); whether children ever see their own map (parents: yes; children: age-gated design question we haven't answered).
