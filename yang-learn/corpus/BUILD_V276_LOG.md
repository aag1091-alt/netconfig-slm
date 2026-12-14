# Corpus v276 build log — DEPTH tranche 273 (IV + SR/TE, LISP-subinterface, all subtrees)

Plan: `yang-learn/CORPUS_V276_PLAN.md` (commit e0dd4feea,
committed BEFORE any v276 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v275 completed the Serial-subinterface tree
and named the other newly arbitrable subinterface types from the
v272 probe round as the next frontier; this tranche takes the
first of them, LISP-subinterface, in the v272/v274 all-subtrees
shape, and defers RS to v277 (the v272→v273 / v274→v275 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v276.py` (adapted from
`gen_corpus_v274.py`; disclosed adaptations in
CORPUS_V276_PLAN.md §3 / hidden_files/v276probe/make_gen.py:
scope Serial-subinterface/Serial → LISP-subinterface/LISP, version
v274 → v276, previous version v273 → v275, part names
iv_serialsub/srte_serialsub → iv_lispsub/srte_lispsub, NO_GO set
replaced wholesale with the 3 LISP-subinterface NO-GO paths,
holdout IP 10.99.74.1 → 10.99.76.1, tranche 271 → 273, RS
deferral v275 → v277, finalize blocker text rewritten for the
LISP-subinterface slice of the v272 probe round). The adapted
generator was diffed against gen_corpus_v274.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above, plus two disclosed
text corrections (the docstring's probe-round reference, which
v274's file mislabeled as its own round, restored to the v272
probe round and applied last so the version sweeps cannot touch
it — the v275 docstring lesson; and the holdout verifier's stale
10.99.72.1 token corrected to 10.99.76.1, no data or labels
affected). The class derivation was re-run pre-generation on
2026-12-14 (derive_v276.py in hidden_files/v276probe/): exactly
9 classes (8 range / 1 enumeration), 3 SR/TE-eligible,
0 PRE_EXCLUDED, all 9 present in the wide facts with types
identical to plan §1, must/when-free, and identical to the v272
probe GO set — ALL_CLASSES_OK True. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,034 / dev 12,564 / holdouts 38,731; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v276 (generated FIRST)

Generator: `gen_corpus_v276.py holdout`. Reservations: nested
LISP list name "24.1" only, holdout IP 10.99.76.1.

- generated **24**: IV 18 / SR 3 / TE 3
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **24**: split held_out_v276
- independent verification `verify_v276_holdout.py`: **24
  checked, 0 errors** (first run clean; re-verified clean after
  the train parts landed)

Note: `gen_corpus_v276.py`, `verify_v276_common.py`,
`verify_v276_holdout.py`, `verify_v276_iv.py` and
`verify_v276_srte.py` were written after the plan commit
e0dd4feea and are committed with this batch (same as v20–v275
practice); no v276 generation preceded the plan commit.

## Batch 2 — IV (`iv_lispsub`)

Generator: `gen_corpus_v276.py iv_lispsub`. All 9 classes.

- generated **77**; yangson drops **0**; prompt dedupes **0**
- final **77**: splits train 50 / dev 27; verdicts valid 43 /
  invalid 34
- independent verification `verify_v276_iv.py`: **77 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_lispsub`)

Generator: `gen_corpus_v276.py srte_lispsub`. The 3 eligible
classes only.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: SR 12 / TE 12; splits dev 24 / train 0 — the
  whole-group dev-quota assignment (v4 assign_splits, quota 26)
  places every SR/TE scenario group in dev when the part totals
  24 records, the same small-tranche outcome as v262/v268/v274;
  disclosed, not padded or re-split
- independent verification `verify_v276_srte.py`: **24 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v277; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +50 / dev +51; holdout-v276 24
- corpus total after v276: **train 197,084** / dev 12,615 /
  holdouts 38,755
- coverage (strict, v3_coverage.py accounting): before v276
  75,189 raw / 39,775 normalized → after v276 additions
  **75,189 raw / 39,775 normalized** (flat — every
  LISP-subinterface leaf was already evidenced by PM breadth;
  97.6% of the 77,026 goal). This tranche's gain is IV/SR/TE
  depth over 9 classes, reported as such.
- manifest: `corpus/manifest_v276_addendum.json`
- git freeze check: no v1–v275 corpus file modified by this
  build (all v276 work in new files)
- MILESTONE: with v276 the LISP-subinterface tree has
  IV/SR/TE depth on the v272 probe map (9 GO classes, 3
  SR/TE-eligible) — the twenty-seventh interface type with
  depth. Next frontier: RS profiles over the LISP-subinterface
  supply (v277), then the remaining newly arbitrable
  subinterface type (ATM-ACRsubinterface 24 GO), then
  cross-family compositions or a planned companion-state
  methodology extension for the Port-channel-subinterface /
  L2LISP-subinterface / MFR-subinterface ground. Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
