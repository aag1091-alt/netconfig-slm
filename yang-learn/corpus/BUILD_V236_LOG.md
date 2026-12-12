# Corpus v236 build log — DEPTH tranche 233 (IV + SR/TE, VirtualPortGroup interface-native subtrees)

Plan: `yang-learn/CORPUS_V236_PLAN.md` (commit d49951e3c,
committed BEFORE any v236 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v235 was probe-stopped on
Port-channel-subinterface (PCS_PARENT_MUST), and the inventory
check for this tranche found further single-level non-reserved
interface list types with no depth tranches yet. This tranche
opens the seventeenth interface type — **VirtualPortGroup**, the
largest remaining non-reserved single-level list type (1,019
wide facts; key uint16 0..31) — following the v226 pattern:
interface-native subtrees only (57 GO classes of the fresh v236
probe), the 21 protocol-subtree GO classes (ip 18, ipv6 3)
deferred to their own later tranches, RS deferred to v237. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v236.py` (adapted from gen_corpus_v226.py;
disclosed adaptations in CORPUS_V236_PLAN.md §3: scope
Loopback → VirtualPortGroup interface-native subtrees, NO_GO set
replaced with the 13 v236-probe VirtualPortGroup NO-GO classes,
class-count assertions 15/8 → 57/30, part names
iv_loopback/srte_loopback → iv_vpg/srte_vpg, holdout IP
10.226.0.1 → 10.236.0.1, finalize base-file set extended
through v234 (v235 added no files), probe references
v226 → v236, RS deferral v227 → v237, tranche 223 → 233,
key-type texts updated to VirtualPortGroup's uint16 0..31, and
the two stale probe-date/candidate-count strings in the
finalize blocker text corrected by hand (2026-12-12, 91
candidates) before any generation; no labels changed). The
adapted generator was diffed against gen_corpus_v226.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-12
(derive_v236.py + derive_out.txt in hidden_files/v236probe/):
exactly 57 classes (39 range / 18 enumeration), 30
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v236 probe's
interface-native GO count. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 185,437 / dev 11,094 / holdouts 34,889; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v236 (generated FIRST)

Generator: `gen_corpus_v236.py holdout`. Reservations:
VirtualPortGroup name 24 only, holdout IP 10.236.0.1.

- generated **174**: IV 114 + SR 30 + TE 30
- yangson drops **0**
- prompt-overlap drops **0**
- final **174**: split held_out_v236
- independent verification `verify_v236_holdout.py`: **174
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v236.py`, `verify_v236_common.py`,
`verify_v236_holdout.py`, `verify_v236_iv.py` and
`verify_v236_srte.py` were written after the plan commit
d49951e3c and are committed with this batch (same as v20–v234
practice); no v236 generation preceded the plan commit.

## Batch 2 — IV (`iv_vpg`)

Generator: `gen_corpus_v236.py iv_vpg`. All 57 classes.

- generated **446**; yangson drops **0**
- prompt dedupes **0**
- final **446**: splits train 419 / dev 27; verdicts
  invalid 192 / valid 254
- independent verification `verify_v236_iv.py`: **446 checked,
  0 errors** (first run clean); holdout re-verified after the
  SR/TE train part landed: **174 checked, 0 errors**

## Batch 3 — SR/TE (`srte_vpg`)

Generator: `gen_corpus_v236.py srte_vpg`. The 30
eligible classes, 4 variants each.

- generated **240**; yangson drops **0**
- prompt dedupes **4** — 2 scenario pairs: the
  port-settings/auto-negotiation add variant and the lacp/rate
  unset variant (group accounting: every other eligible class
  retains all 4 variants)
- final **236**: SR 118 / TE 118; splits train 210 / dev 26
- independent verification `verify_v236_srte.py`: **236
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0**
- prompt dedupes: **4** (SR/TE, 2 scenario pairs above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v237; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +629 / dev +53; holdout-v236 174
- corpus total after v236: **train 186,066** / dev 11,147 /
  holdouts 35,063
- coverage (strict, v3_coverage.py): before v236 75,189 raw /
  39,775 normalized → after v236 additions **75,189 raw /
  39,775 normalized** (flat by design — every in-scope
  VirtualPortGroup leaf was already evidenced by PM breadth;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v236_addendum.json`
- git freeze check: no v1–v234 corpus file modified by this
  build (all v236 work in new files; v235 added no files)
- Next frontier: RS profiles over the VirtualPortGroup native
  classes (v237), then the deferred VirtualPortGroup protocol
  subtrees (ip first, then ipv6), the other remaining
  non-reserved single-level interface list types (ucse, Serial,
  vmi, LISP, Multilink, Vif, overlay and smaller types),
  cross-family compositions, or a planned companion-state
  extension for the v235 Port-channel-subinterface ground.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only; training
  held, $0 spend.
