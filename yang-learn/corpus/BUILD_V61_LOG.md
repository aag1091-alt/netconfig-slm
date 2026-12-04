# Corpus v61 build log — DEPTH tranche 59 (IV + SR/TE, parameter-map tree)

Plan: `yang-learn/CORPUS_V61_PLAN.md` (commit 2771db6, committed
BEFORE any v61 generation). IV + SR/TE only for
`/native/parameter-map` (Cisco-IOS-XE-policy parameter maps);
RS deferred to v62 (the v59→v60 pattern). Method: pyang facts
only, yangson verdicts only, fresh reserved holdout first with
zero overlap, independent verification per batch, plan committed
before generating, direct-to-main commits, no Co-Authored-By
trailer, $0 spend, no training.

Baseline: train 98,860 / dev 4,290 / holdouts 8,947; coverage
75,056 raw / 39,720 normalized (97.4% of the 77,026 goal).

Probe (plan §1, pre-generation, 2026-12-04): 1,894 yangson
instances over 513 candidates in six subtrees — parameter-map
101 candidates → 88 GO / 13 NO-GO; the other five subtrees
(l2vpn 120/136 GO, mpls 106/114, segment-routing 76/77, cts
32/42, object-group 43/43) were probed in the same session and
left unbuilt as named future frontiers.

## Batch 1 — Holdout-v61 (2026-12-04)

Generator: `gen_corpus_v61.py holdout`. IV + SR/TE from the
plan §2 reservations only (name HOLD61MAP, pid 6100, ip
10.98.0.1, disjoint holdout value pools).

- total **328**: instance_validity 176, state_reconstruction 76,
  typed_edit 76
- yangson drops: IV 0, SR/TE 0 — every probed-GO class arbitrated
  as intended in generation as in the probe
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v60 train/dev files, parts_v3–v60,
  holdout-v3–v60, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v61_holdout.py` (fresh code:
  split field, reservation — HOLD61MAP name on every
  list-bearing record, the 35 no-list-ancestor classes waived per
  plan §2, zero overlap vs all other files, yangson
  re-validation of every instance file, independent apply-check
  for SR/TE): **328 checked, 0 errors** (the first invocation was
  killed by a service restart before printing; the re-run was
  clean — data untouched)

Note: `gen_corpus_v61.py`, `verify_v61_holdout.py`,
`verify_v61_iv.py`, `verify_v61_srte.py` and
`verify_v61_common.py` were written after the plan commit
2771db6 and are committed with this batch (same as v20–v60
practice); no v61 generation preceded the plan commit.
