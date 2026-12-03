# Corpus v23 build log — DEPTH tranche 21 (RS, router IS-IS)

Plan: `yang-learn/CORPUS_V23_PLAN.md` (committed before any v23
generation). Direction: Avinash's standing dataset-only direction
(2026-11-30), clarified 2026-12-02 — generation runs freely, IS-IS
RS profiles first among the depth frontiers; training held, $0
spend. Method: hand-authored deployment profiles P31–P36 (train)
and P37/P38 (holdout), v3–v5 RS discipline; base-schema facts
ONLY from pyang (wide load); RS verdicts from in-generator
declarative predicates, independently re-evaluated by fresh
checker code parsing each prompt. Scoped yangson library
unmodified (B1 stands, BGP/RIP PM-only). PV skipped
(NO_RENDERER).

Baseline (line-counted 2026-12-02): train 77,437 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120); dev (incl. base)
3,230; holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90
(v7) + 90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90
(v13) + 90 (v14) + 90 (v15) + 90 (v16) + 90 (v17) + 90 (v18) +
90 (v19) + 90 (v20) + 90 (v21) + 43 (v22) = 2,335.
Coverage after v22: 74,934 raw / 39,598 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM/IV/SR/TE-evidenced in
v5/v6/v22, so coverage is expected to stay flat; the gain is RS
depth on a previously RS-uncovered family.

Reservations (plan §2, fixed before generation): holdout
profiles P37/P38 are generated FIRST and never appear in any
train/dev record (asserted in-generator); train profiles are
P31–P36. All seven rule-target leaves were probed in the pyang
wide-fact supply 2026-12-02 (plan §1); the NET tag leaf is NOT
in the constrained supply, so no NET-value rule is authored.


## Batch 1 — Holdout-v23 (2026-12-02)

Generator: `gen_corpus_v23.py holdout`. RS profiles P37/P38
only, from the reserved profile ids (plan §2).

- total **120**: revised_schema 120 (P37 60, P38 60)
- zero-overlap gate inside the generator (against all v1–v22
  train/dev files, parts_v3–parts_v22, holdout-v3–v22, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v23_holdout.py` (fresh code:
  split field, P37/P38-only reservation, zero overlap vs all
  other files incl. the v23 train part, verdict re-evaluation
  by parsing rule text + tested value(s) out of each prompt):
  **120 checked, 0 errors** (first run caught 15
  could-not-re-evaluate on P37 rule (4) — a branch-ordering bug
  in the new verifier's enum-equality path, fixed in
  `verify_v23_common.py`; the holdout records themselves were
  not touched)

Note: `gen_corpus_v23.py`, `verify_v23_common.py`,
`verify_v23_rs.py` and `verify_v23_holdout.py` were written
after the plan commit and are committed with this batch (same
as v20–v22); no v23 generation preceded the plan commit.


## Batch 2 — RS IS-IS P31–P36 (2026-12-02)

Generator: `gen_corpus_v23.py rs_isis`. Six authored profiles
(plan §2), 4 rules × 15 questions each.

- generated **360** records: allowed 221 / not_allowed 139
  (pre-dedupe)
- prompt dedupe vs all prior files + holdout-v23 + intra-batch:
  **1 dropped**, a genuine label conflict, reported not padded:
  P32 rule (1) scenario 3 and P32 rule (4) scenario 3 produce
  the identical prompt (same P32 header; both ask "The IS-IS
  max-lsp-lifetime is set to 600 (scenario 3)") with opposite
  verdicts — rule (1) floor 1200 → No, rule (4) multiple of 60
  → Yes. The dedupe gate kept the first (rule (1), V23-RS-0063)
  and dropped the later twin (V23-RS-0108); an identical prompt
  must not carry two labels.
- final **359**: revised_schema 359; splits train 334 / dev 25
  (group-ordered quota 24, v5 RS precedent); verdicts after
  dedupe: allowed 220 / not_allowed 139 (the dropped twin was
  the allowed rule-(4) record)
- independent verification `verify_v23_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v23, P31–P36-only,
  verdict re-evaluation from prompt text, completion/verdict
  agreement): **359 checked, 0 errors**


## Drops summary (whole build)

- predicate drops: 0 (RS carries no yangson arbitration; every
  generated verdict was confirmed by independent re-evaluation)
- prompt-collision dedupes: 1 (batch 2, detailed there: the
  P32 rule (1)/(4) identical-prompt label conflict) — reported,
  not padded
- ambiguous-schema exclusions: none new; both ATM load-interval
  paths remain excluded by construction in the PM generators
  (not touched by this depth tranche)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS-only
  depth scope per plan (PV NO_RENDERER)

## Finalize (2026-12-02)

`gen_corpus_v23.py finalize` assembled the RS part (359) into
`train_v23_additions.jsonl` (**334**) and
`dev_v23_additions.jsonl` (**25**) and wrote
`manifest_v23_addendum.json`. By family: train = RS 334;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v22 set
+ v23 train/dev additions): **74,934 raw / 39,598 normalized —
unchanged** (of 154,052 / 68,248 eligible; 74,934 raw = 97.3%
of the 77,026-path 50% goal). The before-run reproduces v22's
published after-numbers exactly, and the plan expected coverage
to stay flat: every RS rule-target leaf was already directly
evidenced by v22 IV/SR/TE train records. The tranche's gain is
RS depth on IS-IS, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v23 (gated in-generator; independently verified by
verify_v23_rs.py / verify_v23_holdout.py). Git freeze check:
since the v22 finalize commit c585aa5 (and the Dec 2 coverage
generator commit fffa120), only v23 files were created in the
corpus tree — no v1–v22 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v23: **train 77,437 + 334 = 77,771**;
dev (incl. base) 3,230 + 25 = 3,255; holdouts 2,335 + 120
(v23) = 2,455.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches:
IV/SR/TE/RS depth for the other families PM-covered in v5–v21
(new yangson probes per family, plan-first — next per the
standing order: LISP, then policy, crypto, SNMP, AAA), the
20,220 interface facts at the reserved lists (holdout-only by
design), and the 2,300 non-interface facts in the v5/v6
reserved hash slices (same caveat). Token counts not computed
(tokenizer file absent on this VM, same as v4–v22).
