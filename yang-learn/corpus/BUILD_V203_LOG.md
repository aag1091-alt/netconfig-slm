# Corpus v203 build log — DEPTH tranche 200 (RS, ip-under-Tunnel profiles)

Plan: `yang-learn/CORPUS_V203_PLAN.md` (commit 368d9dd50,
committed BEFORE any v203 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v202 completed IV/SR/TE over the 35
ip-under-Tunnel GO classes of the v196 probe and deferred RS
to this tranche (the v198→v199 / v200→v201 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v203.py` (adapted from gen_corpus_v193.py;
disclosed adaptations in CORPUS_V203_PLAN.md §3 pattern: scope
Port-channel → Tunnel, version v193 → v203 throughout, probe
references v186 → v196, prior-tranche references v192 → v202,
profile ids P687–P692/P693/P694 → P727–P732 train / P733/P734
holdout, part name rs_portchannelip → rs_tunnelip, finalize
base-file set extended through v202, coverage dir v193cov →
v203cov, tranche 190 → 200, RS precedent lists extended through
v201, and the finalize blocker text updated for the 81 NO-GO
Tunnel classes of the v196 probe (the 10 ip ones via NO_GO in
v202)). The adapted generator was diffed against
gen_corpus_v193.py (normalizing the renamed tokens) before any
generation: the normalized diff was EMPTY — the only differences
are the intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v203.py + derive_out.txt in hidden_files/v203probe/):
exactly 35 classes (35 range / 0 enumeration), all 24 chosen
paths present in the v202 classes() table and in the v202
train/dev/holdout records, ranges identical to the v193 §1
values after list-type normalization, every class must/when-free
by the v202 class filter. All question values lie inside each
leaf's base schema range, so every verdict is decided by the
profile predicate alone. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 171,778 / dev 9,828 / holdouts 30,723; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v203 (`holdout`)

Generator: `gen_corpus_v203.py holdout`. Profiles P733/P734 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v203`
- independent verification `verify_v203_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v203.py`, `verify_v203_common.py`,
`verify_v203_holdout.py` and `verify_v203_rs.py` were written
after the plan commit 368d9dd50 and are committed with this batch
(same as v20–v202 practice); no v203 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tunnelip`)

Generator: `gen_corpus_v203.py rs_tunnelip`. Profiles P727–P732.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v203_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v202; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v203 120
- corpus total after v203: **train 172,113** / dev 9,853 /
  holdouts 30,843
- coverage (strict, v3_coverage.py): before v203 75,168 raw /
  39,775 normalized → after v203 additions **75,168 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v202; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v203_addendum.json`
- git freeze check: no v1–v202 corpus file modified by this
  build (all v203 work in new files)
- MILESTONE: with v203 the ip-under-Tunnel subtree has full
  IV/SR/TE/RS depth over the v196 probe map (RS over 24 of 35
  range classes). Next frontier: the remaining deferred Tunnel
  protocol subtree (ipv6 — 11 GO classes), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
