# Corpus v191 build log — DEPTH tranche 188 (RS, isis-under-Port-channel profiles)

Plan: `yang-learn/CORPUS_V191_PLAN.md` (commit 9ec8cba1a, committed
BEFORE any v191 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 166,534 / dev 9,341 /
holdouts 29,139; coverage strict 75,161 raw / 39,775 normalized
(97.6% of the 77,026 goal).

Generator `gen_corpus_v191.py` and verifiers `verify_v191_common.py`,
`verify_v191_holdout.py`, `verify_v191_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v190
practice); no v191 generation preceded the plan commit. The generator
is adapted from gen_corpus_v169.py (the isis-under-AppGigabitEthernet
RS tranche): AppGigabitEthernet → Port-channel in all paths, profile
ids P679–P684 train / P685/P686 holdout, part rs_ageisis →
rs_portchannelisis, finalize base-file set extended through v190,
validation-method list extended with v169–v189, blocker text updated
with the v186 probe outcome; the adapted generator was diffed
against gen_corpus_v169.py (normalizing the renamed tokens) before
any generation — only the intended token, tranche, precedent-list,
profile/path, blocker and finalize base-set changes differ, and the
profile question-value arrays are byte-identical to v169's. The 24
rule leaves were re-verified before generation against the v190
classes() derivation (42 classes, 24 range / 18 enumeration; all 24
paths present in the derivation, ranges identical to the plan §1
values; derive_v191.py + derive_out.txt in hidden_files/v191probe/).

## Batch 1 — holdout-v191 (`holdout`)

Generator: `gen_corpus_v191.py holdout`. Profiles P685/P686 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v191`
- independent verification `verify_v191_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_portchannelisis`)

Generator: `gen_corpus_v191.py rs_portchannelisis`. Profiles
P679–P684.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231 /
  not_allowed 129 (identical counts to v169's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v191_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v190; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v191 120
- corpus total after v191: **train 166,869** / dev 9,366 /
  holdouts 29,259
- coverage (strict, v3_coverage.py): before v191 75,161 raw /
  39,775 normalized → after v191 additions **75,161 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v190; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v191_addendum.json`
- git freeze check: no v1–v190 corpus file modified by this
  build (all v191 work in new files)
- MILESTONE: with v191 the isis-under-Port-channel subtree has
  full IV/SR/TE/RS depth over the v186 probe map (RS over all
  24 range classes, mirroring v159/v169's isis RS tranches).
  Next frontier: the remaining deferred Port-channel protocol
  subtrees (ip, then ipv6 — 46 GO classes), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
