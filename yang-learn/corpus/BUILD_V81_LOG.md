# Corpus v81 build log — DEPTH tranche 79 (RS, radius-server + ldap + access-session profiles)

Plan: `yang-learn/CORPUS_V81_PLAN.md` (commit e28226fa, committed
BEFORE any v81 generation). RS only for the v80 radius-server /
ldap / access-session ground: authored profiles P247–P252 train,
P253/P254 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 109,648 / dev 5,106 / holdouts 12,339; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v81 (2026-12-05)

Generator: `gen_corpus_v81.py holdout`. RS profiles P253/P254 only
(plan §2 reservations; holdout profiles re-predicate 9 train leaves
with different predicates/thresholds — the v23 precedent, disclosed
in plan §1 because the 24-leaf supply exactly fills the train
slots).

- total **120**: revised_schema 120 (P253 60 / P254 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v80 train/dev files, parts_v3–v80,
  holdout-v3–v80, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v81_holdout.py` (fresh code:
  split field, reservation — P253/P254 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v81.py`, `verify_v81_holdout.py`,
`verify_v81_rs.py` and `verify_v81_common.py` were written after
the plan commit e28226fa and are committed with this batch (same
as v20–v80 practice); no v81 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS radius-server+ldap+access-session (2026-12-05)

Generator: `gen_corpus_v81.py rs_rla`. Authored profiles
P247–P252 (plan §2), each rule a declarative predicate over one
v80-ground range leaf; all 24 train rules are globally
leaf-disjoint and cover every v80 range leaf exactly once.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 234 / not_allowed
  126); splits train 335 / dev 25 (exactly the plan's quota-24
  prediction)
- independent verification `verify_v81_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v81, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean); holdout re-verified after the train part
  landed: 120 checked, 0 errors

## Drops summary (whole build)

- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — IV/SR/TE
  for these trees landed in v80; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v81.py finalize` assembled the RS part (360) into
`train_v81_additions.jsonl` (**335**) and
`dev_v81_additions.jsonl` (**25**) and wrote
`manifest_v81_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v80 set +
v81 train/dev additions): **75,096 raw / 39,760 normalized**
(of 154,052 / 68,248 eligible; 75,096 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v80**, the usual RS pattern:
every RS rule-target leaf was already evidenced by v80.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v81 (gated in-generator; independently verified by
verify_v81_holdout.py / verify_v81_rs.py, all 0 errors; holdout
re-verified after the train parts landed: 120 checked, 0 errors).
Git freeze check: since the v80 coverage commit d643a60b, only
the v81 plan, generator, verifiers and v81 files were created —
no v1–v80 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v81: **train 109,648 + 335 = 109,983**;
dev (incl. base) 5,106 + 25 = 5,131; holdouts 12,339 + 120
(v81) = 12,459.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, and in the v80 plan §1 for the three
direct radius-server leaves), VRF_DEF_MUST, NO_RENDERER for PV
on the new families.
MILESTONE: with v81 the radius-server, ldap and access-session
trees have full IV/SR/TE/RS depth over all 33 yangson-arbitrable
classes probed in v80 §1 (RS over all 24 range classes; the 9
enumeration classes keep IV/SR/TE depth only). Next frontiers:
cross-family compositions, or further new arbitrable ground
(the probed-but-unbuilt clock tree — 14 GO — and the remaining
v78 §1 inventory supply, ~187 further GO classes). The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v80).
