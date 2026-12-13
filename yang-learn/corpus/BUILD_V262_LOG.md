# Corpus v262 build log — DEPTH tranche 259 (IV + SR/TE, Multilink ipv6 subtree)

Plan: `yang-learn/CORPUS_V262_PLAN.md` (commit 2c041c95d,
committed BEFORE any v262 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v260 completed the Multilink ip subtree
IV/SR/TE depth on the v258 probe map (18 classes, 12
SR/TE-eligible), v261 supplied its RS profiles, and the v261
build log named the next frontier verbatim: the deferred
Multilink ipv6 subtree (3 GO classes) in its own IV/SR/TE + RS
tranches. This tranche takes the ipv6 subtree (the v256
ipv6-under-LISP pattern, list type changed to Multilink); RS
over these classes is deferred to v263. This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v262.py` (adapted from
gen_corpus_v260.py; disclosed adaptations in
CORPUS_V262_PLAN.md §3: scope Multilink ip subtree only →
Multilink ipv6 subtree only — SCOPE_SUBTREE = "ipv6" replaces
"ip" (the v250/v254/v256 mechanism), version v260 → v262,
assertions 18/12 → 3/3, part names
iv_multilinkip/srte_multilinkip →
iv_multilinkipv6/srte_multilinkipv6, holdout IP 10.99.60.1 →
10.99.62.1, finalize base-file set extended through v261,
coverage dir v260cov → v262cov, tranche 257 → 259, RS deferral
v261 → v263, finalize corpus/blocker texts updated for the
ipv6 scope (3 ipv6 GO in scope; the 6 interface-native and 18
ip GO classes were built in v258–v261; 9 NO-GO); provenance
references to the v258 probe preserved). The adapted generator
was diffed against gen_corpus_v260.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above (the four adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v262.py + derive_out.txt in hidden_files/v262probe/):
exactly 3 classes (2 range / 1 enumeration), 3 SR/TE-eligible,
0 PRE_EXCLUDED — identical to plan §1, with the derived transp
set exactly the v258 probe's tree=="ipv6" GO set and every
class's value pools and eligibility flag identical to the
probe's. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 193,838 / dev 12,046 / holdouts 37,603; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v262 (generated FIRST)

Generator: `gen_corpus_v262.py holdout`. Reservations:
Multilink name 24 only, holdout IP 10.99.62.1.

- generated **12**: IV 6 (3 classes × 1 bad + 1 valid),
  SR 3 / TE 3 (3 eligible classes × 1 scenario)
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **12**: split held_out_v262
- independent verification `verify_v262_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v262.py`, `verify_v262_common.py`,
`verify_v262_holdout.py`, `verify_v262_iv.py` and
`verify_v262_srte.py` were written after the plan commit
2c041c95d and are committed with this batch (same as v20–v261
practice); no v262 generation preceded the plan commit.

## Batch 2 — IV (`iv_multilinkipv6`)

Generator: `gen_corpus_v262.py iv_multilinkipv6`. All 3 in-scope classes.

- generated **23**; yangson drops **0**; prompt dedupes **0**
- final **23**: splits train 0 / dev 23 (the whole-group dev
  quota landed the whole part in dev — the v256 disclosed
  outcome for a 3-class tranche, carried unchanged, not
  re-split or padded); verdicts invalid 10 / valid 13
- independent verification `verify_v262_iv.py`: **23 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_multilinkipv6`)

Generator: `gen_corpus_v262.py srte_multilinkipv6`. The 3 eligible
classes only.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: splits train 0 / dev 24 (whole-group dev quota,
  same disclosed outcome as batch 2); families
  state_reconstruction 12 / typed_edit 12
- independent verification `verify_v262_srte.py`: **24 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **12 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche —
  RS deferred to v263; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +0 / dev +47; holdout-v262 12
- corpus total after v262: **train 193,838** / dev 12,093 /
  holdouts 37,615
- coverage (strict, v3_coverage.py): before v262 75,189 raw /
  39,775 normalized → after v262 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 3 classes,
  reported as such. The train +0 / dev +47 split is the v256
  disclosed whole-group-quota outcome for a 3-class tranche,
  reported as-is (not re-split, not padded).
- manifest: `corpus/manifest_v262_addendum.json`
- git freeze check: no v1–v261 corpus file modified by this
  build (all v262 work in new files)
- MILESTONE: with v262 the Multilink ipv6 subtree has full
  IV/SR/TE depth over the v258 probe map (3 classes, 3
  SR/TE-eligible). Next frontier: RS profiles over the ipv6
  range classes (v263) completes Multilink on the v258 probe
  map; then Vif, overlay and smaller types. Blockers unchanged
  (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved
  pools stay holdout-only; training held, $0 spend.
