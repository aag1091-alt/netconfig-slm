# Corpus v266 build log — DEPTH tranche 263 (IV + SR/TE, Vif ip subtree)

Plan: `yang-learn/CORPUS_V266_PLAN.md` (commit 970872f37,
committed BEFORE any v266 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v264 supplied IV depth over the 6
interface-native GO classes of the Vif tree and v265 their RS
profiles, deferring the ip subtree (18 GO classes, 12
SR/TE-eligible) to this tranche (the v93 pattern). This tranche
supplies that IV/SR/TE depth: SCOPE_SUBTREE = "ip" over the
v264 probe supply, RS deferred to v267 (the v260→v261 pattern),
the ipv6 subtree (3 GO classes) deferred to its own later
tranches. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v266.py` (adapted from
gen_corpus_v260.py; disclosed adaptations in
CORPUS_V266_PLAN.md §3: scope Multilink ip → Vif ip, version
v260 → v266, NO_GO replaced with the 5 v264-probe Vif NO-GO
classes, assertions 18/12 unchanged, part names
iv_multilinkip/srte_multilinkip → iv_vifip/srte_vifip, holdout
IP 10.99.60.1 → 10.99.66.1, finalize base-file set extended
through v265, coverage dir v260cov → v266cov, tranche 257 →
263, RS deferral v261 → v267, finalize blocker text updated
for the v264 probe (32 candidates, 27 GO / 5 NO-GO)). The
adapted generator was diffed against gen_corpus_v260.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/NO_GO changes
above (the adapted verifiers diffed identically clean in
kind). Two stale header counts in the adapted generator
(36 candidates / 9 NO-GO, carried from the v260 header) were
corrected to the v264 probe's 32 / 5 before any generation,
and the adapted holdout verifier's holdout-IP token was
corrected 10.99.60.1 → 10.99.66.1 before its first run — no
labels changed. The class derivation was re-run
pre-generation on 2026-12-13 (derive_v266.py + derive_out.txt
in hidden_files/v266probe/): exactly 18 classes (18 range / 0
enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED — identical to
plan §1, with every class's value pools and eligibility flag
matching the v264 probe's ip GO set (MATCH_PROBE True). All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,535 / dev 12,170 / holdouts 37,867; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v266 (generated FIRST)

Generator: `gen_corpus_v266.py holdout`. Reservations: Vif
name 24 only, holdout IP 10.99.66.1.

- generated **60**: IV 36, SR 12, TE 12
- yangson drops **0**; prompt-overlap drops **0**
- final **60**: split held_out_v266
- independent verification `verify_v266_holdout.py`: **60
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v266.py`, `verify_v266_common.py`,
`verify_v266_holdout.py`, `verify_v266_iv.py` and
`verify_v266_srte.py` were written after the plan commit
970872f37 and are committed with this batch (same as v20–v265
practice); no v266 generation preceded the plan commit.

## Batch 2 — IV (`iv_vifip`)

Generator: `gen_corpus_v266.py iv_vifip`. All 18 in-scope classes.

- generated **160**; yangson drops **0**; prompt dedupes **0**
- final **160**: splits train 126 / dev 34; verdicts
  invalid 72 / valid 88
- independent verification `verify_v266_iv.py`: **160 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_vifip`)

Generator: `gen_corpus_v266.py srte_vifip`. The 12 eligible
classes only.

- generated **96**; yangson drops **0**; prompt dedupes **0**
- final **96**: splits train 70 / dev 26; families
  state_reconstruction 48 / typed_edit 48
- independent verification `verify_v266_srte.py`: **96 checked,
  0 errors** (first run clean)
- holdout re-verified after the train parts landed:
  **60 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v267; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +196 / dev +60; holdout-v266 60
- corpus total after v266: **train 194,731** / dev 12,230 /
  holdouts 37,927
- coverage (strict, v3_coverage.py): before v266 75,189 raw /
  39,775 normalized → after v266 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE-evidenced leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 18 classes,
  reported as such.
- manifest: `corpus/manifest_v266_addendum.json`
- git freeze check: no v1–v265 corpus file modified by this
  build (all v266 work in new files)
- MILESTONE: with v266 the Vif ip ground has IV/SR/TE depth.
  Next frontier: RS profiles over the 18 Vif ip classes
  (v267), then the deferred Vif ipv6 subtree (3 GO classes)
  in its own IV/SR/TE + RS tranches, completing Vif on the
  v264 probe map; then overlay and smaller remaining
  non-reserved interface types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
