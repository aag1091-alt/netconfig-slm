# Corpus v278 build log — DEPTH tranche 275 (IV + SR/TE, ATM-ACRsubinterface, all subtrees)

Plan: `yang-learn/CORPUS_V278_PLAN.md` (commit 81b6bd42e,
committed BEFORE any v278 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v277 completed the LISP-subinterface tree
and named the last newly arbitrable subinterface type on the
v272 probe map, ATM-ACRsubinterface, as the next frontier; this
tranche takes it in the v272/v274/v276 all-subtrees shape, and
defers RS to v279 (the v272→v273 / v274→v275 / v276→v277
pattern). This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v278.py` (adapted from
`gen_corpus_v276.py`; disclosed adaptations in
CORPUS_V278_PLAN.md §3 / hidden_files/v278probe/make_gen.py:
scope LISP-subinterface/LISP → ATM-ACRsubinterface/ATM-ACR,
version v276 → v278, previous version v275 → v277, part names
iv_lispsub/srte_lispsub → iv_atmacrsub/srte_atmacrsub, NO_GO set
replaced wholesale with the 21 ATM-ACRsubinterface NO-GO paths,
context names "1.1"/"2.1"/"3.1"/"24.1" →
"1.1/1/1/1"/"2.1/1/1/1"/"3.1/1/1/1"/"9.9/9/9/9" (the nested
ATM-ACR list key pattern `[0-9]\.([0-9]/){3}[0-9]`, re-verified
2026-12-14 directly from the pyang wide load), holdout IP
10.99.76.1 → 10.99.78.1, tranche 273 → 275, RS deferral
v277 → v279, class-count assertions 9/3 → 24/12, finalize
blocker text rewritten for the ATM-ACRsubinterface slice of
the v272 probe round). The adapted generator was diffed against
gen_corpus_v276.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope changes above, plus one disclosed text
correction (the holdout verifier's escaped holdout-name token
in its error message, stale "24.1" corrected to "9.9/9/9/9",
no data or labels affected; the first make_gen pass also
mangled the unrelated L2LISP-subinterface name in the blocker
text via substring replacement — caught before any generation,
fixed by protecting that token in make_gen.py, and the blocker
sentence then rewrote cleanly). The class derivation was
re-run pre-generation on 2026-12-14 (derive_v278.py in
hidden_files/v278probe/): exactly 24 classes (22 range /
2 enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED, identical
to the v272 probe GO set — ALL_CLASSES_OK True. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,419 / dev 12,640 / holdouts 38,875; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v278 (generated FIRST)

Generator: `gen_corpus_v278.py holdout`. Reservations: nested
ATM-ACR list name "9.9/9/9/9" only, holdout IP 10.99.78.1.

- generated **72**: IV 48 / SR 12 / TE 12
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **72**: split held_out_v278
- independent verification `verify_v278_holdout.py`: **72
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v278.py`, `verify_v278_common.py`,
`verify_v278_holdout.py`, `verify_v278_iv.py` and
`verify_v278_srte.py` were written after the plan commit
81b6bd42e and are committed with this batch (same as
v20–v277 practice); no v278 generation preceded the plan
commit.

## Batch 2 — IV (`iv_atmacrsub`)

Generator: `gen_corpus_v278.py iv_atmacrsub`. All 24 classes.

- generated **200**; yangson drops **0**; prompt dedupes **0**
- final **200**: splits train 173 / dev 27; verdicts valid 110 /
  invalid 90
- independent verification `verify_v278_iv.py`: **200 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_atmacrsub`)

Generator: `gen_corpus_v278.py srte_atmacrsub`. The 12 eligible
classes only.

- generated **96**; yangson drops **0**; prompt dedupes **2**
- final **94**: SR 47 / TE 47; splits train 68 / dev 26
- the 2 dedupes are the route-bridged "set" v2 SR/TE pair: the
  enumeration pool has only 2 members, so v2 repeats v0's
  old/new pair under a VARIANT_CTXS entry identical to v0's —
  the same disclosed outcome as v272 batch 3 (2 prompt dedupes
  on the identical class shape in ATM-subinterface)
- independent verification `verify_v278_srte.py`: **94 checked,
  0 errors** (first run clean)
- holdout re-verified after the train parts landed:
  **72 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **2** (holdout 0, IV 0, SR/TE 2 — the
  route-bridged set-pair disclosed in batch 3)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v279; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +241 / dev +53; holdout-v278 72
- corpus total after v278: **train 197,660** / dev 12,693 /
  holdouts 38,947
- coverage (strict, v3_coverage.py accounting): before v278
  75,189 raw / 39,775 normalized → after v278 additions
  **75,189 raw / 39,775 normalized** (flat — every
  ATM-ACRsubinterface leaf was already evidenced by PM breadth;
  97.6% of the 77,026 goal). This tranche's gain is IV/SR/TE
  depth over 24 classes, reported as such.
- manifest: `corpus/manifest_v278_addendum.json`
- git freeze check: no v1–v277 corpus file modified by this
  build (all v278 work in new files)
- MILESTONE: with v278 the ATM-ACRsubinterface tree has
  IV/SR/TE depth on the v272 probe map (24 GO classes, 12
  SR/TE-eligible) — the twenty-eighth interface type with
  depth and the fourth nested two-level subinterface type.
  Next frontier: RS profiles over the ATM-ACRsubinterface
  supply (v279), then cross-family compositions or a planned
  companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
