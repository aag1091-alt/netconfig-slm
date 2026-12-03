# Corpus v40 build log — DEPTH tranche 38 (RS, crypto headroom profiles)

Plan: `yang-learn/CORPUS_V40_PLAN.md` (committed before
generation, 4d7b1c9). RS profiles over the crypto headroom
classes v39 added IV/SR/TE depth for, deferred from v39 per its
plan. Profiles P95–P100 train, P101/P102 holdout. Method: pyang
facts only, profile predicates computed in-generator and
re-evaluated independently per batch, fresh reserved holdout
first with zero overlap, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 83,147 / dev 3,648 / holdouts 4,220; coverage
74,970 raw / 39,634 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 40 v39 headroom
range paths re-checked in the wide pyang supply — every path
present exactly once, type/range identical to the v39 §1
yangson-probed values, must/when-free on every leaf. One path
note: the trustpoint `crl/cache/extend` leaf's FULL schema path
(the source-block convention, as in v38) is
`/native/crypto/pki/trustpoint/crl/cache/cache-choice/extend/extend`
— the transparent path elides the `cache-choice` segment; the
generator constant carries the full path (the v39 `_src_for`
mapping did the same). All other 33 rule-target paths are
identical in full and transparent form.

## Batch 1 — Holdout-v40 (2026-12-03)

Generator: `gen_corpus_v40.py holdout`. RS from reserved
profiles only (plan §2): P101/P102, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P101 60, P102 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v39 train/dev files, parts_v3–
  parts_v39, holdout-v3–v39, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v40_holdout.py` (fresh
  code: split field, P101/P102-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v40.py`, `verify_v40_holdout.py`,
`verify_v40_rs.py` and `verify_v40_common.py` were written
after the plan commit 4d7b1c9 and are committed with this
batch (same as v20–v39); no v40 generation preceded the plan
commit. One generator fix before batch 1 wrote anything: the
first holdout invocation failed on the `crl/cache/extend`
source path (transparent vs full path, see above) before any
record was written; the constant was corrected and the batch
regenerated clean — no labels changed.

## Batch 2 — RS crypto headroom (2026-12-03)

Generator: `gen_corpus_v40.py rs_crypto_headroom`. Six
authored profiles (P95–P100, plan §2), 4 rules each over the
v39 headroom range classes, 15 questions per rule. The plan's
distinct-leaf-per-profile guard removed the v23 P32-style
in-profile collision by construction (each profile targets at
least four distinct leaves; pair rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v40: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 221 /
  not_allowed 139; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v40_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v40, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v40
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v38 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; six headroom range
  classes and the 14 enum/pattern specials were excluded from
  RS targeting at plan time (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v40.py finalize` assembled the RS part (360) into
`train_v40_additions.jsonl` (**335**) and
`dev_v40_additions.jsonl` (**25**) and wrote
`manifest_v40_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v39
set + v40 train/dev additions): **74,970 raw / 39,634
normalized** (of 154,052 / 68,248 eligible; 74,970 raw =
97.3% of the 77,026-path 50% goal) — **flat** vs v39, as the
plan predicted: every RS rule-target leaf was already
evidenced by v39; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v40 (gated in-generator; independently verified by
verify_v40_rs.py / verify_v40_holdout.py). Git freeze check:
since the v39 coverage commit d731c8f, only v40 files were
created — no v1–v39 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v40: **train 83,147 + 335 = 83,482**;
dev (incl. base) 3,648 + 25 = 3,673; holdouts 4,220 + 120
(v40) = 4,340.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v40 the crypto headroom classes have
RS depth over 34 of 40 range leaves; the remaining six range
leaves and the 14 enum/pattern specials keep IV/SR/TE depth
only. Next frontiers: the SNMP rest-of-tree named in v30 §1,
cross-family compositions, or new arbitrable ground. The
20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v39).
