# Corpus v241 build log — DEPTH tranche 238 (RS, VirtualPortGroup/ipv6 profiles)

Plan: `yang-learn/CORPUS_V241_PLAN.md` (commit f0a89c218,
committed BEFORE any v241 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v240 supplied IV/SR/TE depth over the 3
ipv6-under-VirtualPortGroup GO classes; this tranche supplies
their RS profiles (deferred from v240, the v238→v239 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v241.py` (adapted from gen_corpus_v215.py;
disclosed adaptations in CORPUS_V241_PLAN.md §3: scope
Virtual-Template → VirtualPortGroup, supply v214 → v240, profile ids
P775–P780/P781/P782 → P871–P876/P877/P878, part name
rs_virtualtemplateipv6 → rs_vpgipv6, finalize base-file set
extended through v240, coverage dir v215cov → v241cov, tranche
212 → 238, RS precedent lists extended through v239, finalize
blocker text updated for the v236-probe VirtualPortGroup/ipv6
supply, and the profile definitions carried over unchanged from
v215 (the 3 leaves, ranges, predicates and question values are
identical between the ipv6-under-Virtual-Template and
ipv6-under-VirtualPortGroup supplies); no labels changed). The adapted generator was diffed against
gen_corpus_v215.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v241.py + derive_out.txt in
hidden_files/v241probe/): exactly 3 classes (2 range /
1 enumeration), all 3 chosen paths present in the v240
classes() table AND in the v240 records, ranges identical,
ALL_LEAVES_OK. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,939 / dev 11,297 / holdouts 35,375; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v241 (generated FIRST)

Generator: `gen_corpus_v241.py holdout`. Reservations:
RS profiles P877/P878 only.

- generated **120**: RS 120 (P877 60 / P878 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v241
- independent verification `verify_v241_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v241.py`, `verify_v241_common.py`,
`verify_v241_holdout.py` and `verify_v241_rs.py` were written
after the plan commit f0a89c218 and are committed with this batch
(same as v20–v240 practice); no v241 generation preceded the plan
commit.

## Batch 2 — RS (`rs_vpgipv6`)

Generator: `gen_corpus_v241.py rs_vpgipv6`. Profiles P871–P876.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v241_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS carries validation tool none, per
  method)
- prompt dedupes: **0**
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE landed in v240; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v241 120
- corpus total after v241: **train 187,274** / dev 11,322 /
  holdouts 35,495
- coverage (strict, v3_coverage.py): before v241 75,189 raw /
  39,775 normalized → after v241 additions **75,189 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v240; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v241_addendum.json`
- git freeze check: no v1–v240 corpus file modified by this
  build (all v241 work in new files; v235 added no files)
- MILESTONE: with v241 the VirtualPortGroup tree is complete
  on the v236 probe map — interface-native (v236/v237), ip
  (v238/v239) and ipv6 (v240/v241) all have full IV/SR/TE/RS
  depth; no VirtualPortGroup GO classes remain deferred. Next frontier:
  the other remaining non-reserved single-level interface list
  types (ucse, Serial, vmi, LISP, Multilink, Vif, overlay and
  smaller types), cross-family compositions, or a planned
  companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
