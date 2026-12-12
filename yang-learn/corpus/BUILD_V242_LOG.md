# Corpus v242 build log — DEPTH tranche 239 (IV + SR/TE, ucse interface-native subtrees)

Plan: `yang-learn/CORPUS_V242_PLAN.md` (commit c4e407d3e,
committed BEFORE any v242 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v241 completed the VirtualPortGroup tree on
the v236 probe map, and the inventory check for this tranche
found further single-level non-reserved interface list types
with no depth tranches yet. This tranche opens the eighteenth
interface type — **ucse**, the largest remaining non-reserved
single-level list type (921 wide facts; key a string-pattern
`name`) — following the v236 pattern with the v93 string-name
contexts: interface-native subtrees only (68 GO classes of the
fresh v242 probe), the 3 protocol-subtree GO classes (ipv6 3)
deferred to their own later tranche, RS deferred to v243. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v242.py` (adapted from gen_corpus_v236.py;
disclosed adaptations in CORPUS_V242_PLAN.md §3: scope
VirtualPortGroup → ucse, NO_GO replaced with the 11 v242-probe
ucse NO-GO classes, assertions 57/30 → 68/37, part names
iv_vpg/srte_vpg → iv_ucse/srte_ucse, reservations integer names
→ string names 1/0/1 / 1/0/2 / 1/0/3 / 1/0/24 (v93 pattern),
holdout IP 10.236.0.1 → 10.242.0.1, finalize base-file set
extended through v241, probe references v236 → v242, RS
deferral v237 → v243, tranche 233 → 239, coverage dir
v236cov → v242cov). The adapted generator was diffed against
gen_corpus_v236.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/reservation changes above (the four adapted
verifiers diffed identically clean); one adaptation bug was
caught and fixed pre-generation — the global version replace
had rewritten the new finalize base loop to range(242, 242),
restored to range(236, 242) before any batch ran (the loop is
exercised only by finalize). The class derivation was re-run
pre-generation on 2026-12-12 by the fresh probe
(probe_v242.py + probe_out.txt + probe_v242_result.json in
hidden_files/v242probe/): 82 candidates, 71 GO / 11 NO-GO,
exactly 68 interface-native GO classes (47 range / 21
enumeration), 37 SR/TE-eligible under the generator rule. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 187,274 / dev 11,322 / holdouts 35,495; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v242 (generated FIRST)

Generator: `gen_corpus_v242.py holdout`. Reservations:
interface name 1/0/24 only, holdout IP 10.242.0.1.

- generated **210**: IV 136 / SR 37 / TE 37
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **210**: split held_out_v242
- independent verification `verify_v242_holdout.py`: **210
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v242.py`, `verify_v242_common.py`,
`verify_v242_holdout.py`, `verify_v242_iv.py` and
`verify_v242_srte.py` were written after the plan commit
c4e407d3e and are committed with this batch (same as v93–v241
practice); no v242 generation preceded the plan commit.

## Batch 2 — IV (`iv_ucse`)

Generator: `gen_corpus_v242.py iv_ucse`. All 68 classes.

- generated **531**; yangson drops **0**; prompt dedupes **0**
- final **531**: splits train 500 / dev 31; verdicts
  invalid 230 / valid 301
- independent verification `verify_v242_iv.py`: **531 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV train part landed: **210 checked, 0 errors**

## Batch 3 — SR/TE (`srte_ucse`)

Generator: `gen_corpus_v242.py srte_ucse`. The 37 eligible classes.

- generated **296**; yangson drops **0**; prompt dedupes **4**
- final **292**: SR 146 / TE 146; splits train 266 / dev 26
- independent verification `verify_v242_srte.py`: **292 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **4** (all in SR/TE; IV 0, holdout 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v243; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +766 / dev +57; holdout-v242 210
- corpus total after v242: **train 188,040** / dev 11,379 /
  holdouts 35,705
- coverage (strict, v3_coverage.py): before v242 75,189 raw /
  39,775 normalized → after v242 additions **75,189 raw /
  39,775 normalized** (flat — every in-scope ucse leaf was
  already evidenced by the v5–v21 PM breadth and earlier depth;
  97.6% of the 77,026 goal). This tranche's gain is IV/SR/TE
  depth over 68 classes, reported as such.
- manifest: `corpus/manifest_v242_addendum.json`
- git freeze check: no v1–v241 corpus file modified by this
  build (all v242 work in new files)
- MILESTONE: with v242 the ucse interface-native subtrees have
  IV/SR/TE depth over the v242 probe map — ucse is the
  eighteenth interface type opened. Next frontier: RS profiles
  over the ucse native classes (v243), then the deferred
  ucse/ipv6 subtree (3 GO classes), the other remaining
  non-reserved single-level interface list types (Serial, vmi,
  LISP, Multilink, Vif, overlay and smaller types),
  cross-family compositions, or a planned companion-state
  extension for the v235 Port-channel-subinterface ground.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only;
  training held, $0 spend.
