# Corpus v79 build log — DEPTH tranche 77 (RS, domain + hw-module + redundancy profiles)

Plan: `yang-learn/CORPUS_V79_PLAN.md` (commit 4a2f9437, committed
BEFORE any v79 generation). RS only for the v78 domain /
hw-module / redundancy ground: authored profiles P239–P244 train,
P245/P246 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 108,883 / dev 5,028 / holdouts 12,089; coverage
75,092 raw / 39,756 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v79 (2026-12-05)

Generator: `gen_corpus_v79.py holdout`. RS profiles P245/P246 only
(plan §2 reservations; holdout profiles touch only leaves unused in
train).

- total **120**: revised_schema 120 (P245 60 / P246 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v78 train/dev files, parts_v3–v78,
  holdout-v3–v78, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v79_holdout.py` (fresh code:
  split field, reservation — P245/P246 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v79.py`, `verify_v79_holdout.py`,
`verify_v79_rs.py` and `verify_v79_common.py` were written after
the plan commit 4a2f9437 and are committed with this batch (same
as v20–v78 practice); no v79 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS domain+hw-module+redundancy (2026-12-05)

Generator: `gen_corpus_v79.py rs_dhr`. Authored profiles
P239–P244 (plan §2), each rule a declarative predicate over one
v78-ground range leaf; all 24 train rules are globally
leaf-disjoint.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 234 / not_allowed
  126); splits train 335 / dev 25 (exactly the plan's quota-24
  prediction)
- independent verification `verify_v79_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v79, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean); holdout re-verified after the train part
  landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool:
  none}` (profile rules, not base schema; v23–v77 precedent).
  Note: holdout profile P246 predicates over the redundancy
  group/vpn leaf-list class whose v78 IV/SR/TE records were
  dropped by the yangson/applier gates — RS is prompt-only, so
  those drops do not block RS for it (plan §1, disclosed).
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  domain/hw-module/redundancy depth was supplied by v78; PM
  breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v79.py finalize` assembled the RS part (360) into
`train_v79_additions.jsonl` (**335**) and
`dev_v79_additions.jsonl` (**25**) and wrote
`manifest_v79_addendum.json`. By family: train = RS 335; dev =
RS 25.

Strict coverage (v3_coverage.py accounting, file set = v78 set +
v79 train/dev additions): **75,092 raw / 39,756 normalized**
(of 154,052 / 68,248 eligible; 75,092 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v78**, as planned: every RS
rule-target leaf was already evidenced by v78.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v79 (gated in-generator; independently verified by
verify_v79_holdout.py / verify_v79_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v78 coverage commit e1202c26, only
the v79 plan, generator, verifiers and v79 files were created —
no v1–v78 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v79: **train 108,883 + 335 = 109,218**;
dev (incl. base) 5,028 + 25 = 5,053; holdouts 12,089 + 120
(v79) = 12,209.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, and in the v78 plan
§1 for Cisco-IOS-XE-track), VRF_DEF_MUST, NO_RENDERER for PV on
the new families.
MILESTONE: with v79 the domain, hw-module and redundancy trees
have full IV/SR/TE/RS depth over the v78 probe map (RS over 33
of the 38 range classes; the 13 enumeration classes and the 5
range leaves disclosed in the plan §1 keep IV/SR/TE depth only).
Next frontiers: cross-family compositions, or further new
arbitrable ground (the v78 §1 inventory leaves 234 further GO
classes in smaller subtrees — radius-server/ldap/snmp/
access-session/clock/login/identity/user-name and others — for
later tranches). The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300 non-interface
facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v78).
