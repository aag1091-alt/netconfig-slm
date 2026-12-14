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
