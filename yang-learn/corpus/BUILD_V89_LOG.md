# Corpus v89 build log — DEPTH tranche 87 (RS, errdisable + pnp + system + mac + service-template + mac-address-table + username profiles)

Plan: `yang-learn/CORPUS_V89_PLAN.md` (commit 217580e6, committed
BEFORE any v89 generation). RS-only tranche over the v88
errdisable/pnp/system/mac/service-template/mac-address-table/
username ground: hand-authored deployment profiles P279–P284
train, P285/P286 holdout, each rule a declarative predicate over
one (or two) of the v88 range classes, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v88 GO supply carries 36 range classes, so the
24 train rules use 25 distinct leaves with no reuse anywhere in
train; within-profile leaf-disjointness holds in full.

Baseline: train 112,638 / dev 5,392 / holdouts 13,307; coverage
75,104 raw / 39,768 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v89 (2026-12-05)

Generator: `gen_corpus_v89.py holdout`. Profiles P285/P286 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v88 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v89_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v89_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v89.py`, `verify_v89_holdout.py`,
`verify_v89_rs.py` and `verify_v89_common.py` were written after
the plan commit 217580e6 and are committed with this batch (same
as v20–v88 practice); no v89 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS errdisable+pnp+system+mac+service-template+mac-address-table+username (2026-12-05)

Generator: `gen_corpus_v89.py rs_sys`. Profiles P279–P284
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 225 /
  not_allowed 135; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v89_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v89, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v87 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  errdisable+pnp+system+mac+service-template+mac-address-table+
  username depth was v88; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v89.py finalize` assembled the RS part (360) into
`train_v89_additions.jsonl` (**335**) and
`dev_v89_additions.jsonl` (**25**) and wrote
`manifest_v89_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v88 set +
v89 train/dev additions): **75,104 raw / 39,768 normalized**
(of 154,052 / 68,248 eligible; 75,104 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v88**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v88, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v89 (gated in-generator; independently verified by
verify_v89_holdout.py / verify_v89_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v88 coverage commit b7d9bdcb, only
the v89 plan, generator, verifiers and v89 files were created —
no v1–v88 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v89: **train 112,638 + 335 = 112,973**;
dev (incl. base) 5,392 + 25 = 5,417; holdouts 13,307 + 120
(v89) = 13,427.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, in the v84 plan §1 for the five snmp
pimstdmib period classes, in the v86 plan §1 for all 19
buffers candidates, and in the v88 plan §1 for the four mac
NO-GO classes and the two system mmode NO-GO classes),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v89 the errdisable, pnp, system, mac,
service-template, mac-address-table and username trees have
full IV/SR/TE/RS depth over the v88 probe map (RS over 25 of
the 36 range classes; the remaining 11 range classes and the
enumeration classes keep their v88 depth only). Next
frontiers: cross-family compositions, or further new
arbitrable ground (71 further GO classes in smaller subtrees
remain from the v88 §1 probe). The 20,220 interface facts at
the reserved lists stay holdout-only by design, as do the
2,300 non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v88).
