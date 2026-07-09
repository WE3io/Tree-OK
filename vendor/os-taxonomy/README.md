# Vendored snapshot: Marble Skill Taxonomy

Pinned copy of the data files from [withmarbleapp/os-taxonomy](https://github.com/withmarbleapp/os-taxonomy), vendored so this repo is self-contained and our analysis stays reproducible even if upstream changes.

- **Upstream commit:** `96a7933754af672e1bfdbf7ecb05c325860c6e0d`
- **Dataset version:** 1.0.0 (taxonomy `v1`, `generatedAt: 2026-07-08T09:15:41.140Z`)
- **Retrieved:** 2026-07-09
- **Integrity:** per-file SHA-256 checksums are in [`data/manifest.json`](data/manifest.json); verify with `python3 ../../prototypes/frontier_demo.py --verify` or upstream's `scripts/validate.mjs`.

## Rules for this directory

1. **Do not edit anything here.** This is the canonical layer — corrections and additions belong in our overlay (see `research/04-question-foundations/02-computer-science-data.md`, Q2.2, and `decisions/0001`).
2. **Do not reference `mt_` ids from learner-data tables.** Our own stable ids map to these (anti-corruption layer).
3. To update the snapshot: re-clone upstream, replace `data/` wholesale, update the commit hash and dates above, and note the change in the PR description.

## Licensing

This data is **not ours** and is **not** under this repository's default terms:

- Database: [ODbL 1.0](LICENSE) · Content: [CC BY-SA 4.0](LICENSE-CONTENT) — both share-alike; see `research/04-question-foundations/04-law-ip.md` before building on it.
- `data/curriculum-standards.json` contains third-party standards under their own terms (some codes-only) — see [PROVENANCE.md](PROVENANCE.md).
- Attribution: *Contains information from the Marble Skill Taxonomy by [Marble](https://withmarble.com), made available under the Open Database License (ODbL 1.0).*
