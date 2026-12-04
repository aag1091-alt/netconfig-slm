# Corpus v57 build log — DEPTH tranche 55 (IV + SR/TE, router OSPF rest-of-tree)

Plan: `yang-learn/CORPUS_V57_PLAN.md` (commit 76856b5, committed
BEFORE any v57 generation). IV + SR/TE only for
`/native/router/router-ospf` rest-of-tree (Cisco-IOS-XE-ospf);
RS deferred to v58 (the v55→v56 pattern). Method: pyang facts
only, yangson verdicts only, fresh reserved holdout first with
zero overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 93,502 / dev 4,127 / holdouts 7,481; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

Probe (plan §1, run pre-generation 2026-12-04): 337 candidates
(the v55 §1 filter, minus the one v4-used class
area/default-cost), 1,228 yangson instances → **165 GO / 172
NO-GO** (NO-GO first-failure: 148 SemanticError, 12
RawTypeError, 12 RawMemberError; the whole process-id-vrf
subtree fails on its mutual-exclusion must). SR/TE-eligible
140; IV-only 25 (18 key-target, 7 choice/case). Reconciles
exactly with the v55 §1 side probe (338 candidates incl. the
v4-used class → 166 GO / 141 eligible).

## Batch 1 — Holdout-v57 (2026-12-04)

Generator: `gen_corpus_v57.py holdout`. IV + SR/TE from the
RES57 reservations only (plan §2): process id 5700, area-id
10.98.0.1, disjoint value pools.

- total **608**: instance_validity 330, state_reconstruction
  139, typed_edit 139
- yangson drops: IV 0; SR/TE 2 (one pair, V57-HSR-003 /
  V57-HTE-004, before-state invalid — dropped, never relabeled)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v56 train/dev files, parts_v3–v56,
  holdout-v3–v56, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v57_holdout.py` (fresh code:
  split field, reservation — process id 5700 on every record,
  train-marker exclusion, zero overlap vs all other files,
  yangson re-validation of every on-disk instance/before/after
  file, independent apply-check): **608 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v57.py`, `verify_v57_holdout.py`,
`verify_v57_iv.py`, `verify_v57_srte.py` and
`verify_v57_common.py` were written after the plan text and
committed with the plan commit 76856b5 (same as v20–v56
practice); no v57 generation preceded that commit.

## Batch 2 — IV router-OSPF rest-of-tree (2026-12-04)

Generator: `gen_corpus_v57.py iv_router_ospf_rest`. The 165
plan §1 classes, two rounds (process id 1 / 2).

- generated **1,221** records; yangson drops **0**; prompt
  dedupes **0**
- final **1,221**: instance_validity 1,221 (invalid 558 /
  valid 663); splits train 1,187 / dev 34
- independent verification `verify_v57_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v57, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **1,221 checked, 0 errors** (first run clean; the
  first invocation was interrupted by a service restart and
  re-run — the checker is read-only)

## Batch 3 — SR/TE router-OSPF rest-of-tree (2026-12-04)

Generator: `gen_corpus_v57.py srte_router_ospf_rest`. Paired
state_reconstruction / typed_edit over the 140 plan §1 plain
classes (set/add/unset rotation, 4 variants each).

- generated **1,120** records; yangson drops **8** (4 pairs,
  before-state invalid — one class's scenarios, dropped never
  relabeled); prompt dedupes **88** (scenario prompts colliding
  across variants/classes, the v55 SR/TE pattern)
- final **1,024**: state_reconstruction 512, typed_edit 512;
  splits train 998 / dev 26
- independent verification `verify_v57_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v57 and the v57 IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **1,024 checked, 0 errors** (first run clean)
