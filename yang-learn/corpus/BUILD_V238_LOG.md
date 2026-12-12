# Corpus v238 build log — DEPTH tranche 235 (IV + SR/TE, VirtualPortGroup/ip)

Plan: `yang-learn/CORPUS_V238_PLAN.md` (commit 63686c75f,
committed BEFORE any v238 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v236 supplied IV/SR/TE depth over the 57
VirtualPortGroup interface-native GO classes and v237 their RS;
the 21 protocol-subtree GO classes were deferred. This tranche
supplies IV/SR/TE over the 18 ip-under-VirtualPortGroup GO
classes, RS deferred to v239. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v238.py` (adapted from gen_corpus_v236.py;
disclosed adaptations in CORPUS_V238_PLAN.md §3: scope
interface-native → ip subtree only (SCOPE_SUBTREE, v231 pattern),
NO_GO set replaced with the two VirtualPortGroup ip entries,
class-count assertions 57/30 → 18/12, part names
iv_vpg/srte_vpg → iv_vpgip/srte_vpgip, holdout IP
10.236.0.1 → 10.238.0.1, finalize base-file set extended
through v237, RS deferral v237 → v239, tranche 233 → 235,
coverage dir v236cov → v238cov, and residual provenance texts
corrected; no labels changed). The adapted generator was diffed
against gen_corpus_v236.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (derive_v238.py + derive_out.txt in
hidden_files/v238probe/): exactly 18 classes (18 range /
0 enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v236 probe's ip GO count. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,401 / dev 11,172 / holdouts 35,183; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v238 (generated FIRST)

Generator: `gen_corpus_v238.py holdout`. Reservations:
VirtualPortGroup name 24 only, holdout IP 10.238.0.1.

- generated **60**: IV 36 + SR 12 + TE 12
- yangson drops **0**
- prompt-overlap drops **0**
- final **60**: split held_out_v238
- independent verification `verify_v238_holdout.py`: **60
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v238.py`, `verify_v238_common.py`,
`verify_v238_holdout.py`, `verify_v238_iv.py` and
`verify_v238_srte.py` were written after the plan commit
63686c75f and are committed with this batch (same as
v20–v237 practice); no v238 generation preceded the plan commit.

## Batch 2 — IV (`iv_vpgip`)

Generator: `gen_corpus_v238.py iv_vpgip`. All 18 classes.

- generated **160**; yangson drops **0**
- prompt dedupes **0**
- final **160**: splits train 133 / dev 27; verdicts
  invalid 72 / valid 88
- independent verification `verify_v238_iv.py`: **160 checked,
  0 errors** (first run clean); holdout re-verified after the
  SR/TE train part landed (see batch 3)

## Batch 3 — SR/TE (`srte_vpgip`)

Generator: `gen_corpus_v238.py srte_vpgip`. The 12
eligible classes, 4 variants each.

- generated **96**; yangson drops **0**
- prompt dedupes **0**
- final **96**: SR 48 / TE 48; splits train 70 / dev 26
- independent verification `verify_v238_srte.py`: **96 checked,
  0 errors** (first run clean); holdout re-verified after the
  SR/TE train part landed: **60 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0**
- prompt dedupes: **0**
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v239; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +203 / dev +53; holdout-v238 60
- corpus total after v238: **train 186,604** / dev 11,225 /
  holdouts 35,243
- coverage (strict, v3_coverage.py): before v238 75,189 raw /
  39,775 normalized → after v238 additions **75,189 raw /
  39,775 normalized** (flat by design — every in-scope
  VirtualPortGroup/ip leaf was already evidenced by PM breadth;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v238_addendum.json`
- git freeze check: no v1–v237 corpus file modified by this
  build (all v238 work in new files; v235 added no files)
- Next frontier: RS profiles over the VirtualPortGroup/ip
  classes (v239 — 18 range leaves, below the standard 24-rule
  shape, so the small-supply pattern of v234 or a disclosed
  alternative), then the deferred VirtualPortGroup/ipv6 subtree
  (3 GO classes), the other remaining non-reserved single-level
  interface list types (ucse, Serial, vmi, LISP, Multilink, Vif,
  overlay and smaller types), cross-family compositions, or a
  planned companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
