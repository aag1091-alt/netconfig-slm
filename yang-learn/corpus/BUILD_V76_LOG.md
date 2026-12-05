# Corpus v76 build log — DEPTH tranche 74 (IV + SR/TE, cef + device-tracking + vlan trees)

Plan: `yang-learn/CORPUS_V76_PLAN.md` (commit 1203cace, committed
BEFORE any v76 generation). IV + SR/TE only for `/native/cef/`,
`/native/device-tracking/` and `/native/vlan/` (Cisco-IOS-XE-cef /
Cisco-IOS-XE-device-tracking / Cisco-IOS-XE-vlan, all in the scoped
library); RS deferred to v77. Probes: 63 candidates, 54 GO classes
(19 cef / 21 device-tracking / 14 vlan), 9 NO-GO excluded at plan
time (all under `/native/vlan/configuration-entry/`). Method:
pyang facts only, yangson verdicts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 107,452 / dev 4,887 / holdouts 11,625; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v76 (2026-12-04)

Generator: `gen_corpus_v76.py holdout`. IV + SR/TE from the plan §2
reservations only (HOLD76VC / pid 7600 / 10.98.0.1 + disjoint value
pools; 43 context-invariant classes waived per plan §2, the v72
pattern).

- total **191**: instance_validity 107, state_reconstruction 42,
  typed_edit 42
- yangson drops: IV 1 (node-mismatch — the
  `/native/vlan/filter/vlan-lists` bad case: yangson rejects the
  leaf-list value but its rejection detail does not name the
  expected node in the form validate4 requires), SR/TE 2 (one
  pair, apply-mismatch — the same leaf-list class: the transparent
  applier does not reproduce leaf-list edits). Both drops are the
  single leaf-list class in the GO supply; reported, never
  relabeled, no state enriched to rescue the class
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v75 train/dev files, parts_v3–v75,
  holdout-v3–v75, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v76_holdout.py` (fresh code:
  split field, reservation — HOLD76VC tokens where the class is
  not context-invariant, zero overlap vs all other files, every
  verdict re-evaluated against the on-disk instance files):
  **191 checked, 0 errors** (first run clean)

Note: `gen_corpus_v76.py`, `verify_v76_holdout.py`,
`verify_v76_iv.py`, `verify_v76_srte.py` and
`verify_v76_common.py` were written after the plan commit 1203cace
and are committed with this batch (same as v20–v75 practice); no
v76 generation preceded the plan commit.

## Batch 2 — IV cef+device-tracking+vlan (2026-12-04)

Generator: `gen_corpus_v76.py iv_vdtc`. All 54 GO classes, matched
train-context cases (range: both boundary bads + valids split
across two contexts; enumeration: bad + all members).

- generated **445** records; yangson drops **4** (all
  node-mismatch, all the `/native/vlan/filter/vlan-lists`
  leaf-list bad cases — same shape as the holdout drop, reported
  never relabeled)
- prompt dedupes **84** — for the 43 context-invariant classes the
  two train contexts build identical states, so the duplicated
  bad-value cases collapse under dedupe (counted, not padded)
- final **357**: instance_validity 357 (invalid 116 / valid 241);
  splits train 325 / dev 32
- independent verification `verify_v76_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v76, no holdout marker, every
  verdict re-evaluated against the on-disk instance files):
  **357 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE cef+device-tracking+vlan (2026-12-04)

Generator: `gen_corpus_v76.py srte_vdtc`. Paired
state_reconstruction / typed_edit over the 43 eligible classes,
op rotation set/add/unset by class index, 4 variants each.

- generated **344** records; yangson drops **8** (all
  apply-mismatch, all four scenario pairs of the
  `/native/vlan/filter/vlan-lists` leaf-list class — the
  transparent applier does not reproduce leaf-list edits; same
  disclosed shape as the holdout pair drop, never relabeled)
- prompt dedupes **24** (variant collisions on context-invariant
  classes with small value pools, incl. the single-member
  pref-limit enumerations — counted, not padded)
- final **312**: state_reconstruction 156 / typed_edit 156;
  splits train 286 / dev 26
- independent verification `verify_v76_srte.py` (fresh code: zero
  overlap vs prior files, holdout-v76 and the IV part, no holdout
  marker, yangson validity of every before/after file,
  independent apply-check): **312 checked, 0 errors** (first run
  clean); holdout re-verified after both train parts landed in
  the finalize cross-check below
