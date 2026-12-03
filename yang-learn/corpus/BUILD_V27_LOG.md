# Corpus v27 build log — DEPTH tranche 25 (RS, policy profiles)

Plan: `yang-learn/CORPUS_V27_PLAN.md` (commit 6e57e72, before any
v27 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; policy RS is the next depth frontier after IS-IS RS (v23),
LISP IV/SR/TE (v24), LISP RS (v25) and policy IV/SR/TE (v26).
Method: pyang facts only; RS verdicts via in-generator declarative
predicates, independently re-evaluated from prompt text by fresh
checker code (v23/v25 precedent); scoped library unmodified (B1
stands, BGP/RIP PM-only). $0 spend, no training. Publishing: push
+ coverage Pages refresh authorized (2026-12-02); the
slm.aag1091.com public-log clone is not touched (v23 run's
execution-risk check; its v23–v27 rows stay pending).

Baseline (line-counted 2026-12-02): train 78,595 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335 + v26 297); dev (incl. base) 3,328; holdouts 250
(v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90
(v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) +
90 (v15) + 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20)
+ 90 (v21) + 43 (v22) + 120 (v23) + 69 (v24) + 120 (v25) + 104
(v26) = 2,748.
Coverage after v26: 74,943 raw / 39,607 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM/IV/SR/TE-evidenced in
v5/v6/v26, so coverage is expected to stay flat; the gain is RS
depth on policy.

Probes (plan §1, run pre-generation 2026-12-02): all nineteen
rule-target leaves are constrained facts in the wide pyang
supply via `gen_corpus_v4.wide_facts` (module
Cisco-IOS-XE-policy, revision 2026-08-01 for every one) —
class-map match cos, qos-group, traffic-class, discard-class,
fr-dlci, access-group index, sgt-name, service efp,
authorizing-method-priority equal, prematch, class-map type;
policy-map type, bandwidth bits (full action-param path),
bandwidth percent, priority percent, priority burst, fair-queue
queue-limit, trust, event class-number number. Ranges and
enumerations are the v26 §1 yangson-probed values. NO-GO
(carried from v26, excluded at plan time): the bare queue-limit
action, the container form of match/service; additionally
excluded at plan time: match/vlan/value (union leaf) and
priority/level (range 1..2 too narrow for a 15-question rule).

Reservations (plan §2, fixed before generation): holdout
profiles P53/P54 are reserved — never in any train/dev record
(the generator asserts no train/dev prompt or completion
contains "profile P53" or "profile P54"); train profiles are
P47–P52. Holdout-v27 is generated FIRST. Design guard (v23
lesson, v25 precedent): every profile targets four DISTINCT
leaves, so no in-profile prompt can collide across rules.


## Batch 1 — Holdout-v27 (2026-12-02)

Generator: `gen_corpus_v27.py holdout`. RS from reserved
profiles only (plan §2): P53/P54.

- total **120**: revised_schema 120 (2 profiles × 4 rules × 15
  questions)
- prompt-collision dedupes: 0 (zero-overlap gate inside the
  generator against all v1–v26 train/dev files, parts_v3–v26,
  holdout-v3–v26, bench v1 passed before writing)
- independent verification: `verify_v27_holdout.py` (fresh code:
  split field, reservation — P53/P54 only, zero overlap vs all
  prior files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v27.py`, `verify_v27_holdout.py`,
`verify_v27_rs.py` and `verify_v27_common.py` were written after
the plan commit 6e57e72 and are committed with this batch (same
as v23/v25); no v27 generation preceded the plan commit.


## Batch 2 — RS policy (2026-12-02)

Generator: `gen_corpus_v27.py rs_policy`. Profiles P47–P52
(plan §2), each 4 rules × 15 questions over four distinct
leaves.

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v27: **0 dropped** (the plan's distinct-leaf guard
  removed the v23 P32-style in-profile collision by
  construction)
- final **360**: revised_schema 360; verdicts allowed 229 /
  not_allowed 131; splits train 335 / dev 25 (group-ordered
  quota 24, v23/v25 precedent)
- independent verification `verify_v27_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v27, holdout-profile
  exclusion, verdict re-evaluation from prompt text):
  **360 checked, 0 errors**; holdout-v27 re-verified in the
  same run: **120 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool:
  none}` (profile rules, not base schema; v3–v5, v23, v25
  precedent)
- prompt-collision dedupes: 0 (holdout 0, RS 0 — holdout
  generated first; the distinct-leaf profile design removed the
  v23 in-profile collision class by construction)
- ambiguous-schema exclusions: none new; both ATM load-interval
  paths remain excluded by construction in the PM generators
  (not touched by this depth tranche). The plan-time exclusions
  (bare queue-limit action, container-form match/service,
  match/vlan/value union leaf, priority/level 1..2) were never
  generated.
- relabels: 0; padding: none
- PM / IV / SR/TE / PV: not generated in this tranche —
  depth-only RS scope per plan (PV NO_RENDERER; policy IV/SR/TE
  were v26)

## Finalize (2026-12-02)

`gen_corpus_v27.py finalize` assembled the RS part (360) into
`train_v27_additions.jsonl` (**335**) and
`dev_v27_additions.jsonl` (**25**) and wrote
`manifest_v27_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v26 set
+ v27 train/dev additions): **74,943 raw / 39,607 normalized —
flat**, exactly as the plan expected (every RS rule-target leaf
was already evidenced by v26; of 154,052 / 68,248 eligible;
74,943 raw = 97.3% of the 77,026-path 50% goal). The tranche's
gain is RS depth on policy, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v27 (gated in-generator; independently verified by
verify_v27_rs.py / verify_v27_holdout.py). Git freeze check:
since the v26 coverage commit eba6f49, only v27 files were
created — no v1–v26 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v27: **train 78,595 + 335 = 78,930**;
dev (incl. base) 3,328 + 25 = 3,353; holdouts 2,748 + 120
(v27) = 2,868.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches:
IV/SR/TE/RS depth for crypto, SNMP, AAA (new yangson probes per
family, plan-first), the 20,220 interface facts at the reserved
lists (holdout-only by design), and the 2,300 non-interface
facts in the v5/v6 reserved hash slices (same caveat). Token
counts not computed (tokenizer file absent on this VM, same as
v4–v26).
