# Corpus v229 build log — DEPTH tranche 226 (RS, ospfv3-under-Loopback profiles)

Plan: `yang-learn/CORPUS_V229_PLAN.md` (commit 4364112fe,
committed BEFORE any v229 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v228 completed IV/SR/TE depth over the
ospfv3-under-Loopback classes and named the next frontier: RS
profiles over these classes (v229). This tranche supplies that
RS over 24 of the 99 v228 range leaves (the v209/v219 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v229.py` (adapted from gen_corpus_v219.py;
disclosed adaptations in CORPUS_V229_PLAN.md §3: scope
Vlan → Loopback, version v219 → v229, supply references
v218 → v228, probe references v216 → v226, profile ids P791–P796/P797/P798 →
P831–P836 train / P837/P838 holdout, part name rs_vlanospf →
rs_loopbackospf, finalize base-file set extended through v228,
coverage dir v219cov → v229cov, tranche 216 → 226, finalize
blocker text updated for the v226 Loopback probe (33 NO-GO)).
The adapted generator was diffed against gen_corpus_v219.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean,
modulo the disclosed v199→v229 docstring provenance fix).
The class derivation was re-run pre-generation on 2026-12-11
(derive_v229.py + derive_out.txt in hidden_files/v229probe/):
exactly 103 classes (99 range / 4 enumeration), 0 PRE_EXCLUDED,
all 24 RS-targeted leaves present with the plan §1 ranges and
evidenced in the v228 records. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 183,845 / dev 10,864 / holdouts 34,349; coverage 75,182 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v229 (generated FIRST)

Generator: `gen_corpus_v229.py holdout`. Reservations:
profiles P837/P838 only.

- generated **120**: RS 120 (P837 60 / P838 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v229
- independent verification `verify_v229_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v229.py`, `verify_v229_common.py`,
`verify_v229_holdout.py` and `verify_v229_rs.py` were written
after the plan commit 4364112fe and are committed with this batch
(same as v20–v228 practice); no v229 generation preceded the plan
commit.

## Batch 2 — RS (`rs_loopbackospf`)

Generator: `gen_corpus_v229.py rs_loopbackospf`. Profiles P831–P836,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 233 / not_allowed 127
- independent verification `verify_v229_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** — RS records carry no yangson arbitration
  (profile rules, `validation: {tool: none}`)
- prompt-collision dedupes: 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  were v228; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v229 120
- corpus total after v229: **train 184,180** / dev 10,889 /
  holdouts 34,469
- coverage (strict, v3_coverage.py): before v229 75,182 raw /
  39,775 normalized → after v229 additions **75,182 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v228; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v229_addendum.json`
- git freeze check: no v1–v228 corpus file modified by this
  build (all v229 work in new files)
- MILESTONE: with v229 the ospfv3-under-Loopback subtree has
  full IV/SR/TE/RS depth over the v226 probe map (103 GO classes,
  RS over 24 of the 99 range leaves; the remaining 75 range
  leaves and the 4 enumeration leaves keep their v228 IV/SR/TE
  depth only). Next frontier: the deferred Loopback protocol
  subtrees (isis 4, then ip/ipv6 — 50 GO classes), the remaining
  non-reserved interface list types, cross-family compositions,
  or the held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
