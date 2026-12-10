# Corpus v201 build log — DEPTH tranche 198 (RS, isis-under-Tunnel profiles)

Plan: `yang-learn/CORPUS_V201_PLAN.md` (commit d25bd4f5e,
committed BEFORE any v201 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v200 completed IV/SR/TE over the 41
isis-under-Tunnel GO classes of the v196 probe and deferred RS
to this tranche (the v198→v199 pattern). This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v201.py` (adapted from gen_corpus_v191.py;
disclosed adaptations in CORPUS_V201_PLAN.md §3: scope
Port-channel → Tunnel, version v191 → v201 throughout, probe
references v186 → v196, prior-tranche references v190 → v200,
profile ids P679–P684/P685/P686 → P719–P724 train / P725/P726
holdout, part name rs_portchannelisis → rs_tunnelisis, the
hello-multiplier source path isis-lan/hello-multiplier-lan/
hello-multiplier/value → isis-serial/hello-multiplier-serial/
hello-multiplier, finalize base-file set extended through v200,
coverage dir v191cov → v201cov, tranche 188 → 198, RS precedent
lists extended through v199, and the finalize blocker text
updated for the 81 NO-GO Tunnel classes of the v196 probe). The
adapted generator was diffed against gen_corpus_v191.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above. The class derivation was re-run pre-generation on
2026-12-10 (derive_v201.py + derive_out.txt in
hidden_files/v201probe/): exactly 41 classes (24 range /
17 enumeration), all 24 chosen paths present in the v200
classes() table and in the v200 records, ranges identical to
the v191 §1 values after list-type normalization, every class
must/when-free by the v200 class filter. All question values
lie inside each leaf's base schema range, so every verdict is
decided by the profile predicate alone. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 170,967 / dev 9,750 / holdouts 30,479; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v201 (`holdout`)

Generator: `gen_corpus_v201.py holdout`. Profiles P725/P726 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v201`
- independent verification `verify_v201_holdout.py`: **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v201.py`, `verify_v201_common.py`,
`verify_v201_holdout.py` and `verify_v201_rs.py` were written
after the plan commit d25bd4f5e and are committed with this batch
(same as v20–v200 practice); no v201 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tunnelisis`)

Generator: `gen_corpus_v201.py rs_tunnelisis`. Profiles P719–P724.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v201_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v200; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v201 120
- corpus total after v201: **train 171,302** / dev 9,775 /
  holdouts 30,599
- coverage (strict, v3_coverage.py): before v201 75,168 raw /
  39,775 normalized → after v201 additions **75,168 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v200; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v201_addendum.json`
- git freeze check: no v1–v200 corpus file modified by this
  build (all v201 work in new files)
- MILESTONE: with v201 the isis-under-Tunnel subtree has full
  IV/SR/TE/RS depth over the v196 probe map (RS over all 24
  range classes). Next frontier: the remaining deferred Tunnel
  protocol subtrees (ip, then ipv6 — 46 GO classes), the
  remaining non-reserved interface list types, cross-family
  compositions, or the held B1 library extension. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
