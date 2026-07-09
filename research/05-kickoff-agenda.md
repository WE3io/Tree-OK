# Kickoff: 30 minutes, three decisions

**Pre-read (15 min, before the meeting):** [`04-question-foundations/README.md`](04-question-foundations/README.md) — just the index and the dataset-facts box. Optional: run `python3 prototypes/frontier_demo.py --mastered-through-age 6` to see the thing work.

**Goal:** resolve only the three decisions that block everything else. Everything downstream proceeds async in the GitHub issues.

## Agenda

**1. MVP subject scope — 10 min** *(blocks: curriculum work, audit scope, map design)*
Proposal on the table: Math + English + Science as the Marble-backed core (85% of topics, best standards coverage); other subjects deferred or treated as Marble-inspired drafts. Decide: accept / narrow to fewer subjects / add one.
→ Record in issue "Decision: MVP subject scope".

**2. Three-layer data architecture — 10 min** *(blocks: all engineering, legal posture, privacy design)*
[`decisions/0001`](../decisions/0001-three-layer-data-architecture.md) is accepted-unless-challenged. This is the challenge window: any objection to canonical/overlay/private with the `mt_` id CI rule? If none, status flips to accepted and engineering can start the mapping table.

**3. Taxonomy audit ownership — 10 min** *(blocks: trusting the data in product)*
The audit found real issues (Computing has no programming; History centrality outlier; 0% standards links on four subjects). Decide: who owns the audit rubric, which subject goes first (proposal: Computing rename-vs-extend), and whether fixes go upstream as PRs to os-taxonomy or stay in our overlay.
→ Record in issue "Decision: taxonomy audit ownership & rubric".

## Explicitly NOT for this meeting

Mastery thresholds, tutor interaction modes, session guardrails, open-source strategy, counsel questions — all have issues with context and suggested defaults. Claim one, comment, decide async.

## After the meeting

Update the three issues with outcomes, flip ADR statuses, and unblocked workstreams start. Discussion on the research docs themselves happens in the [issues](https://github.com/WE3io/Tree-OK/issues) (#1–#16 map to the docs' "team decisions" sections); doc changes go through PRs against `main` from here on.
