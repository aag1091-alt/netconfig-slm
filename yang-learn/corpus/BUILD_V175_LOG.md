# Corpus v175 build log — DEPTH tranche 172 (RS, Cellular profiles)

Plan: `yang-learn/CORPUS_V175_PLAN.md` (commit c51185aeb, committed
BEFORE any v175 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v174 completed IV/SR/TE depth over the whole
Cellular tree (29 GO classes of the v174 fresh probe) and
deferred RS to this tranche; this tranche supplies that RS over
23 of the 27 range leaves (plan §1 supply note). This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v175.py` (adapted from gen_corpus_v173.py;
disclosed adaptations in CORPUS_V175_PLAN.md §1–§3: scope
ipv6-under-AppGigabitEthernet → Cellular, source-path table
replaced with the 23 v174-table RS-targeted range leaves,
profiles P607–P612/P613/P614 → P615–P620/P621/P622 with new
authored predicates, part name rs_ageipv6 → rs_cell, finalize
base-file set extended with the v174 additions, probe references
v172 → v174, tranche 170 → 172). The adapted generator was
diffed against gen_corpus_v173.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above. The class
derivation was run pre-generation as a confirmation count on
2026-12-09: exactly 29 classes (27 range / 2 enumeration) —
identical to the v174 probe GO list; all 23 RS-targeted paths
present, ranges identical, must/when-free. One generator fix
during bring-up, disclosed here: the first holdout invocation's
P622 pair-rule (and P616 rule (3)) questions embedded the
profile-list object instead of the query-max-response-time noun
— the profile-builder's local list variable `P` shadowed the
noun constant `P` (a collision the v173 template could not hit:
its nouns ran A–I only). The local was renamed `PROFS` in both
profile builders, the holdout was regenerated with --force
(identical prompts otherwise), and verification then passed
first-run clean; no labels changed and no other batch was
affected (the bug was caught by the independent holdout
verifier before any commit).

Baseline (counted on disk 2026-12-09, manifest accounting):
train 158,697 / dev 8,734 / holdouts 26,821; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v175 (generated FIRST)

Generator: `gen_corpus_v175.py holdout`. Reservations: RS
profiles P621/P622 only — never in any train record (asserted
in-generator).

- generated **120 final**: RS 120 (split held_out_v175)
- prompt-overlap drops **0**
- independent verification `verify_v175_holdout.py`: **120
  checked, 0 errors** (after the disclosed generator fix above;
  the pre-fix run caught exactly the 15 P622 rule-(1) records)

Note: `gen_corpus_v175.py`, `verify_v175_holdout.py`,
`verify_v175_rs.py` and `verify_v175_common.py` were written
after the plan commit c51185aeb and are committed with this
batch (same as v20–v174 practice); no v175 generation preceded
the plan commit.

## Batch 2 — RS (`rs_cell`)

Generator: `gen_corpus_v175.py rs_cell`. Profiles P615–P620.

- generated **360**; prompt dedupes **0** → **360 final**:
  splits train 335 / dev 25; verdicts allowed 228 / not_allowed
  132
- independent verification `verify_v175_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS batch landed: **120 checked, 0 errors**

## Finalize

- additions: train +335 / dev +25; holdout-v175 120
- corpus total after v175: **train 159,032** / dev 8,759 /
  holdouts 26,941
- coverage (strict, v3_coverage.py): before v175 75,154 raw /
  39,775 normalized → after v175 additions **75,154 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v174; 97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v175_addendum.json`
- git freeze check: no v1–v174 corpus file modified by this
  build (all v175 work in new files)
- MILESTONE: with v175 the Cellular tree has full IV/SR/TE/RS
  depth over the v174 probe map (RS over 23 of 27 range
  leaves; the 2 enumeration classes and the 4 non-targeted
  range leaves keep their v174 IV/SR/TE depth only). Next
  frontier: the remaining non-reserved interface list types,
  then cross-family compositions. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
