# Corpus v272 build log — DEPTH tranche 269 (IV + SR/TE, ATM-subinterface all subtrees)

Plan: `yang-learn/CORPUS_V272_PLAN.md` (commit 62a32d59f,
committed BEFORE any v272 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v271 completed the CEM-ACR tree — the last
single-level interface list type with arbitrable ground — and
named cross-family compositions or a companion-state extension
as the next frontier. This tranche's probe round (§1 of the
plan) first checked the other named-but-unprobed ground, the
nested two-level subinterface types, and found
ATM-subinterface (plus LISP-subinterface, Serial-subinterface
and ATM-ACRsubinterface, deferred to their own tranches)
arbitrable under the established chain-only method: their
nested list keys carry NO cross-tree must, unlike
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface, whose key musts (verified from pyang this
run) keep them in the PCS_PARENT_MUST class. This tranche
supplies IV/SR/TE over all 33 GO classes of the
ATM-subinterface probe (all subtrees under the nested ATM
list: atm 2, backup 3, ipv6 3, pvc 22, uplink-extension 3);
RS profiles over these classes are deferred to v273. This
tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v272.py` (adapted from
gen_corpus_v270.py; disclosed adaptations in
CORPUS_V272_PLAN.md §3: scope CEM-ACR → ATM-subinterface,
version v270 → v272, RS deferral v271 → v273, prior-set
references v269 → v271, tranche 267 → 269, NO_GO replaced
with the 34 v272-probe NO-GO classes, DEFERRED_SUBTREES
unchanged (matched at transp segment [4] = the nested list
name ATM, so no GO class is deferred), assertions 24/12 →
33/15, part names iv_cemacr/srte_cemacr → iv_atmsub/srte_atmsub,
contexts integer names 1/2/3/24 → string names
"1.1"/"2.1"/"3.1"/"24.1" (the nested ATM list key is a
patterned string), holdout IP 10.99.70.1 → 10.99.72.1,
finalize base-file set extended through v271, coverage dir
v270cov → v272cov, finalize blocker text updated for the
v272 probe round). The adapted generator was diffed against
gen_corpus_v270.py (normalizing the renamed tokens) before
any generation: the only differences are the intended
version/scope/context changes above (the four adapted
verifiers diffed identically clean in kind; diff_out.txt in
hidden_files/v272probe/). The class derivation was re-run
pre-generation on 2026-12-13 (derive_v272.py in
hidden_files/v272probe/): exactly 33 classes (29 range /
4 enumeration), 15 SR/TE-eligible, 0 PRE_EXCLUDED — identical
to the probe GO set. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,977 / dev 12,405 / holdouts 38,371; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v272 (generated FIRST)

Generator: `gen_corpus_v272.py holdout`. Reservations:
ATM-subinterface name "24.1" only, holdout IP 10.99.72.1.

- generated **96**: IV 66 (33 classes × 1 bad + 1 valid),
  SR 15 / TE 15 (15 eligible classes × 1 scenario)
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **96**: split held_out_v272
- independent verification `verify_v272_holdout.py`: **96
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v272.py`, `verify_v272_common.py`,
`verify_v272_holdout.py`, `verify_v272_iv.py` and
`verify_v272_srte.py` were written after the plan commit
62a32d59f and are committed with this batch (same as
v20–v271 practice); no v272 generation preceded the plan
commit.

## Batch 2 — IV (`iv_atmsub`)

Generator: `gen_corpus_v272.py iv_atmsub`. All 33 in-scope classes.

- generated **277**; yangson drops **0**; prompt dedupes **0**
- final **277**: splits train 250 / dev 27; verdicts
  invalid 124 / valid 153
- independent verification `verify_v272_iv.py`: **277 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_atmsub`)

Generator: `gen_corpus_v272.py srte_atmsub`. The 15 eligible
classes only.

- generated **120**; yangson drops **0**; prompt dedupes **2**
- final **118**: splits train 92 / dev 26; families
  state_reconstruction 59 / typed_edit 59
- independent verification `verify_v272_srte.py`: **118 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **96 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **2** (holdout 0, IV 0, SR/TE 2)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche —
  RS deferred to v273; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +342 / dev +53; holdout-v272 96
- corpus total after v272: **train 196,319** / dev 12,458 /
  holdouts 38,467
- coverage (strict, v3_coverage.py accounting): before v272
  75,189 raw / 39,775 normalized → after v272 additions
  **75,189 raw / 39,775 normalized** (flat — every IV/SR/TE
  target leaf was already evidenced by PM breadth; 97.6% of
  the 77,026 goal). This tranche's gain is IV/SR/TE depth over
  33 classes, reported as such.
- manifest: `corpus/manifest_v272_addendum.json`
- git freeze check: no v1–v271 corpus file modified by this
  build (all v272 work in new files)
- MILESTONE: with v272 the ATM-subinterface tree has full
  IV/SR/TE depth on the v272 probe map (33 GO classes, 15
  SR/TE-eligible) — the twenty-fifth interface type completed
  and the first nested two-level subinterface type, arbitrated
  under the established chain-only method because its nested
  list key carries no cross-tree must. Next frontier: RS
  profiles over the ATM-subinterface classes (v273), then the
  other newly arbitrable subinterface types
  (Serial-subinterface 9 GO, LISP-subinterface 9 GO,
  ATM-ACRsubinterface 24 GO), then cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
