# Corpus v199 build log — DEPTH tranche 196 (RS, ospfv3-under-Tunnel profiles)

Plan: `yang-learn/CORPUS_V199_PLAN.md` (commit 3dd8e87f0,
committed BEFORE any v199 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v198 completed IV/SR/TE over the 103
ospfv3-under-Tunnel GO classes of the v196 probe and deferred RS
to this tranche (the v196→v197 pattern). This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v199.py` (adapted from gen_corpus_v189.py;
disclosed adaptations in CORPUS_V199_PLAN.md §3: scope
Port-channel → Tunnel, version v189 → v199 throughout, probe
references v186 → v196, prior-tranche references v188 → v198,
profile ids P671–P676/P677/P678 → P711–P716 train / P717/P718
holdout, part name rs_portchannelospf → rs_tunnelospf, finalize
base-file set extended through v198, coverage dir v189cov →
v199cov, tranche 186 → 196, RS precedent lists extended through
v197, and the finalize blocker text updated for the 81 NO-GO
Tunnel classes of the v196 probe with v198 added to the
multi-area-id-cost precedent list). The adapted generator was
diffed against gen_corpus_v189.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v199.py + derive_out.txt in hidden_files/v199probe/):
exactly 103 classes (99 range / 4 enumeration), all 24 chosen
paths present in the v198 classes() table and in the v198
records, ranges identical to the v189 §1 values after list-type
normalization, every class must/when-free by the v198 class
filter. All question values lie inside each leaf's base schema
range, so every verdict is decided by the profile predicate
alone. No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 170,198 / dev 9,672 / holdouts 30,225; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v199 (`holdout`)

Generator: `gen_corpus_v199.py holdout`. Profiles P717/P718 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v199`
- independent verification `verify_v199_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v199.py`, `verify_v199_common.py`,
`verify_v199_holdout.py` and `verify_v199_rs.py` were written
after the plan commit 3dd8e87f0 and are committed with this batch
(same as v20–v198 practice); no v199 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tunnelospf`)

Generator: `gen_corpus_v199.py rs_tunnelospf`. Profiles P711–P716.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v199_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v198; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v199 120
- corpus total after v199: **train 170,533** / dev 9,697 /
  holdouts 30,345
- coverage (strict, v3_coverage.py): before v199 75,168 raw /
  39,775 normalized → after v199 additions **75,168 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v198; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v199_addendum.json`
- git freeze check: no v1–v198 corpus file modified by this
  build (all v199 work in new files)
- MILESTONE: with v199 the ospfv3-under-Tunnel subtree has full
  IV/SR/TE/RS depth over the v196 probe map (RS over 24 of the
  99 range classes). Next frontier: the remaining deferred
  Tunnel protocol subtrees (isis, then ip, then ipv6 — 87 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
