# Corpus v221 build log — DEPTH tranche 218 (RS, isis-under-Vlan profiles)

Plan: `yang-learn/CORPUS_V221_PLAN.md` (commit ea76eeae4,
committed BEFORE any v221 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v220 completed IV/SR/TE depth over the
isis-under-Vlan classes and named the next frontier: RS
profiles over these classes (v221). This tranche supplies that
RS over all 24 v220 range leaves (the v211 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v221.py` (adapted from gen_corpus_v211.py;
disclosed adaptations in CORPUS_V221_PLAN.md §3: scope
Virtual-Template → Vlan, version v211 → v221, supply references
v210 → v220, probe references v206 → v216, profile ids
P759–P764/P765/P766 → P799–P804 train / P805/P806 holdout, part
name rs_virtualtemplateisis → rs_vlanisis, the
hello-multiplier source path is the isis-lan form
(…/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value),
finalize base-file set extended through v220, coverage dir
v211cov → v221cov, tranche 208 → 218, finalize blocker text
updated for the v216 Vlan probe (56 NO-GO classes, 21 isis) with
v218 added to the multi-area-id-cost precedent list). The
adapted generator was diffed against gen_corpus_v211.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v221.py + derive_out.txt in hidden_files/v221probe/):
exactly 42 classes (24 range / 18 enumeration), 0 PRE_EXCLUDED,
all 24 RS-targeted leaves present with the plan §1 ranges and
evidenced in the v220 records. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 180,456 / dev 10,541 / holdouts 33,329; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v221 (generated FIRST)

Generator: `gen_corpus_v221.py holdout`. Reservations:
profiles P805/P806 only.

- generated **120**: RS 120 (P805 60 / P806 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v221
- independent verification `verify_v221_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v221.py`, `verify_v221_common.py`,
`verify_v221_holdout.py` and `verify_v221_rs.py` were written
after the plan commit ea76eeae4 and are committed with this
batch (same as v20–v220 practice); no v221 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vlanisis`)

Generator: `gen_corpus_v221.py rs_vlanisis`. Profiles P799–P804,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v221_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  were v220; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v221 120
- corpus total after v221: **train 180,791** / dev 10,566 /
  holdouts 33,449
- coverage (strict, v3_coverage.py): before v221 75,175 raw /
  39,775 normalized → after v221 additions **75,175 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v220; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v221_addendum.json`
- git freeze check: no v1–v220 corpus file modified by this
  build (all v221 work in new files)
- MILESTONE: with v221 the isis-under-Vlan subtree has
  full IV/SR/TE/RS depth over the v216 probe map (42 GO classes,
  RS over all 24 range leaves; the remaining 18 enumeration
  leaves keep their v220 IV/SR/TE depth only). Next frontier: the
  deferred Vlan protocol subtrees (ip, then ipv6 — 46 GO
  classes), the remaining non-reserved interface list types,
  cross-family compositions, or the held B1 library extension.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
