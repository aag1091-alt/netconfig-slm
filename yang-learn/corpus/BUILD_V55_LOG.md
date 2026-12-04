# Corpus v55 build log — DEPTH tranche 53 (IV + SR/TE, OSPFv3 rest-of-tree)

Plan: `yang-learn/CORPUS_V55_PLAN.md` (commit 68e961c, committed
BEFORE any v55 generation). IV + SR/TE depth over the 222
yangson-arbitrable classes of `/native/router/ospfv3` beyond the
four v5 classes (589 candidates probed pre-generation; 367 NO-GO
excluded at plan time). Method: pyang facts only, yangson
verdicts only, generic chain-driven builder (module-qualification
rule), fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 89,983 / dev 4,049 / holdouts 6,517; coverage
75,034 raw / 39,698 normalized (97.4% of the 77,026 goal).

Pre-generation probes (plan §1, 2026-12-04): OSPFv3 rest-of-tree
589 candidates → 222 GO (200 SR/TE-eligible, 22 IV-only), 367
NO-GO (all valid-state rejections: 259 SemanticError, 60
SchemaError, 36 RawMemberError, 12 RawTypeError). Also probed:
router-ospf rest-of-tree 166 GO / 172 NO-GO (future frontier);
ip/arp 0/9 and ip/sla 0/774 GO (RawMemberError at
Cisco-IOS-XE-ip:ip — module absent from the scoped library);
EIGRP / NHRP not probed for instances at all — no module in the
scoped library (the B1 situation).

## Batch 1 — Holdout-v55 (2026-12-04)

Generator: `gen_corpus_v55.py holdout`. IV + SR/TE from reserved
material only (plan §2): NEW holdout context process id 5500,
area-id dummy 10.97.0.1, per-class holdout value pools disjoint
from the train pools.

- total **844**: instance_validity 444, state_reconstruction
  200, typed_edit 200
- yangson drops: 0 (IV 0, SR/TE 0); prompt-overlap dedupes:
  0 — zero-overlap gate inside the generator (against all
  v1–v54 train/dev files, parts_v3–v54, holdout-v3–v54,
  held_out_v3, bench v1) passed before writing
- independent verification: `verify_v55_holdout.py` (fresh
  code: split field, reservation — process id 5500 on every
  record, train-marker exclusion, zero overlap vs all other
  files, yangson re-validation of every on-disk instance /
  before / after file, independent apply-check): **844 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v55.py`, `verify_v55_holdout.py`,
`verify_v55_iv.py`, `verify_v55_srte.py` and
`verify_v55_common.py` were written after the plan commit
68e961c and are committed with this batch (same as v20–v54);
no v55 generation preceded the plan commit.

## Batch 2 — IV OSPFv3 rest-of-tree (2026-12-04)

Generator: `gen_corpus_v55.py iv_ospfv3_rest`. All 222 §1
classes, two rounds over the train domains (round A process
id 1: boundary bads + first valids; round B process id 2: the
same bads + remaining valids, so prompts stay distinct).

- generated **1,729** records; yangson drops **0**; prompt
  dedupes **0**
- final **1,729**: instance_validity 1,729 (invalid 780 /
  valid 949 — exactly the class arithmetic: 168 range classes
  × 4 bads + 54 enumeration classes × 2 bads = 780); splits
  train 1,702 / dev 27
- independent verification `verify_v55_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v55, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **1,729 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE OSPFv3 rest-of-tree (2026-12-04)

Generator: `gen_corpus_v55.py srte_ospfv3_rest`. Paired
state_reconstruction / typed_edit records over the 200 SR/TE-
eligible §1 classes (set / add / unset rotation by class index,
4 variants per class, v53 pattern; the 22 key-target /
choice-case classes are IV-only here).

- generated **1,600** records (200 classes × 4 variants × 2;
  record ids run to V55-TE-1600); yangson drops + prompt
  dedupes **92 combined** (the generating hourly run ended
  after writing the part file but before its per-stage report
  was logged, so the drop/dedupe split is not recoverable; the
  kept set below is what was independently verified — no
  records were regenerated)
- final **1,508**: state_reconstruction 754, typed_edit 754;
  splits train 1,482 / dev 26
- independent verification `verify_v55_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v55 and the v55 IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **1,508 checked, 0 errors** (run 2026-12-04 by the next hourly
  self-check, in the project venv)
