# Corpus v189 build log — DEPTH tranche 186 (RS, ospfv3-under-Port-channel profiles)

Plan: `yang-learn/CORPUS_V189_PLAN.md` (commit 1ae735b32, committed
BEFORE any v189 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 165,783 / dev 9,259 /
holdouts 28,889; coverage strict 75,161 raw / 39,775 normalized
(97.6% of the 77,026 goal).

Generator `gen_corpus_v189.py` and verifiers `verify_v189_common.py`,
`verify_v189_holdout.py`, `verify_v189_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v188
practice); no v189 generation preceded the plan commit. The generator
is adapted from gen_corpus_v181.py (the ospfv3-under-Dialer RS
tranche): Dialer → Port-channel in all paths, profile ids
P671–P676 train / P677/P678 holdout, part rs_dialerospf →
rs_portchannelospf, finalize base-file set extended through v188,
validation-method list extended with v181–v187, blocker text updated
with the v186 probe outcome; the adapted generator was diffed
against gen_corpus_v181.py (normalizing the renamed tokens) before
any generation — only the intended token, tranche, precedent-list,
profile/path, blocker and finalize base-set changes differ, and the
profile question-value arrays are byte-identical to v181's. The 24
rule leaves were re-verified before generation against the v188
classes() derivation (103 classes, 99 range / 4 enumeration; all 24
paths present in the derivation, ranges identical to the plan §1
values; derive_v189.py + derive_out.txt in hidden_files/v189probe/).

## Batch 1 — holdout-v189 (`holdout`)

Generator: `gen_corpus_v189.py holdout`. Profiles P677/P678 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v189`
- independent verification `verify_v189_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_portchannelospf`)

Generator: `gen_corpus_v189.py rs_portchannelospf`. Profiles
P671–P676.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127 (identical counts to v181's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v189_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v188; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v189 120
- corpus total after v189: **train 166,118** / dev 9,284 /
  holdouts 29,009
- coverage (strict, v3_coverage.py): before v189 75,161 raw /
  39,775 normalized → after v189 additions **75,161 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v188; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v189_addendum.json`
- git freeze check: no v1–v188 corpus file modified by this
  build (all v189 work in new files)
- MILESTONE: with v189 the ospfv3-under-Port-channel subtree has
  full IV/SR/TE/RS depth over the v186 probe map (RS over 24 of
  the 99 range classes, mirroring v157/v167/v181's ospfv3 RS
  tranches). Next frontier: the remaining deferred Port-channel
  protocol subtrees (isis, then ip, then ipv6 — 88 GO classes),
  then the remaining non-reserved interface list types.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
