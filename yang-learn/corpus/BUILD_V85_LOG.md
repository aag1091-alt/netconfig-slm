# Corpus v85 build log — DEPTH tranche 83 (RS, snmp + login + identity + user-name profiles)

Plan: `yang-learn/CORPUS_V85_PLAN.md` (commit 441338bf, committed
BEFORE any v85 generation). RS-only tranche over the v84
snmp/login/identity/user-name ground: hand-authored deployment
profiles P263–P268 train, P269/P270 holdout, each rule a
declarative predicate over one (or two) of the v84 range classes,
15 questions per rule, verdicts computed by the in-generator
predicate and re-evaluated independently by fresh checker code.
Method: pyang facts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training. Supply
disclosure (plan §0/§1): the v84 GO supply carries 37 range
classes, so the 24 train rules use 25 distinct leaves with no
reuse anywhere in train; within-profile leaf-disjointness holds
in full.

Baseline: train 111,003 / dev 5,232 / holdouts 12,777; coverage
75,098 raw / 39,762 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v85 (2026-12-05)

Generator: `gen_corpus_v85.py holdout`. Profiles P269/P270 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v84 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v85_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v85_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v85.py`, `verify_v85_holdout.py`,
`verify_v85_rs.py` and `verify_v85_common.py` were written after
the plan commit 441338bf and are committed with this batch (same
as v20–v84 practice); no v85 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS snmp+login+identity+user-name (2026-12-05)

Generator: `gen_corpus_v85.py rs_sliu`. Profiles P263–P268
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 229 /
  not_allowed 131; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v85_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v85, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v83 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  snmp+login+identity+user-name depth was v84; PM breadth
  exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v85.py finalize` assembled the RS part (360) into
`train_v85_additions.jsonl` (**335**) and
`dev_v85_additions.jsonl` (**25**) and wrote
`manifest_v85_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v84 set +
v85 train/dev additions): **75,098 raw / 39,762 normalized**
(of 154,052 / 68,248 eligible; 75,098 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v84**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v84, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v85 (gated in-generator; independently verified by
verify_v85_holdout.py / verify_v85_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v84 coverage commit a5dda886, only
the v85 plan, generator, verifiers and v85 files were created —
no v1–v84 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v85: **train 111,003 + 335 = 111,338**;
dev (incl. base) 5,232 + 25 = 5,257; holdouts 12,777 + 120
(v85) = 12,897.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, and in the v84 plan §1 for the five snmp
pimstdmib period classes), VRF_DEF_MUST, NO_RENDERER for PV on
the new families.
MILESTONE: with v85 the snmp, login, identity and user-name
trees have full IV/SR/TE/RS depth over the v84 probe map (RS
over 25 of the 37 range classes; the remaining 12 range classes
and the 9 enumeration classes keep their v84 depth only). Next
frontiers: cross-family compositions, or further new arbitrable
ground (the rest of the v78 §1 inventory supply). The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v84).
