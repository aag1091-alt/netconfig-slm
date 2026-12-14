# Corpus v280 build log — DEPTH tranche 277 (IV + SR/TE, Port-channel-subinterface, all subtrees) — COMPANION-STATE EXTENSION

Plan: `yang-learn/CORPUS_V280_PLAN.md` (commit 89eeecc60,
committed BEFORE any v280 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v279 completed the ATM-ACRsubinterface tree
and named the remaining frontier: cross-family compositions or
a planned companion-state methodology extension for the
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface ground. This tranche is that planned extension,
scoped to Port-channel-subinterface ONLY: every state carries,
under `interface`, the companion parent entry
`"Port-channel": [{"name": <parent int>}]` alongside the
subinterface container — exactly the shape the v235 diagnosis
validated (must_companion_test.json) against the cross-tree
must on the subinterface list key ("To create a Port-channel
subinterface, the Port-channel interface needs to be created
1st"). The v235 chain-only probe found 0 GO of 340 candidates;
this tranche's fresh companion probe (probe_v280.py in
hidden_files/v280probe/) found **285 GO / 55 NO-GO / 0
PRE_EXCLUDED** (238 range / 47 enumeration; 187 SR/TE-eligible
under the generator rule). L2LISP-subinterface /
MFR-subinterface stay blocked: their companion parents are
reserved holdout lists, so companion entries would write
reserved-list entries into train states. This tranche launches
NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v280.py` (adapted from
gen_corpus_v278.py; disclosed adaptations in
CORPUS_V280_PLAN.md §4: scope ATM-ACRsubinterface/ATM-ACR →
Port-channel-subinterface/Port-channel, version v278 → v280,
previous v277 → v279, part names iv_atmacrsub/srte_atmacrsub →
iv_pcsub/srte_pcsub, NO_GO replaced wholesale with the 55
NO-GO paths of the companion probe, context names
"1.1/1/1/1"/"2.1/1/1/1"/"3.1/1/1/1"/"9.9/9/9/9" →
"1.1"/"2.1"/"3.1"/"9.9", holdout IP 10.99.78.1 → 10.99.80.1,
tranche 275 → 277, RS deferral v279 → v281, class assertions
24/12 → 285/187, finalize base-file set extended through v279,
coverage dir v278cov → v280cov, finalize blocker text updated
for the companion-state extension, AND the one functional
change: build_state injects the companion parent entry into
every state). The adapted generator was diffed against
gen_corpus_v278.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope changes above, the NO_GO set, the assertions,
the finalize blocker text and the companion injection. The
class derivation was re-run pre-generation on 2026-12-14
(derive_v280.py in hidden_files/v280probe/): exactly 285
classes (238 range / 47 enumeration), 187 SR/TE-eligible,
0 PRE_EXCLUDED, identical to the probe GO set —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,995 / dev 12,718 / holdouts 39,067; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v280 (generated FIRST)

Generator: `gen_corpus_v280.py holdout`. Reservations: nested
Port-channel list name "9.9" only, holdout IP 10.99.80.1,
companion parent name 9.

- generated **944**: IV 570 / SR 187 / TE 187
- yangson drops **4** (SR/TE only): the isis isis-lan
  authentication-lan mode/options scenario (before:invalid —
  the v97-precedent class shape) and the ospfv3 process-id
  ipv6 multi-area-id-cost scenario (after:invalid — the
  v95-precedent leaf-omitted rejection); dropped, never
  relabeled, per method
- prompt-overlap drops **0**
- final **940**: IV 570 / SR 185 / TE 185, split held_out_v280
- independent verification `verify_v280_holdout.py`: **940
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v280.py`, `verify_v280_common.py`,
`verify_v280_holdout.py`, `verify_v280_iv.py` and
`verify_v280_srte.py` were written after the plan commit
89eeecc60 and are committed with this batch (same as
v20–v279 practice); no v280 generation preceded the plan
commit.

## Batch 2 — IV (`iv_pcsub`)

Generator: `gen_corpus_v280.py iv_pcsub`. All 285 classes.

- generated **2350**; yangson drops **0**; prompt dedupes **0**
- final **2350**: splits train 2324 / dev 26; verdicts
  valid 1304 / invalid 1046
- independent verification `verify_v280_iv.py`: **2350 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_pcsub`)

Generator: `gen_corpus_v280.py srte_pcsub`. The 187 eligible
classes only.

- generated **1496**; yangson drops **16**; prompt dedupes **4**
- final **1476**: SR 738 / TE 738; splits train 1450 / dev 26
- the 16 yangson drops are all 8 scenarios of the same two
  precedent classes already dropped in holdout batch 1 —
  isis isis-lan authentication-lan mode/options (class 94;
  before:invalid, the v97-precedent shape) and ospfv3
  process-id ipv6 multi-area-id-cost cost (class 211;
  after:invalid, the v95-precedent leaf-omitted shape);
  dropped, never relabeled
- the 4 dedupes are one variant scenario (SR+TE pair) each in
  port-settings auto-negotiation (class 259, add template) and
  switchport port-security aging type (class 269, unset
  template): a variant context repeats an earlier variant's
  old/new pair, the v278-disclosed dedupe shape
- independent verification `verify_v280_srte.py`: **1476
  checked, 0 errors** (first run clean)
- holdout overlap is re-gated by the SR/TE verifier's prior
  prompt set (holdout-v280 included): 0 overlaps

## Drops summary (whole build)

- yangson drops: **20** (holdout SR/TE 4, IV 0, SR/TE 16 — all
  on the two precedent classes named above)
- prompt dedupes: **4** (holdout 0, IV 0, SR/TE 4)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v281; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +3774 / dev +52; holdout-v280 940
- corpus total after v280: **train 201,769** (crosses 200k) /
  dev 12,770 / holdouts 40,007
- coverage (strict, v3_coverage.py accounting): before v280
  75,189 raw / 39,775 normalized → after v280 additions
  **75,194 raw / 39,780 normalized** (+5/+5 first-direct-evidence
  leaves — the companion parent leaf
  /native/interface/Port-channel/Port-channel/name among them;
  97.6% of the 77,026 goal). This tranche's main gain is
  IV/SR/TE depth over 285 classes, reported as such.
- manifest: `corpus/manifest_v280_addendum.json`
- git freeze check: no v1–v279 corpus file modified by this
  build (all v280 work in new files)
- MILESTONE: with v280 the Port-channel-subinterface tree has
  IV/SR/TE depth under the companion-state extension (285 GO
  classes, 187 SR/TE-eligible; the two precedent classes keep
  IV depth only for their SR/TE-rejected state shapes) — the
  twenty-ninth interface type with depth and the first built
  under the companion-state extension; PCS_PARENT_MUST is
  resolved for this type. Next frontier: RS profiles over the
  v280 range classes (v281), then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  otherwise unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
