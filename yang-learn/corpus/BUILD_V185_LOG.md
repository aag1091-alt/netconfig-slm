# Corpus v185 build log — DEPTH tranche 182 (RS, ipv6-under-Dialer profiles)

Plan: `yang-learn/CORPUS_V185_PLAN.md` (commit f4385308a, committed
BEFORE any v185 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 162,426 / dev 9,103 /
holdouts 27,967; coverage strict 75,161 raw / 39,775 normalized
(97.6% of the 77,026 goal).

Generator `gen_corpus_v185.py` and verifiers `verify_v185_common.py`,
`verify_v185_holdout.py`, `verify_v185_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v184
practice); no v185 generation preceded the plan commit. The generator
is adapted from gen_corpus_v183.py (the ip-under-Dialer RS
tranche): paths/nouns replaced with the 9 ipv6-under-Dialer range
leaves, profile ids P655–P660 train / P661/P662 holdout, part
rs_dialerip → rs_dialeripv6, finalize base-file set extended through
v184, validation-method list extended with v183, blocker text updated
with the v184 outcome; the adapted generator was diffed against
gen_corpus_v183.py (normalizing the renamed tokens) before any
generation — only the intended token, tranche, precedent-list,
profile/path and finalize base-set changes differ. The 9 rule
leaves were re-verified before generation against the v184
classes() derivation (11 classes, 9 range / 2 enumeration; all 9
range paths present in the v184 train/dev/holdout records,
ranges identical to the plan §1 values; derive_v185.py +
derive_out.txt in hidden_files/v185probe/). With only 9 range
leaves in scope, train rules touch 25 leaf-slots over the 9 leaves
with cross-profile reuse under different predicates (the v179
precedent, disclosed in the plan §1 supply note).

## Batch 1 — holdout-v185 (`holdout`)

Generator: `gen_corpus_v185.py holdout`. Profiles P661/P662 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v185`
- independent verification `verify_v185_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_dialeripv6`)

Generator: `gen_corpus_v185.py rs_dialeripv6`. Profiles P655–P660.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v185_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v184; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v185 120
- corpus total after v185: **train 162,761** / dev 9,128 /
  holdouts 28,087
- coverage (strict, v3_coverage.py): before v185 75,161 raw /
  39,775 normalized → after v185 additions **75,161 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v184; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v185_addendum.json`
- git freeze check: no v1–v184 corpus file modified by this
  build (all v185 work in new files)
- MILESTONE: with v185 the ipv6-under-Dialer subtree has full
  IV/SR/TE/RS depth over the v178 probe map (RS over all 9
  range classes), and with it every Dialer protocol subtree
  (ospfv3 v180/v181, ip v182/v183, ipv6 v184/v185) has full
  depth. Next frontier: the remaining non-reserved interface
  list types. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
