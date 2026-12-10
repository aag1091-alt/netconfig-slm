# Corpus v205 build log — DEPTH tranche 202 (RS, ipv6-under-Tunnel profiles)

Plan: `yang-learn/CORPUS_V205_PLAN.md` (commit 9f19062b4,
committed BEFORE any v205 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v204 completed IV/SR/TE over the 11
ipv6-under-Tunnel GO classes of the v196 probe and deferred RS
to this tranche (the v202→v203 pattern). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v205.py` (adapted from gen_corpus_v103.py;
disclosed adaptations in CORPUS_V205_PLAN.md pattern: scope
GigabitEthernet → Tunnel, version v103 → v205 throughout, probe
references v102 → v204, profile ids P327–P332/P333/P334 →
P735–P740 train / P741/P742 holdout, part name rs_gi →
rs_tunnelipv6, finalize base-file set extended through v204,
coverage dir v103cov → v205cov, tranche 100 → 202, RS precedent
lists extended through v203, and the finalize blocker text
updated for the 81 NO-GO Tunnel classes of the v196 probe (the
14 ipv6 ones via NO_GO in v204)). The adapted generator was
diffed against gen_corpus_v103.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above. The class
derivation was re-run pre-generation on 2026-12-10
(derive_v205.py + derive_out.txt in hidden_files/v205probe/):
exactly 11 classes (9 range / 2 enumeration), all 9 chosen
paths present in the v204 classes() table and in the v204
train/dev/holdout records, ranges identical to the v103 §1
values after list-type normalization, every class must/when-free
by the v204 class filter. All question values lie inside each
leaf's base schema range, so every verdict is decided by the
profile predicate alone. One generator bring-up fix, disclosed:
the first holdout invocation wrote split `held_out_v103` (a
missed token in the adaptation); the constant was corrected to
`held_out_v205`, the holdout file regenerated from scratch, and
verification then passed first-run clean — no labels changed.
All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 172,224 / dev 9,911 / holdouts 30,885; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v205 (`holdout`)

Generator: `gen_corpus_v205.py holdout`. Profiles P741/P742 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v205`
- independent verification `verify_v205_holdout.py`: **120 checked,
  0 errors** (first run clean after the disclosed split fix)

Note: `gen_corpus_v205.py`, `verify_v205_common.py`,
`verify_v205_holdout.py` and `verify_v205_rs.py` were written
after the plan commit 9f19062b4 and are committed with this batch
(same as v20–v204 practice); no v205 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tunnelipv6`)

Generator: `gen_corpus_v205.py rs_tunnelipv6`. Profiles P735–P740.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 227 /
  not_allowed 133
- independent verification `verify_v205_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v204; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v205 120
- corpus total after v205: **train 172,559** / dev 9,936 /
  holdouts 31,005
- coverage (strict, v3_coverage.py): before v205 75,175 raw /
  39,775 normalized → after v205 additions **75,175 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v204; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v205_addendum.json`
- git freeze check: no v1–v204 corpus file modified by this
  build (all v205 work in new files)
- MILESTONE: with v205 the ipv6-under-Tunnel subtree has full
  IV/SR/TE/RS depth over the v196 probe map (RS over all 9 range
  leaves), completing all four deferred Tunnel protocol
  subtrees (ospfv3 v198/v199, isis v200/v201, ip v202/v203,
  ipv6 v204/v205). Next frontier: the remaining non-reserved
  interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
