# Corpus v211 build log — DEPTH tranche 208 (RS, isis-under-Virtual-Template profiles)

Plan: `yang-learn/CORPUS_V211_PLAN.md` (commit 92ae2e433,
committed BEFORE any v211 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v210 completed IV/SR/TE over the 42
isis-under-Virtual-Template GO classes of the v206 probe and
deferred RS to this tranche (the v208→v209 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v211.py` (adapted from gen_corpus_v201.py;
disclosed adaptations in CORPUS_V211_PLAN.md §3: scope
Tunnel → Virtual-Template, version v201 → v211 throughout, probe
references v196 → v206, prior-tranche references v200 → v210,
profile ids P719–P724/P725/P726 → P759–P764 train / P765/P766
holdout, part name rs_tunnelisis → rs_virtualtemplateisis, the
hello-multiplier source path isis-serial/hello-multiplier-serial/
hello-multiplier → hello-multiplier-lan/hello-multiplier/value,
finalize base-file set extended through v210, coverage dir
v201cov → v211cov, tranche 198 → 208, RS precedent lists extended
through v209, and the finalize blocker text updated for the 101
NO-GO Virtual-Template classes of the v206 probe; three residual
v201 strings the token transform missed — duplicate-id message,
manifest corpus line, holdout-overlap line — were corrected
in-place before any generation, no labels changed). The adapted
generator was diffed against gen_corpus_v201.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v211.py + derive_out.txt in hidden_files/v211probe/):
exactly 42 classes (24 range / 18 enumeration), all 24 chosen
paths present in the v210 classes() table and in the v210
records, ranges identical to the v201 §1 values after list-type
normalization, every class must/when-free by the v210 class
filter. All question values lie inside each leaf's base schema
range, so every verdict is decided by the profile predicate
alone. No generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 175,662 / dev 10,147 / holdouts 31,893; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v211 (`holdout`)

Generator: `gen_corpus_v211.py holdout`. Profiles P765/P766 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v211`
- independent verification `verify_v211_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v211.py`, `verify_v211_common.py`,
`verify_v211_holdout.py` and `verify_v211_rs.py` were written
after the plan commit 92ae2e433 and are committed with this batch
(same as v20–v210 practice); no v211 generation preceded the plan
commit.

## Batch 2 — RS (`rs_virtualtemplateisis`)

Generator: `gen_corpus_v211.py rs_virtualtemplateisis`. Profiles P759–P764.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v211_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v210; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v211 120
- corpus total after v211: **train 175,997** / dev 10,172 /
  holdouts 32,013
- coverage (strict, v3_coverage.py): before v211 75,175 raw /
  39,775 normalized → after v211 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v210; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v211_addendum.json`
- git freeze check: no v1–v210 corpus file modified by this
  build (all v211 work in new files)
- MILESTONE: with v211 the isis-under-Virtual-Template subtree
  has full IV/SR/TE/RS depth over the v206 probe map (RS over
  all 24 range classes). Next frontier: the remaining deferred
  Virtual-Template protocol subtrees (ip 18, ipv6 3 GO classes),
  the remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
