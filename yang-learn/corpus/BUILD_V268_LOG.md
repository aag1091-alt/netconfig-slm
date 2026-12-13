# Corpus v268 build log — DEPTH tranche 265 (IV + SR/TE, Vif ipv6 subtree)

Plan: `yang-learn/CORPUS_V268_PLAN.md` (commit 289870460,
committed BEFORE any v268 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v266 completed the Vif ip subtree
IV/SR/TE depth on the v264 probe map (18 classes, 12
SR/TE-eligible), v267 supplied its RS profiles, and the v267
build log named the next frontier verbatim: the deferred
Vif ipv6 subtree (3 GO classes) in its own IV/SR/TE + RS
tranches. This tranche takes the ipv6 subtree (the v262
ipv6-under-Multilink pattern, list type changed to Vif); RS
over these classes is deferred to v269. This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v268.py` (adapted from
gen_corpus_v266.py; disclosed adaptations in
CORPUS_V268_PLAN.md §3: scope Vif ip subtree only →
Vif ipv6 subtree only — SCOPE_SUBTREE = "ipv6" replaces
"ip" (the v250/v254/v256/v262 mechanism), version v266 → v268,
assertions 18/12 → 3/3, part names
iv_vifip/srte_vifip → iv_vifipv6/srte_vifipv6, holdout IP 10.99.66.1 →
10.99.68.1, finalize base-file set extended through v267,
coverage dir v266cov → v268cov, tranche 263 → 265, RS deferral
v267 → v269, finalize corpus/blocker texts updated for the
ipv6 scope (3 ipv6 GO in scope; the 6 interface-native and 18
ip GO classes were built in v264–v267; 5 NO-GO); provenance
references to the v264 probe preserved). The adapted generator
was diffed against gen_corpus_v266.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above (the four adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v268.py + derive_out.txt in hidden_files/v268probe/):
exactly 3 classes (2 range / 1 enumeration), 3 SR/TE-eligible,
0 PRE_EXCLUDED — identical to plan §1, with the derived transp
set exactly the v264 probe's tree=="ipv6" GO set and every
class's value pools and eligibility flag identical to the
probe's. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,066 / dev 12,255 / holdouts 38,047; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v268 (generated FIRST)

Generator: `gen_corpus_v268.py holdout`. Reservations:
Vif name 24 only, holdout IP 10.99.68.1.

- generated **12**: IV 6 (3 classes × 1 bad + 1 valid),
  SR 3 / TE 3 (3 eligible classes × 1 scenario)
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **12**: split held_out_v268
- independent verification `verify_v268_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v268.py`, `verify_v268_common.py`,
`verify_v268_holdout.py`, `verify_v268_iv.py` and
`verify_v268_srte.py` were written after the plan commit
289870460 and are committed with this batch (same as v20–v267
practice); no v268 generation preceded the plan commit.

## Batch 2 — IV (`iv_vifipv6`)

Generator: `gen_corpus_v268.py iv_vifipv6`. All 3 in-scope classes.

- generated **23**; yangson drops **0**; prompt dedupes **0**
- final **23**: splits train 0 / dev 23 (the whole-group dev
  quota landed the whole part in dev — the v256/v262 disclosed
  outcome for a 3-class tranche, carried unchanged, not
  re-split or padded); verdicts invalid 10 / valid 13
- independent verification `verify_v268_iv.py`: **23 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_vifipv6`)

Generator: `gen_corpus_v268.py srte_vifipv6`. The 3 eligible
classes only.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: splits train 0 / dev 24 (whole-group dev quota,
  same disclosed outcome as batch 2); families
  state_reconstruction 12 / typed_edit 12
- independent verification `verify_v268_srte.py`: **24 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed: **12 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche —
  RS deferred to v269; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +0 / dev +47; holdout-v268 12
- corpus total after v268: **train 195,066** / dev 12,302 /
  holdouts 38,059
- coverage (strict, v3_coverage.py): before v268 75,189 raw /
  39,775 normalized → after v268 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 3 classes,
  reported as such. The train +0 / dev +47 split is the v256/v262
  disclosed whole-group-quota outcome for a 3-class tranche,
  reported as-is (not re-split, not padded).
- manifest: `corpus/manifest_v268_addendum.json`
- git freeze check: no v1–v267 corpus file modified by this
  build (all v268 work in new files)
- MILESTONE: with v268 the Vif ipv6 subtree has full
  IV/SR/TE depth over the v264 probe map (3 classes, 3
  SR/TE-eligible). Next frontier: RS profiles over the ipv6
  range classes (v269) completes Vif on the v264 probe
  map; then overlay and smaller remaining non-reserved
  interface types. Blockers unchanged
  (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
