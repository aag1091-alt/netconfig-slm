# Corpus v245 build log — DEPTH tranche 242 (RS, ucse/ipv6 profiles)

Plan: `yang-learn/CORPUS_V245_PLAN.md` (commit 23c4a5fc7,
committed BEFORE any v245 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v244 supplied IV/SR/TE depth over the 3
ipv6-under-ucse GO classes; this tranche supplies
their RS profiles (deferred from v244, the v242→v243 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v245.py` (adapted from gen_corpus_v241.py;
disclosed adaptations in CORPUS_V245_PLAN.md §3: scope
VirtualPortGroup → ucse, supply v240 → v244, profile ids
P871–P876/P877/P878 → P887–P892/P893/P894, part name
rs_vpgipv6 → rs_ucseipv6, finalize base-file set
extended through v244, coverage dir v241cov → v245cov, tranche
238 → 242, RS precedent lists extended through v243, finalize
blocker text updated for the v242-probe ucse/ipv6 supply (11 NO-GO
ucse classes, the 3 ipv6 ones via NO_GO in v244), and the profile definitions carried over unchanged from
v241 (the 3 leaves, ranges, predicates and question values are
identical between the ipv6-under-VirtualPortGroup and
ipv6-under-ucse supplies); no labels changed). The adapted generator was diffed against
gen_corpus_v241.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v245.py + derive_out.txt in
hidden_files/v245probe/): exactly 3 classes (2 range /
1 enumeration), all 3 chosen paths present in the v244
classes() table AND in the v244 records, ranges identical,
ALL_LEAVES_OK. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,375 / dev 11,451 / holdouts 35,837; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v245 (generated FIRST)

Generator: `gen_corpus_v245.py holdout`. Reservations:
RS profiles P893/P894 only.

- generated **120**: RS 120 (P893 60 / P894 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v245
- independent verification `verify_v245_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v245.py`, `verify_v245_common.py`,
`verify_v245_holdout.py` and `verify_v245_rs.py` were written
after the plan commit 23c4a5fc7 and are committed with this batch
(same as v20–v244 practice); no v245 generation preceded the plan
commit.

## Batch 2 — RS (`rs_ucseipv6`)

Generator: `gen_corpus_v245.py rs_ucseipv6`. Profiles P887–P892.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v245_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS carries validation tool none, per
  method)
- prompt dedupes: **0**
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE landed in v244; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v245 120
- corpus total after v245: **train 188,710** / dev 11,476 /
  holdouts 35,957
- coverage (strict, v3_coverage.py): before v245 75,189 raw /
  39,775 normalized → after v245 additions **75,189 raw /
  39,775 normalized** (flat by design — every RS rule-target
  leaf was already evidenced by v244; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v245_addendum.json`
- git freeze check: no v1–v244 corpus file modified by this
  build (all v245 work in new files; v235 added no files)
- MILESTONE: with v245 the ucse tree is complete
  on the v242 probe map — interface-native (v242/v243) and ipv6
  (v244/v245) all have full IV/SR/TE/RS
  depth; no ucse GO classes remain deferred. Next frontier:
  the other remaining non-reserved single-level interface list
  types (Serial, vmi, LISP, Multilink, Vif, overlay and
  smaller types), cross-family compositions, or a planned
  companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
