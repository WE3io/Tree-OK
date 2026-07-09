# 4 · Law & Intellectual Property — foundations

> ⚠️ Working analysis by a non-lawyer for internal planning. Get counsel's sign-off on Q4.1 and Q4.3 before the first learner record or the first commercial release built on this data.

## Q4.1 — What does share-alike actually oblige us to publish, and does the produced-work carve-out protect the app?

**Working answer: the ODbL's produced-work carve-out very likely protects the app experience; what it does NOT protect is our *improvements to the database itself* — so the moat must live in data that is arguably not a derivative of Marble's.**

The structure (ODbL 1.0 for the database, CC-BY-SA 4.0 for content — Marble's own reading in `LICENSE-CONTENT`):

- **Using the DB internally, serving learning paths, rendering maps** → these are ODbL **"produced works."** We must attribute ("contains information from the Marble Skill Taxonomy, made available under ODbL") but produced works are not themselves share-alike.
- **Modifying the graph** (fixing edges, adding topics, re-banding ages) → a **derivative database.** ODbL share-alike triggers only when we *publicly convey* it. Serving query results/produced works from it is not conveying the database — but note ODbL §4.5(b)'s honeypot-ish clause: if we use a derivative DB publicly, a recipient can request a copy of it. Practical stance: assume our *corrections to Marble's records* are publishable and plan accordingly (it's also the goodwill play, doc 05, Q5.2).
- **Our independent data** — difficulty calibrations, time-on-task, mastery models, item banks, teaching content keyed to our own `we3_id`s — is a separate database of our own facts *about* topics, not an adaptation of Marble's data. Kept structurally separate (the overlay architecture, docs 02–03), the share-alike argument for it is weak. Kept commingled in one table, it inherits doubt.
- **CC-BY-SA content layer:** if we display Marble's `description`/`evidence`/`assessmentPrompt` text verbatim or lightly edited, that *display text* carries BY-SA (attribution + share-alike on adaptations). If we rewrite topic copy in our own voice from the underlying facts, our copy is ours. Decide per surface.

**Recommendation:** architecture is the legal strategy — the three-layer split in doc 03 *is* the compliance mechanism. Add attribution now (app footer + docs page). Treat "our edge-corrections may need to be public" as a feature, not a leak.

**Team decisions:** counsel review; whether parent-facing topic copy reuses Marble text (BY-SA, attribution UI) or is rewritten (clean, but 1,590 topics of copywriting).

## Q4.2 — We'll be asked to show full standard text (NGSS/C3/IB). What now, what later?

**Working answer: inherit Marble's discipline immediately; budget the clearance work only when a customer segment demands it.**

Marble ships those three sources codes-only because the rights aren't clearable by default: NGSS text is NAP-copyrighted and *NGSS®* is a WestEd trademark with an approval process for commercial use; C3 needs NCSS permission; IB is the most restrictive. Common Core full text is included but under a **purpose-limited license** ("purposes that support the Common Core State Standards Initiative") — fine for standards-aligned education products, but it is not ODbL and shouldn't be treated as freely remixable.

Interim UX that needs no clearance: show the **code** ("NGSS 1-ESS1-1"), our **own paraphrase of the topic** (our copy, not the standard's text), and a **link out** to the official standard. Required notices ship with the data (CCSS copyright line, OGL attribution for UK NC, WestEd non-endorsement disclaimer if we reference NGSS) — put them in the app's legal page from day one, they're free.

**Team decisions:** whether US-teacher workflows are near-term roadmap (if yes, start the WestEd conversation early — it has an approval queue); who owns the notices page.

## Q4.3 — What's our exposure if we ignore the layers, and where's our PII line?

**Working answer: the failure mode is contamination-by-convenience, and the PII line should be drawn stricter than Marble's — because we hold what they wouldn't even open-source.**

*License contamination:* the realistic accident is an engineer bulk-importing `topics.json` into the product DB "to move fast," then months of our annotations accreting onto Marble's rows. Untangling ODbL-derived from proprietary records post-hoc is expensive and the ambiguity itself is leverage against us (worst case: an argument that the commingled DB is a derivative database subject to share-alike). Prevention is the already-specified overlay architecture plus one CI rule: **no `mt_` id may appear as a foreign key in learner-data tables.** Cheap, mechanical, enforceable.

*Privacy:* our learner-state layer is exactly the "child mastery beliefs (PII)" Marble refused to publish — and we're subject to COPPA (under-13 users → verifiable parental consent, minimal collection), GDPR-K where applicable, and US state student-privacy laws (SOPIPA-style: no ads on student data, deletion rights) if we sell to schools. Draw the line now:

1. Mastery/telemetry data is never in any publishable or upstream-flowing layer — aggregation isn't enough by itself; k-anonymity thresholds before any aggregate leaves the private layer.
2. Child-directed surfaces collect the minimum: the `{{name}}` placeholder in assessment prompts is a design nicety, not a license to store profiles.
3. Data-deletion is designed in (a parent deletes a child → the mastery graph goes with it), which is only tractable because of the layer separation.

**Team decisions:** counsel pass on COPPA consent flow before first learner record; whether we self-certify to a student-privacy pledge early (sales asset for school deals).
