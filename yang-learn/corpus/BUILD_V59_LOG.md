# Corpus v59 build log — DEPTH tranche 57 (IV + SR/TE, flow rest-of-tree)

Plan: `yang-learn/CORPUS_V59_PLAN.md` (commit 6b9364a, committed
BEFORE any v59 generation). IV + SR/TE only for `/native/flow`
rest-of-tree (Cisco-IOS-XE-flow: exporter / record / monitor /
file-export); RS deferred to v60 (the v57→v58 pattern). Method:
pyang facts only, yangson verdicts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 96,022 / dev 4,212 / holdouts 8,209; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

Probe (plan §1, run pre-generation 2026-12-04): 158 candidates
(the v53/v55/v57 §1 filter over `/native/flow/`), 619 yangson
instances → **158 GO / 0 NO-GO** — every candidate arbitrated
exactly as intended; the NO_GO set is empty. SR/TE-eligible 151;
IV-only 7 (choice/case in chain; 0 key-target classes). The flow
lists are name-keyed (train names EXP59A/B/C, holdout name
HOLD59EXP); the eight file-export/default classes have no list
ancestor, so their states carry no context dummy (plan §2,
disclosed; disjointness via disjoint value pools + the
zero-overlap gate).

## Batch 1 — Holdout-v59 (2026-12-04)

Generator: `gen_corpus_v59.py holdout`. IV + SR/TE from the
RES59 reservations only (plan §2): list name HOLD59EXP, disjoint
value pools.

- total **618**: instance_validity 316, state_reconstruction
  151, typed_edit 151
- yangson drops: IV 0; SR/TE 0
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v58 train/dev files, parts_v3–v58,
  holdout-v3–v58, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v59_holdout.py` (fresh code:
  split field, reservation — list name HOLD59EXP on every record
  whose class chain contains a list, waived for exactly the
  eight no-list file-export/default paths, train-marker
  exclusion, zero overlap vs all other files, yangson
  re-validation of every on-disk instance/before/after file,
  independent apply-check): **618 checked, 0 errors** (first run
  clean)

Note: `gen_corpus_v59.py`, `verify_v59_holdout.py`,
`verify_v59_iv.py`, `verify_v59_srte.py` and
`verify_v59_common.py` were written after the plan text and
committed with the plan commit 6b9364a (same as v20–v58
practice); no v59 generation preceded that commit.

## Batch 2 — IV flow rest-of-tree (2026-12-04)

Generator: `gen_corpus_v59.py iv_flow_rest`. The 158 plan §1
classes, two rounds (list name EXP59A / EXP59B).

- generated **1,382** records; yangson drops **0**; prompt
  dedupes **16** (the eight no-list file-export/default classes
  carry no context dummy, so their round-B bad-value prompts
  duplicate round A exactly and dedupe out — the plan §2
  no-list behaviour, reported not padded)
- final **1,366**: instance_validity 1,366 (invalid 595 /
  valid 771); splits train 1,339 / dev 27
- independent verification `verify_v59_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v59, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **1,366 checked, 0 errors** (first run clean; the
  first generation invocation was interrupted by a service
  restart before writing anything and was re-run — the part
  file did not exist at the restart check)

## Batch 3 — SR/TE flow rest-of-tree (2026-12-04)

Generator: `gen_corpus_v59.py srte_flow_rest`. Paired
state_reconstruction / typed_edit over the 151 plan §1 plain
classes (set/add/unset rotation, 4 variants each).

- generated **1,208** records; yangson drops **0**; prompt
  dedupes **18** (scenario prompts colliding across variants —
  the no-list file-export/default classes' variants share
  states, the v57 SR/TE pattern)
- final **1,190**: state_reconstruction 595, typed_edit 595;
  splits train 1,164 / dev 26
- independent verification `verify_v59_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v59 and the v59 IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **1,190 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: holdout 0, IV 0, SR/TE 0
- prompt-collision dedupes: holdout 0, IV 16, SR/TE 18 — all
  from the no-list file-export/default classes and cross-variant
  collisions, reported not padded
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v60 (plan §5); PM breadth exhausted at v21, PV
  NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v59.py finalize` assembled the parts (IV 1,366 +
SR/TE 1,190) into `train_v59_additions.jsonl` (**2,503**) and
`dev_v59_additions.jsonl` (**53**) and wrote
`manifest_v59_addendum.json`. By family: train = IV 1,339 /
SR 582 / TE 582; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v58
set + v59 train/dev additions): **75,056 raw / 39,720
normalized** (of 154,052 / 68,248 eligible; 75,056 raw =
97.4% of the 77,026-path 50% goal) — **+9/+9 vs v58**: nine
flow leaves first directly evidenced by IV/SR/TE records (the
v24/v28/v30 pattern — a depth tranche whose target leaves were
mostly, not entirely, PM-evidenced).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v59 (gated in-generator; independently verified by
verify_v59_holdout.py / verify_v59_iv.py / verify_v59_srte.py,
all 0 errors). Git freeze check: since the v58 coverage commit
aef91e9, only the v59 plan, generator, verifiers and v59 files
were created — no v1–v58 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v59: **train 96,022 + 2,503 = 98,525**;
dev (incl. base) 4,212 + 53 = 4,265; holdouts 8,209 + 618
(v59) = 8,827.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v59 the flow
rest-of-tree has IV/SR/TE depth over all 158 yangson-arbitrable
classes probed in plan §1 (158 candidates, 0 NO-GO excluded at
plan time — the first tranche with a fully-GO probe). Next
frontier: RS profiles over the v59 range classes (v60), then
cross-family compositions or new arbitrable ground. The
20,220 interface facts at the reserved lists stay holdout-only
by design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v58).
