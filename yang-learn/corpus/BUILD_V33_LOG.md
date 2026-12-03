# Corpus v33 build log — DEPTH tranche 31 (RS, AAA profiles)

Plan: `yang-learn/CORPUS_V33_PLAN.md` (commit a773458, before any
v33 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; AAA RS is the next depth frontier after IS-IS (v22
IV/SR/TE, v23 RS), LISP (v24 IV/SR/TE, v25 RS), policy (v26
IV/SR/TE, v27 RS), crypto (v28 IV/SR/TE, v29 RS), SNMP (v30
IV/SR/TE, v31 RS) and AAA IV/SR/TE (v32). Method: pyang facts
only; RS verdicts via in-generator declarative predicates,
independently re-evaluated from prompt text by fresh checker
code; scoped library unmodified (B1 stands, BGP/RIP PM-only).
$0 spend, no training. Publishing: push + coverage Pages refresh
authorized (2026-12-02); the slm.aag1091.com public-log clone is
not touched.

Baseline (line-counted 2026-12-03): train 80,666 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335 + v26 297 + v27 335 + v28 426 + v29 335 + v30
310 + v31 335 + v32 330); dev (incl. base) 3,477; holdouts 250
(v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90
(v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) +
90 (v15) + 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20)
+ 90 (v21) + 43 (v22) + 120 (v23) + 69 (v24) + 120 (v25) + 104
(v26) + 120 (v27) + 126 (v28) + 120 (v29) + 96 (v30) + 120
(v31) + 96 (v32) = 3,426.
Coverage after v32: 74,955 raw / 39,619 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM/IV/SR/TE-evidenced in
v5/v6/v32, so coverage is expected to stay flat; the gain is RS
depth on a previously RS-uncovered family.

Source paths (plan §1, probed pre-generation 2026-12-03 against
`gen_corpus_v4.wide_facts`): all 30 rule-target leaves present,
ranges/enumerations identical to the v32 yangson probes (36
classes were arbitrated in v32; the 30 used here are the
single-value-predicate subset, including four of the five
common-criteria headroom leaves v32 disclosed — special-case
and lifetime minutes/month/year; lifetime/seconds stays
headroom). Excluded at plan time: the choice-crossing
accounting/update/periodic leaf (no exact short-path fact for
RS provenance), the narrow extended-delay /
character-repetition leaves, the duplicate-key classes, and
the v32 NO-GO classes — never generated.

Reservations (plan §2, fixed before generation): holdout
profiles P77/P78 are reserved — never in any train/dev record
(the generator asserts no train/dev prompt contains "profile
P77" or "profile P78"); train profiles are P71–P76. Holdout
thresholds and question values are disjoint from train by
construction; the zero-prompt-overlap gate enforces it
mechanically. Holdout-v33 is generated FIRST.


## Batch 1 — Holdout-v33 (2026-12-03)

Generator: `gen_corpus_v33.py holdout`. RS from reserved
profiles only (plan §2): P77/P78.

- total **120**: revised_schema 120 (P77 60 / P78 60)
- zero-overlap gate inside the generator (against all v1–v32
  train/dev files, parts_v3–parts_v32, holdout-v3–v32, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v33_holdout.py` (fresh code:
  split field, reservation — P77/P78 only, zero overlap vs all
  other files, verdict re-evaluation from prompt text by
  `verify_v33_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v33.py`, `verify_v33_holdout.py`,
`verify_v33_rs.py` and `verify_v33_common.py` were written after
the plan commit a773458 and are committed with this batch (same
as v20–v32); no v33 generation preceded the plan commit.


## Batch 2 — RS AAA (2026-12-03)

Generator: `gen_corpus_v33.py rs_aaa`. Profiles P71–P76
(plan §2), 4 rules × 15 questions each.

- generated **360** records: allowed 225 / not_allowed 135
- prompt dedupe vs all prior files + holdout-v33: **0 dropped**
  — the plan's distinct-leaf-per-profile guard removed the v23
  P32-style in-profile collision by construction (every profile
  targets at least four distinct leaves; the two pair rules use
  digit-free short nouns so both values stay extractable)
- splits: train 335 / dev 25 (group-ordered quota 24, the
  v23/v25/v27/v29/v31 RS precedent)
- independent verification `verify_v33_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v33, holdout-profile
  exclusion, verdict re-evaluation from prompt text):
  **360 checked, 0 errors** (first run clean); holdout-v33
  re-verified in the same session: **120 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool:
  none}` (profile rules, not base schema; v3–v5, v23, v25, v27,
  v29, v31 precedent)
- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0 — every
  train prompt distinct by construction: distinct leaves per
  profile, boundary-hugging value sets, scenario numbers)
- ambiguous-schema exclusions: none new; the choice-crossing
  periodic leaf, the narrow extended-delay /
  character-repetition leaves, the duplicate-key classes and
  the v32 NO-GO classes were excluded at plan time, never
  generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  depth-only RS scope per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v33.py finalize` assembled the RS part (360) into
`train_v33_additions.jsonl` (**335**) and
`dev_v33_additions.jsonl` (**25**) and wrote
`manifest_v33_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v32
set + v33 train/dev additions): **74,955 raw / 39,619
normalized — flat** (of 154,052 / 68,248 eligible; 74,955 raw
= 97.3% of the 77,026-path 50% goal). Exactly as the plan
expected: every RS rule-target leaf was already evidenced by
v32 IV/SR/TE records. The tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v33 (gated in-generator; independently verified by
verify_v33_rs.py / verify_v33_holdout.py). Git freeze check:
since the v32 coverage commit a08470a, only v33 files were
created — no v1–v32 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v33: **train 80,666 + 335 = 81,001**;
dev (incl. base) 3,477 + 25 = 3,502; holdouts 3,426 + 120
(v33) = 3,546.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v33 the first full IV/SR/TE/RS depth pass
over the standing family order (IS-IS, LISP, policy, crypto,
SNMP, AAA) is COMPLETE. Remaining frontiers need a fresh
methodology call: second-pass depth (probed-GO headroom
classes — AAA lifetime/seconds, the narrow leaves, and the
analogous headroom in earlier families), cross-family
compositions, or new arbitrable ground; the 20,220 interface
facts at the reserved lists stay holdout-only by design, as do
the 2,300 non-interface facts in the v5/v6 reserved hash
slices. Token counts not computed (tokenizer file absent on
this VM, same as v4–v32).
