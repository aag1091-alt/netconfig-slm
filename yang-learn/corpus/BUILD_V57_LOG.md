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

## Drops summary (whole build)

- yangson drops: holdout SR/TE 2, IV 0, SR/TE 8 — all
  before-state invalids, dropped never relabeled
- prompt-collision dedupes: holdout 0, IV 0, SR/TE 88
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v58 (plan §5); PM breadth exhausted at v21, PV
  NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v57.py finalize` assembled the parts (IV 1,221 +
SR/TE 1,024) into `train_v57_additions.jsonl` (**2,185**) and
`dev_v57_additions.jsonl` (**60**) and wrote
`manifest_v57_addendum.json`. By family: train = IV 1,187 /
SR 499 / TE 499; dev = IV 34 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v56
set + v57 train/dev additions): **75,047 raw / 39,711
normalized** (of 154,052 / 68,248 eligible; 75,047 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v56**, exactly
as planned: every target leaf was already PM-evidenced.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v57 (gated in-generator; independently verified by
verify_v57_holdout.py / verify_v57_iv.py / verify_v57_srte.py,
all 0 errors). Git freeze check: since the v56 coverage commit
a855153, only the v57 plan, generator, verifiers and v57 files
were created — no v1–v56 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v57: **train 93,502 + 2,185 = 95,687**;
dev (incl. base) 4,127 + 60 = 4,187; holdouts 7,481 + 608
(v57) = 8,089.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v57 the
router-ospf rest-of-tree has IV/SR/TE depth over all 165
yangson-arbitrable classes probed in plan §1 (337 candidates,
172 NO-GO excluded at plan time). Next frontier: RS profiles
over the v57 range classes (v58), then cross-family
compositions or new arbitrable ground. The 20,220 interface
facts at the reserved lists stay holdout-only by design, as
do the 2,300 non-interface facts in the v5/v6 reserved hash
slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v56).
