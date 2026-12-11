# Corpus v209 build log — DEPTH tranche 206 (RS, ospfv3-under-Virtual-Template profiles)

Plan: `yang-learn/CORPUS_V209_PLAN.md` (commit 7d16ba11d,
committed BEFORE any v209 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v208 completed IV/SR/TE over the 103
ospfv3-under-Virtual-Template GO classes of the v206 probe and
deferred RS to this tranche (the v196→v197 / v198→v199 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v209.py` (adapted from gen_corpus_v199.py;
disclosed adaptations in CORPUS_V209_PLAN.md §3: scope Tunnel →
Virtual-Template, version v199 → v209 throughout, supply
references v198 → v208, profile ids P711–P716/P717/P718 →
P751–P756 train / P757/P758 holdout, part name rs_tunnelospf →
rs_virtualtemplateospf, group prefixes rs199/hrs199 →
rs209/hrs209, finalize base-file set extended through v208,
coverage dir v199cov → v209cov, tranche 196 → 206, RS precedent
lists extended through v207, and the finalize blocker text
updated for the 101 NO-GO Virtual-Template classes of the v206
probe with v208 added to the multi-area-id-cost precedent list).
The adapted generator was diffed against gen_corpus_v199.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/profile changes above
plus the extended precedent lists and blocker text. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v209.py + derive_out.txt in hidden_files/v209probe/):
exactly 103 classes (99 range / 4 enumeration), all 24 chosen
paths present in the v208 classes() table and in the v208
train/dev/holdout records, ranges identical to the v199 §1 values
after list-type normalization, every class must/when-free by the
v208 class filter. All question values lie inside each leaf's
base schema range, so every verdict is decided by the profile
predicate alone. No generator bring-up fixes were needed. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 174,900 / dev 10,070 / holdouts 31,641; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v209 (`holdout`)

Generator: `gen_corpus_v209.py holdout`. Profiles P757/P758 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v209`
- independent verification `verify_v209_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v209.py`, `verify_v209_common.py`,
`verify_v209_holdout.py` and `verify_v209_rs.py` were written
after the plan commit 7d16ba11d and are committed with this batch
(same as v20–v208 practice); no v209 generation preceded the plan
commit.

## Batch 2 — RS (`rs_virtualtemplateospf`)

Generator: `gen_corpus_v209.py rs_virtualtemplateospf`. Profiles P751–P756.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v209_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
- One cosmetic verifier fix, disclosed: the adapted
  `verify_v209_rs.py` initially carried the v199 check label
  ("rs_v199") in its summary line; corrected to "rs_v209" and
  re-verified clean — no data changed.

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v208; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v209 120
- corpus total after v209: **train 175,235** / dev 10,095 /
  holdouts 31,761
- coverage (strict, v3_coverage.py): before v209 75,175 raw /
  39,775 normalized → after v209 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v208; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v209_addendum.json`
- git freeze check: no v1–v208 corpus file modified by this
  build (all v209 work in new files)
- MILESTONE: with v209 the ospfv3-under-Virtual-Template subtree
  has full IV/SR/TE/RS depth over the v206 probe map (RS over 24
  of the 99 range classes). Next frontier: the remaining
  deferred Virtual-Template protocol subtrees (isis 42, ip 18,
  ipv6 3 GO classes), the remaining non-reserved interface list
  types, cross-family compositions, or the held B1 library
  extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
