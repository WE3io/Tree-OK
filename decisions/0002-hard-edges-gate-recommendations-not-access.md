# 0002 — Hard edges gate recommendations, never access

**Status:** accepted unless challenged by 2026-07-23 · **Date:** 2026-07-09

## Decision

In anything built on the prerequisite graph:

- **Hard edges** determine what we *recommend* (frontier membership, path ordering). They never *lock* a child out of attempting a topic — an attempt is itself assessment.
- **Soft edges** never gate anything; they rank and annotate ("also worth revisiting…").
- Demonstrated `evidence` criteria beat graph topology: a child who shows mastery has mastery, regardless of "missing" prerequisites. Contradictions are logged as edge-validation data.

## Why

The graph is one team's authored prior, not ground truth (the data shows authoring artifacts — age-band waves, a centrality outlier in History). The failure mode of treating it as truth is the "insulting lock": boring advanced learners and mislabeling capable kids. Soft-edge `reason` strings in the dataset are explicitly "supports/enriches" statements, not requirements. Motivation research (autonomy, ages 4–7 especially) points the same direction: the graph proposes, the child disposes.

## Consequences

The mastery model must handle "mastered without prerequisites" states (Bayesian update over the neighborhood rather than boolean gates). UI copy never says "locked".

## Context

`research/04-question-foundations/` docs 02 (Q2.1, Q2.3) and 06 (Q6.3).
