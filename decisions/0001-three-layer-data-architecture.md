# 0001 — Three-layer data architecture

**Status:** accepted unless challenged by 2026-07-23 · **Date:** 2026-07-09

## Decision

All data lives in exactly one of three layers, split by *who may see it*:

1. **Canonical** — the vendored Marble dataset (`vendor/os-taxonomy/`), pinned by checksum, never edited in place. ODbL/CC-BY-SA.
2. **Overlay** — our corrections, additions, difficulty/pacing calibrations, authored clusters — keyed to our own stable ids (`we3_…`) with a mapping table to Marble's `mt_…` ids. Partially publishable, by choice or share-alike obligation.
3. **Private** — all learner mastery state, telemetry, user annotations, PII. Never publishable, never commingled with layers 1–2.

Enforcement rule (CI-checkable): **no `mt_` id may appear as a foreign key in learner-data tables.**

## Why

One structure simultaneously solves: upstream churn isolation (a Marble v2 changes only the mapping table, never learner records), the ODbL/CC-BY-SA share-alike boundary (our moat data is structurally separate from derivative data), and the child-privacy line (the private layer is the COPPA/GDPR-K perimeter, and per-child deletion falls out of the design).

## Consequences

Slight indirection cost on every read (id mapping); a review gate is needed for anything moving from private → overlay (e.g. aggregated contradiction data). Retrofitting this after launch would mean a learner-data migration with legal review — hence deciding it now.

## Context

`research/04-question-foundations/` docs 02 (Q2.2), 03 (Q3.2), 04 (Q4.1, Q4.3).
