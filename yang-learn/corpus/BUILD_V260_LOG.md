# Corpus v260 build log — DEPTH tranche 257 (IV + SR/TE, Multilink ip subtree)

Plan: `yang-learn/CORPUS_V260_PLAN.md` (commit c7b7a52f1,
committed BEFORE any v260 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v258 completed the Multilink interface-native
IV depth on the v258 probe map (SR/TE empty by construction) and
v259 its RS profiles; the v259 build log named the next frontier
verbatim: the deferred Multilink ip subtree (18 GO classes, 12
SR/TE-eligible) and ipv6 subtree (3 GO classes) in their own
IV/SR/TE + RS tranches. This tranche takes the ip subtree (the
v254/v256 protocol-subtree pattern); RS over these classes is
deferred to v261 and the ipv6 subtree stays deferred to its own
tranche. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v260.py` (adapted from
gen_corpus_v258.py; disclosed adaptations in
CORPUS_V260_PLAN.md §3: scope Multilink/interface-native →
Multilink ip subtree only — SCOPE_SUBTREE = "ip" replaces the
DEFERRED_SUBTREES filter (the v250/v254/v256 mechanism), version
v258 → v260, assertions 6/0 → 18/12, part names
iv_multilink/srte_multilink → iv_multilinkip/srte_multilinkip,
holdout IP 10.99.58.1 → 10.99.60.1, finalize base-file set
extended through v259, coverage dir v258cov → v260cov, tranche
255 → 257, RS deferral v259 → v261, finalize corpus/blocker
texts updated for the ip-subtree scope; provenance references
to the v258 probe preserved). The adapted generator was diffed
against gen_corpus_v258.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope changes above (the four adapted verifiers diffed
identically clean in kind). The class derivation was re-run
pre-generation on 2026-12-13 (derive_v260.py + derive_out.txt
in hidden_files/v260probe/): exactly 18 classes (18 range / 0
enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED — identical to
plan §1, with the derived transp set exactly the v258 probe's
tree=="ip" GO set and every class's value pools and eligibility
flag identical to the probe's. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 193,300 / dev 11,968 / holdouts 37,423; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v260 (generated FIRST)

Generator: `gen_corpus_v260.py holdout`. Reservations:
Multilink name 24 only, holdout IP 10.99.60.1.

- generated **60**: IV 36 (18 classes × 1 bad + 1 valid),
  SR 12 / TE 12 (12 eligible classes × 1 scenario)
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **60**: split held_out_v260
- independent verification `verify_v260_holdout.py`: **60
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v260.py`, `verify_v260_common.py`,
`verify_v260_holdout.py`, `verify_v260_iv.py` and
`verify_v260_srte.py` were written after the plan commit
c7b7a52f1 and are committed with this batch (same as v20–v259
practice); no v260 generation preceded the plan commit.

## Batch 2 — IV (`iv_multilinkip`)

Generator: `gen_corpus_v260.py iv_multilinkip`. All 18 in-scope classes.

- generated **160**; yangson drops **0**; prompt dedupes **0**
- final **160**: splits train 133 / dev 27; verdicts
  invalid 72 / valid 88
- independent verification `verify_v260_iv.py`: **160 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_multilinkip`)

Generator: `gen_corpus_v260.py srte_multilinkip`. The 12 eligible
classes only.

- generated **96**; yangson drops **0**; prompt dedupes **0**
- final **96**: splits train 70 / dev 26; families
  state_reconstruction 48 / typed_edit 48
- independent verification `verify_v260_srte.py`: **96 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **60 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche —
  RS deferred to v261; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +203 / dev +53; holdout-v260 60
- corpus total after v260: **train 193,503** / dev 12,021 /
  holdouts 37,483
- coverage (strict, v3_coverage.py): before v260 75,189 raw /
  39,775 normalized → after v260 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 18 classes,
  reported as such.
- manifest: `corpus/manifest_v260_addendum.json`
- git freeze check: no v1–v259 corpus file modified by this
  build (all v260 work in new files)
- MILESTONE: with v260 the Multilink ip subtree has full
  IV/SR/TE depth over the v258 probe map (18 classes, 12
  SR/TE-eligible). Next frontier: RS profiles over the ip
  range classes (v261), then the deferred Multilink ipv6
  subtree (3 GO classes) in its own IV/SR/TE + RS tranches;
  then Vif, overlay and smaller types. Blockers unchanged
  (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved
  pools stay holdout-only; training held, $0 spend.
