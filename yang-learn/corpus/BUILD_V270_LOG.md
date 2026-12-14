# Corpus v270 build log — DEPTH tranche 267 (IV + SR/TE, CEM-ACR all subtrees)

Plan: `yang-learn/CORPUS_V270_PLAN.md` (commit 0751594d5,
committed BEFORE any v270 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v269 completed the Vif tree and named the
next frontier (overlay and smaller remaining non-reserved
interface types); this tranche's probe round found overlay
(0/63), pseudowire (0/1), ATM-ACR (0/45) and CEM (0/45) wholly
NO-GO and TwentyFiveGigabitEthernet empty (0 candidates) on the
scoped library, and CEM-ACR the one remaining single-level type
with arbitrable ground (24 GO of 45 candidates). This tranche
supplies IV/SR/TE over all 24 GO classes (all subtrees: atm 2,
pvc 22); RS profiles over these classes are deferred to v271.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v270.py` (adapted from
gen_corpus_v264.py; disclosed adaptations in
CORPUS_V270_PLAN.md §3: scope Vif/interface-native → CEM-ACR/all
subtrees, version v264 → v270, NO_GO replaced with the 21
v270-probe CEM-ACR NO-GO classes, DEFERRED_SUBTREES unchanged
(none occur under CEM-ACR), assertions 6/0 → 24/12, part names
iv_vif/srte_vif → iv_cemacr/srte_cemacr, holdout IP
10.99.58.1 → 10.99.70.1 in full (the v264 make_gen's cnt=0
replacement was a Python no-op, which is why v264 kept the
v258 IP), finalize base-file set extended through v269,
coverage dir v264cov → v270cov, tranche 261 → 267, RS deferral
v265 → v271, finalize blocker text updated for the v270 probe
round). The adapted generator was diffed against
gen_corpus_v264.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope changes above (the four adapted verifiers diffed
identically clean in kind; diff_out.txt in
hidden_files/v270probe/). The class derivation was re-run
pre-generation on 2026-12-13 (derive_v270.py + derive_out.txt
in hidden_files/v270probe/): exactly 24 classes (19 range /
5 enumeration), 12 SR/TE-eligible under the generator rule
(the probe's 13th eligible class, the single-member enumeration
atm/bandwidth, is IV-only under the generator rule),
0 PRE_EXCLUDED — identical to the probe GO set. All files
passed py_compile before any generation.
DISCLOSED GENERATOR FIX (pre-commit, during holdout bring-up):
the first holdout invocation dropped 44/48 IV and 11/12 SR/TE
pairs — the nested pvc list key `local-vpi-vci` is a plain
string leaf, and the v264-lineage `_dummy_for` fall-through
returned the integer CEM-ACR ctx name (24) as its dummy,
failing RawTypeError ("expected string value") at the pvc key
on every pvc instance (the probe, whose ctx name was the
string "1/0/1", never hit this). Fix: `_dummy_for` now derives
the string dummy from an integer ctx name as `"<name>/0/1"`
(train 1/0/1 / 2/0/1 / 3/0/1, holdout 24/0/1), yangson-validated
on the failing instance shape before regeneration (all three
candidate forms tested valid; local-vpi-vci is `string` with no
pattern in Cisco-IOS-XE-atm). No labels, values or verdicts
changed; the partial holdout (6 records) was discarded and the
batch regenerated with --force (below).

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,401 / dev 12,327 / holdouts 38,179; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v270 (generated FIRST)

Generator: `gen_corpus_v270.py holdout`. Reservations:
CEM-ACR name 24 only, holdout IP 10.99.70.1.

- generated **72**: IV 48 (24 classes × 1 bad + 1 valid),
  SR 12 / TE 12 (12 eligible classes × 1 scenario)
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **72**: split held_out_v270
- independent verification `verify_v270_holdout.py`: **72
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v270.py`, `verify_v270_common.py`,
`verify_v270_holdout.py`, `verify_v270_iv.py` and
`verify_v270_srte.py` were written after the plan commit
0751594d5 and are committed with this batch (same as
v20–v269 practice); no v270 generation preceded the plan
commit (the discarded first holdout invocation post-dates the
plan commit and the generator fix above).

## Batch 2 — IV (`iv_cemacr`)

Generator: `gen_corpus_v270.py iv_cemacr`. All 24 in-scope classes.

- generated **200**; yangson drops **0**; prompt dedupes **0**
- final **200**: splits train 173 / dev 27; verdicts
  invalid 90 / valid 110
- independent verification `verify_v270_iv.py`: **200 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_cemacr`)

Generator: `gen_corpus_v270.py srte_cemacr`. The 12 eligible
classes only.

- generated **96**; yangson drops **0**; prompt dedupes **2**
- final **94**: splits train 68 / dev 26; families
  state_reconstruction 47 / typed_edit 47
- independent verification `verify_v270_srte.py`: **94 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **72 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (the 44 IV + 22 SR/TE
  drops of the discarded first holdout invocation were the
  disclosed `_dummy_for` string-key bug, fixed pre-commit;
  the regenerated build dropped nothing)
- prompt dedupes: **2** (holdout 0, IV 0, SR/TE 2)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche —
  RS deferred to v271; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +241 / dev +53; holdout-v270 72
- corpus total after v270: **train 195,642** / dev 12,380 /
  holdouts 38,251
- coverage (strict, v3_coverage.py accounting): before v270
  75,189 raw / 39,775 normalized → after v270 additions
  **75,189 raw / 39,775 normalized** (flat — every IV/SR/TE
  target leaf was already evidenced by PM breadth; 97.6% of
  the 77,026 goal). This tranche's gain is IV/SR/TE depth over
  24 classes, reported as such.
- manifest: `corpus/manifest_v270_addendum.json`
- git freeze check: no v1–v269 corpus file modified by this
  build (all v270 work in new files)
- MILESTONE: with v270 the CEM-ACR tree has full IV/SR/TE
  depth on the v270 probe map (24 GO classes, 12 SR/TE-eligible)
  — the twenty-fourth interface type completed, and the LAST
  single-level interface list type with arbitrable ground on
  the current probe map (overlay 0/63, pseudowire 0/1,
  ATM-ACR 0/45, CEM 0/45, TwentyFiveGigabitEthernet
  0 candidates, all probed in this tranche's round). Next
  frontier: RS profiles over the CEM-ACR classes (v271), then
  cross-family compositions or a planned companion-state
  methodology extension for the Port-channel-subinterface
  ground. Blockers unchanged (B1, VRF_DEF_MUST,
  PCS_PARENT_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
