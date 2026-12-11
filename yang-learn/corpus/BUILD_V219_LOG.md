# Corpus v219 build log — DEPTH tranche 216 (RS, ospfv3-under-Vlan profiles)

Plan: `yang-learn/CORPUS_V219_PLAN.md` (commit 4ad3c4242,
committed BEFORE any v219 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v218 completed IV/SR/TE depth over the
ospfv3-under-Vlan classes and named the next frontier: RS
profiles over these classes (v219). This tranche supplies that
RS over 24 of the 99 v218 range leaves (the v209 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v219.py` (adapted from gen_corpus_v209.py;
disclosed adaptations in CORPUS_V219_PLAN.md §3: scope
Virtual-Template → Vlan, version v209 → v219, supply references
v208 → v218, profile ids P751–P756/P757/P758 → P791–P796 train /
P797/P798 holdout, part name rs_virtualtemplateospf →
rs_vlanospf, finalize base-file set extended through v218,
coverage dir v209cov → v219cov, tranche 206 → 216, finalize
blocker text updated for the v216 Vlan probe (56 NO-GO)). The
adapted generator was diffed against gen_corpus_v209.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v219.py + derive_out.txt in hidden_files/v219probe/):
exactly 103 classes (99 range / 4 enumeration), 0 PRE_EXCLUDED,
all 24 RS-targeted leaves present with the plan §1 ranges and
evidenced in the v218 records. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 179,708 / dev 10,456 / holdouts 33,079; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v219 (generated FIRST)

Generator: `gen_corpus_v219.py holdout`. Reservations:
profiles P797/P798 only.

- generated **120**: RS 120 (P797 60 / P798 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v219
- independent verification `verify_v219_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v219.py`, `verify_v219_common.py`,
`verify_v219_holdout.py` and `verify_v219_rs.py` were written
after the plan commit 4ad3c4242 and are committed with this
batch (same as v20–v218 practice); no v219 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vlanospf`)

Generator: `gen_corpus_v219.py rs_vlanospf`. Profiles P791–P796,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v219_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  were v218; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v219 120
- corpus total after v219: **train 180,043** / dev 10,481 /
  holdouts 33,199
- coverage (strict, v3_coverage.py): before v219 75,175 raw /
  39,775 normalized → after v219 additions **75,175 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v218; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v219_addendum.json`
- git freeze check: no v1–v218 corpus file modified by this
  build (all v219 work in new files)
- MILESTONE: with v219 the ospfv3-under-Vlan subtree has
  full IV/SR/TE/RS depth over the v216 probe map (103 GO classes,
  RS over 24 of the 99 range leaves; the remaining 75 range
  leaves and the 4 enumeration leaves keep their v218 IV/SR/TE
  depth only). Next frontier: the deferred Vlan protocol
  subtrees (isis 42, then ip/ipv6 — 88 GO classes), the remaining
  non-reserved interface list types, cross-family compositions,
  or the held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
