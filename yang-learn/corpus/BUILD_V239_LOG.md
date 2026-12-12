# Corpus v239 build log — DEPTH tranche 236 (RS, VirtualPortGroup/ip profiles)

Plan: `yang-learn/CORPUS_V239_PLAN.md` (commit 7b94a250f,
committed BEFORE any v239 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v238 supplied IV/SR/TE depth over the 18
ip-under-VirtualPortGroup GO classes; this tranche supplies
their RS profiles (deferred from v238, the v231→v232 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v239.py` (adapted from gen_corpus_v237.py;
disclosed adaptations in CORPUS_V239_PLAN.md §3: scope
VirtualPortGroup interface-native → VirtualPortGroup/ip, supply
v236 → v238, profile ids P855–P860/P861/P862 → P863–P868/P869/P870,
part name rs_vpg → rs_vpgip, finalize base-file set extended
through v238, coverage dir v237cov → v239cov, tranche 234 → 236,
RS precedent lists extended through v237, finalize blocker text
updated for the v236-probe VirtualPortGroup supply, and the
profile definitions replaced wholesale with the §1
VirtualPortGroup/ip definitions over the 18 range leaves; no
labels changed). The adapted generator was diffed against
gen_corpus_v237.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v239.py + derive_out.txt in
hidden_files/v239probe/): exactly 18 classes (18 range /
0 enumeration), matching the v238 supply. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,604 / dev 11,225 / holdouts 35,243; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v239 (generated FIRST)

Generator: `gen_corpus_v239.py holdout`. Reservations:
RS profiles P869/P870 only.

- generated **120**: RS 120 (P869 60 / P870 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v239
- independent verification `verify_v239_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v239.py`, `verify_v239_common.py`,
`verify_v239_holdout.py` and `verify_v239_rs.py` were written
after the plan commit 7b94a250f and are committed with this batch
(same as v20–v238 practice); no v239 generation preceded the plan
commit.

## Batch 2 — RS (`rs_vpgip`)

Generator: `gen_corpus_v239.py rs_vpgip`. Profiles P863–P868.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v239_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS carries validation tool none, per
  method)
- prompt dedupes: **0**
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE landed in v238; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v239 120
- corpus total after v239: **train 186,939** / dev 11,250 /
  holdouts 35,363
- coverage (strict, v3_coverage.py): before v239 75,189 raw /
  39,775 normalized → after v239 additions **75,189 raw /
  39,775 normalized** (flat by design — every in-scope
  VirtualPortGroup/ip leaf was already evidenced by v238;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v239_addendum.json`
- git freeze check: no v1–v238 corpus file modified by this
  build (all v239 work in new files; v235 added no files)
- Next frontier: the deferred VirtualPortGroup/ipv6 subtree
  (3 GO classes), the other remaining non-reserved single-level
  interface list types (ucse, Serial, vmi, LISP, Multilink, Vif,
  overlay and smaller types), cross-family compositions, or a
  planned companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
