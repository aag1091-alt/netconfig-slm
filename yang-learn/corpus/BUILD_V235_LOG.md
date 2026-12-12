# Corpus v235 build log — DEPTH tranche 232 (IV + SR/TE, /native/interface/Port-channel-subinterface) — PROBE-STOPPED, NO GENERATION

Plan: `yang-learn/CORPUS_V235_PLAN.md` (committed with this log;
the probe ran BEFORE any generation, and the probe result stopped
the tranche, so plan and log land together — the v92
probe-stopped precedent). Built 2026-12-11 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v234 completed the Loopback map and named the next
frontier: Port-channel-subinterface, deferred since v216 for its
nested two-level list shape. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 185,437 / dev 11,094 / holdouts 34,889; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Step 1 — reservation check (PASSED)

Port-channel-subinterface is NOT in NO_TRAIN_LISTS21
(gen_corpus_v21.py, re-verified on disk 2026-12-11 — the full
29-list set is recorded in CORPUS_V235_PLAN.md). No reserved pool
was touched; reserved pools stay holdout-only (hard rule).

## Step 2 — yangson arbitration probe (hidden_files/v235probe/)

Probe: `probe_v235.py` (the v226 probe adapted only by list-type
name, version references, output directory). Schema shape from
pyang wide facts: `Port-channel-subinterface` is a container; the
nested list `Port-channel` inside it is keyed by `name`, string
pattern `[1-9][0-9]*\.[1-9][0-9]*`. The generic chain builder DID
construct the nested two-level states (instances on disk in
hidden_files/v235probe/inst/) — construction is not the failure.

- Run 1 (probe_out.txt, context name "1/0/1"): 340 candidates,
  0 PRE_EXCLUDED, 680 instances — **GO 0 / NO-GO 340**.
- Run 2 (probe_out2.txt, context name corrected to "1.1" to fit
  the key pattern — the v226-precedent context-key fix): identical
  result — **GO 0 / NO-GO 340**; yangson drops 669/680 (verdict
  340, node-mismatch 310, class 19).

Diagnosis (DIAGNOSIS.md in hidden_files/v235probe/): standalone
yangson validation of a valid probe instance returns
SemanticError at the subinterface list key leaf `name`:
must-violation — "To create a Port-channel subinterface, the
Port-channel interface needs to be created 1st; vice versa for
delete." The must is cross-tree (it references the sibling parent
list /native/interface/Port-channel), and chain-only states never
contain that sibling, so every instance fails on the key before
the target leaf is arbitrated. Confirmed exactly: the same
instance plus a companion parent entry
/interface/Port-channel/Port-channel[name=1]
(must_companion_test.json) validates **Valid**.

## Outcome — generation STOPPED, per the stop rule and precedent

0 GO classes under the established chain-only method. The blocker
is the VRF_DEF_MUST class (cross-tree must requiring an extra
subtree), recorded as **PCS_PARENT_MUST** in CORPUS_V235_PLAN.md
§3. No generator was written, no holdout reserved, no records
generated/dropped/relabeled, no corpus file created or modified,
no manifest addendum (no additions), no coverage change, scoped
yangson library UNMODIFIED. Companion-state construction is a
methodology extension for a deliberate future tranche, not an
hourly-run improvisation.

## Finalize (probe-stopped)

- additions: train +0 / dev +0; holdout-v235: none
- corpus total after v235: **train 185,437** / dev 11,094 /
  holdouts 34,889 (unchanged)
- coverage (strict, v3_coverage.py): **75,189 raw / 39,775
  normalized** before and after (97.6% of the 77,026 goal) —
  unchanged; no coverage-dashboard refresh (no additions, the
  v92 probe-stopped precedent)
- git freeze check: no v1–v234 corpus file modified by this build
  (only CORPUS_V235_PLAN.md and this log are new)
- Next frontier: cross-family compositions, a planned
  companion-state methodology extension for the
  Port-channel-subinterface ground (340 candidate classes), or
  the held B1 library extension. Blockers: B1, VRF_DEF_MUST,
  NO_RENDERER, and new PCS_PARENT_MUST; reserved pools stay
  holdout-only; training held, $0 spend.
