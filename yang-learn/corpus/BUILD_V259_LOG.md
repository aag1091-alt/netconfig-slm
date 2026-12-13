# Corpus v259 build log — DEPTH tranche 256 (RS, Multilink profiles)

Plan: `yang-learn/CORPUS_V259_PLAN.md` (commit 0488592d7,
committed BEFORE any v259 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v258 completed the Multilink interface-native
IV depth on the v258 probe map (SR/TE empty by construction)
and deferred RS to this tranche. This tranche supplies that RS
over all 6 v258 range classes (6 train profiles P943–P948, 2
holdout profiles P949/P950). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v259.py` (adapted from gen_corpus_v249.py;
disclosed adaptations in CORPUS_V259_PLAN.md §3: scope
vmi → Multilink, version v249 → v259, supply v248 → v258, profile
ids P903–P908/P909/P910 → P943–P948 / P949/P950, part name
rs_vmi → rs_multilink, finalize base-file set extended through
v258, coverage dir v249cov → v259cov, tranche 246 → 256, RS
precedent lists extended through v257, denominator_normalized
68248 → 68250, finalize blocker text updated for the v258
probe (9 NO-GO classes) plus the header supply-note numbers
corrected to the v258 probe (21 deferred ip/ipv6 GO, 9 NO-GO;
v249 carried stale 131/20 numbers inherited from its own
source)). The adapted generator was diffed against
gen_corpus_v249.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). One adaptation
bug was caught by a value-list audit BEFORE any generation:
the version sweep turned the P947 rule-4 tested value 249
(just below the exactly-250 target) into 259 — restored to
249 in the generator and in make_gen.py, no records written
before the fix; the question value lists are now identical
to v249's. The class derivation was re-run pre-generation on
2026-12-13 (derive_v259.py + derive_out.txt in
hidden_files/v259probe/): exactly 6 classes
(6 range / 0 enumeration), ranges identical to plan §1, all
leaves present in the v258 records, ALL_LEAVES_OK True. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,965 / dev 11,943 / holdouts 37,303; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v259 (generated FIRST)

Generator: `gen_corpus_v259.py holdout`. Reservations:
profiles P949/P950 only.

- generated **120**: RS 120 (P949 60 / P950 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v259
- independent verification `verify_v259_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v259.py`, `verify_v259_common.py`,
`verify_v259_holdout.py` and `verify_v259_rs.py` were written
after the plan commit 0488592d7 and are committed with this
batch (same as v20–v258 practice); no v259 generation preceded
the plan commit.

## Batch 2 — RS (`rs_multilink`)

Generator: `gen_corpus_v259.py rs_multilink`. Profiles P943–P948.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v259_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (RS carries
  `validation: {tool: none}` — profile rules, no yangson
  arbitration, per the RS method)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV was supplied by v258 (SR/TE empty by construction);
  PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v259 120
- corpus total after v259: **train 193,300** / dev 11,968 /
  holdouts 37,423
- coverage (strict, v3_coverage.py): before v259 75,189 raw /
  39,775 normalized → after v259 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v258; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 6 classes, reported as such.
- manifest: `corpus/manifest_v259_addendum.json`
- git freeze check: no v1–v258 corpus file modified by this
  build (all v259 work in new files)
- MILESTONE: with v259 the Multilink interface-native subtrees have
  full IV/RS depth over the v258 probe map — RS over all 6
  in-scope range leaves; SR/TE empty by construction in v258.
  Next frontier: the deferred Multilink ip subtree (18 GO
  classes, 12 SR/TE-eligible) and ipv6 subtree (3 GO classes)
  in their own IV/SR/TE + RS tranches; then Vif, overlay and
  smaller types. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER, PCS_PARENT_MUST); reserved pools stay
  holdout-only; training held, $0 spend.
