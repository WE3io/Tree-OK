# 5 · Media, Marketing & Communication — foundations

## Q5.1 — What visual artifact of ours is the honest version of the viral graph format?

**Working answer: the learner's own map, before/after. The format's proven ingredients are all available to us without fabricating anything.**

What the two posts prove works: a knowledge-graph visual (motion helps), a bold concrete claim with numbers, and a "you can have this" hook. Marble's honest version did 797K views / 6.8K likes; the fabricated Obsidian one earned 144 saves from a much smaller base (saves = "useful reference" coding).

Our candidates, ranked:

1. **The mastery constellation, animated over time** — a real (anonymized/consented, or founder's-own-kid demo) learner map filling in over weeks: gray graph → colored mastery spreading along edges → frontier lighting up. Claim: *"This is 6 weeks of one 6-year-old learning to read, as a map."* No one else can post this honestly without our data layer.
2. **The remediation dive** — animate "child struggling with X" → camera walks the reverse-topological path to the actual gap. ("She wasn't bad at fractions. She was missing *one* thing from age 6.") This is the emotionally resonant one for parents.
3. **The 1,590-topic flyover with real numbers** — our version of Marble's own launch visual, riding the same open dataset with our overlay (audit findings, difficulty heat) as the differentiator.

Note the mechanism from both posts: **the artifact is the ad.** Nothing here is a feature we build *for* marketing — it's the product's own screens, screen-recorded.

**Team decisions:** consent/anonymization standard for any real-learner footage (tie to doc 04, Q4.3 — likely founders'-kids demo data at first); which candidate leads the first launch moment.

## Q5.2 — What do we open-source to recruit a community, without giving away the moat?

**Working answer: open what makes the ecosystem trust us and improves our input quality; keep everything derived from learner behavior.**

Marble's move bought credibility, contributors, and press in one release — and they showed exactly how to do it (schemas, validator, provenance discipline, "excluded" list stating the moat out loud).

| Open (candidates) | Why it recruits | Moat cost |
|---|---|---|
| Our taxonomy audit + corrections (edge fixes, Computing findings, missing clusters) as PRs to os-taxonomy | Instant visibility with the exact community that rallied to the launch; positions us as the serious builders on this dataset | ~zero — improving the shared base helps us too |
| An open assessment-item starter bank for the highest-centrality topics (seeded from `evidence` criteria) | Teachers/parents are the contributors we need; items are useless without a delivery + calibration engine | Low if we keep *calibration parameters* (difficulty, discrimination) private |
| A path-computation library (frontier/remediation over any taxonomy in Marble's schema) | Developer goodwill; makes our schema conventions the default | Low — the algorithms are textbook; the data layers are the moat |
| **Never:** learner-derived data — difficulty calibrations, pacing, contradiction logs, mastery models | — | This *is* the moat (doc 01, Q1.2) |

**Recommendation:** start with the audit-PRs — cheapest, fastest, and it compounds: our name in the contributor graph of the dataset everyone just starred.

**Team decisions:** appetite for maintaining open repos (community work is real ongoing cost); whether the item bank is genuinely wanted by our GTM segment before we build it.

## Q5.3 — Where's our editorial red line, and how do we make claims verifiable by default?

**Working answer: adopt the inverse of the GlobalAI playbook as policy — five rules.**

The Instagram post's mechanics: unverifiable premise ("leaked"), authority borrowing ("Anthropic lead engineer"), responsibility disclaimer ("whether verified or not"), spectacle over substance. In education, trust is the entire purchase decision — parents and schools are actively primed to distrust AI products. So:

1. **No claim we can't demonstrate on request.** Every public number traces to something reproducible (the way our repo's `verify-taxonomy.py` backs the DAG claims).
2. **No "whether verified or not."** If we can't verify it, we don't post it. Hedged virality is borrowed trust at interest.
3. **Learning-outcome claims are held to research standard** — effect sizes with n's, or framed explicitly as anecdote ("one learner, six weeks"), never dressed as data. (This is also FTC territory: unsubstantiated ed-outcome claims draw regulatory attention.)
4. **Real renders only.** Any visual presented as product output is product output (the doc 03 screenshot test). Mockups get labeled.
5. **Show the graph honestly lumpy** — our credibility artifact is that our maps look real because they are.

Positioning note: rule-following is itself differentiating content. "Here's our data, here's the script that checks it" is a launch post the education community will amplify precisely because the GlobalAI style is the ambient norm.

**Team decisions:** adopt/amend the five rules; who signs off on outcome claims (suggest: whoever owns research, not whoever owns growth).
