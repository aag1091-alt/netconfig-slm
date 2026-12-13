# Corpus v248 build log — DEPTH tranche 245 (IV + SR/TE, vmi interface-native)

Plan: `yang-learn/CORPUS_V248_PLAN.md` (commit a3c725815,
committed BEFORE any v248 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v247 completed the Serial tree on the v246
probe map and named the next frontier: the other remaining
non-reserved single-level interface list types. This tranche
opens vmi — the largest of those (392 wide facts) — with its
interface-native subtrees only (6 GO classes), the v178 Dialer
pattern: the 103 ospfv3-subtree GO classes are deferred to their
own later tranche and RS profiles are deferred to v249. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v248.py` (adapted from gen_corpus_v246.py;
disclosed adaptations in CORPUS_V248_PLAN.md §3: scope
Serial/all-subtrees → vmi/interface-native subtrees, version
v246 → v248, NO_GO replaced with the 4 v248-probe vmi NO-GO
classes, DEFERRED_SUBTREES () → ("ospfv3", "isis", "ip", "ipv6"),
assertions 28/20 → 6/0, part names iv_serial/srte_serial →
iv_vmi/srte_vmi, string names 1/0/1..1/0/24 → integer names
1..24 with the `"name": 24` holdout marker, holdout IP
10.246.0.1 → 10.248.0.1, finalize base-file set extended through
v247, coverage dir v246cov → v248cov, tranche 243 → 245, RS
deferral v247 → v249, finalize blocker text updated for the
v248 probe (113 candidates, 109 GO / 4 NO-GO)). The adapted
generator was diffed against gen_corpus_v246.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/name changes above (the three
adapted verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-12
(derive_out.txt in hidden_files/v248probe/): exactly 6 classes
(6 range / 0 enumeration), 0 SR/TE-eligible, 0 PRE_EXCLUDED —
identical to plan §1. All files passed py_compile before any
generation. Two adaptation bring-up fixes, both in the
make_gen adaptation script before any record was written: an
overlapping _dummy_for comment replacement (merged into one
exact replacement) and a verifier holdout-token quoting fix
(`'"1/0/24"'` → `'"name": 24'`); no labels changed.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,393 / dev 11,554 / holdouts 36,173; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v248 (generated FIRST)

Generator: `gen_corpus_v248.py holdout`. Reservations: vmi
name 24 only, holdout IP 10.248.0.1.

- generated **12**: IV 12 (6 classes × 1 bad + 1 valid;
  SR/TE holdout scenarios 0 — no eligible class)
- yangson drops **0**; prompt-overlap drops **0**
- final **12**: split held_out_v248
- independent verification `verify_v248_holdout.py`: **12
  checked, 0 errors** (first run clean; re-verified after the
  train parts landed: 12 checked, 0 errors)

Note: `gen_corpus_v248.py`, `verify_v248_common.py`,
`verify_v248_holdout.py`, `verify_v248_iv.py` and
`verify_v248_srte.py` were written after the plan commit
a3c725815 and are committed with this batch (same as v20–v247
practice); no v248 generation preceded the plan commit.

## Batch 2 — IV (`iv_vmi`)

Generator: `gen_corpus_v248.py iv_vmi`. All 6 in-scope classes.

- generated **54**; yangson drops **0**; prompt dedupes **0**
- final **54**: splits train 27 / dev 27; verdicts
  invalid 24 / valid 30
- independent verification `verify_v248_iv.py`: **54 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_vmi`)

Generator: `gen_corpus_v248.py srte_vmi`. The 0 eligible
classes only — all 6 in-scope classes sit under a choice (the
backup/interface and uplink-extension/interface choices), so
no class is SR/TE-eligible and the batch is empty by
construction (the v178 precedent).

- generated **0**; final **0** (empty part file, produced so
  finalize's part set is complete)
- independent verification `verify_v248_srte.py`: no records
  found, 0 errors

Note: the empty `srte_vmi.jsonl` part file landed in the
batch-2 commit (ef9d7140c) because the parts directory was
committed whole; the batch-3 outcome is recorded here.

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v249; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +27 / dev +27; holdout-v248 12
- corpus total after v248: **train 189,420** / dev 11,581 /
  holdouts 36,185
- coverage (strict, v3_coverage.py): before v248 75,189 raw /
  39,775 normalized → after v248 additions **75,189 raw /
  39,775 normalized** (flat — every IV-evidenced leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV depth over 6 classes, reported
  as such.
- manifest: `corpus/manifest_v248_addendum.json`
- git freeze check: no v1–v247 corpus file modified by this
  build (all v248 work in new files)
- Next frontier: RS profiles over the 6 vmi native classes
  (v249), then the deferred vmi ospfv3 subtree (103 GO
  classes, 68 SR/TE-eligible) in its own IV/SR/TE + RS
  tranches; then LISP, Multilink, Vif, overlay and smaller
  types. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only;
  training held, $0 spend.
