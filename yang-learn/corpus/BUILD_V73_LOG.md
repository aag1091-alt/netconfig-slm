# Corpus v73 build log — DEPTH tranche 71 (RS, monitor profiles)

Plan: `yang-learn/CORPUS_V73_PLAN.md` (commit e22d7ac8, committed
BEFORE any v73 generation). RS-only: authored profiles P215–P220
train, P221/P222 holdout over 34 of the 68 v72 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free; leaves leaf-disjoint across all profiles).
Method: pyang facts only, profile predicates in-generator,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 106,454 / dev 4,783 / holdouts 11,285; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v73 (2026-12-04)

Generator: `gen_corpus_v73.py holdout`. RS from the plan §2
holdout profiles only (P221/P222, reserved — never in any
train/dev record).

- total **120**: revised_schema 120
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v72 train/dev files, parts_v3–v72,
  holdout-v3–v72, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v73_holdout.py` (fresh code:
  split field, reservation — P221/P222 only, zero overlap vs all
  other files, every verdict re-evaluated by parsing the rule
  text and tested value(s) back out of the prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v73.py`, `verify_v73_holdout.py`,
`verify_v73_rs.py` and `verify_v73_common.py` were written after
the plan commit e22d7ac8 and are committed with this batch (same
as v20–v72 practice); no v73 generation preceded the plan
commit. A pre-generation check additionally verified all 480
profile question values lie inside their leaves' base schema
ranges and that the 34 chosen leaves are pairwise disjoint
across profiles.

## Batch 2 — RS monitor (2026-12-04)

Generator: `gen_corpus_v73.py rs_monitor`. Profiles P215–P220,
4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25 (exactly the plan's
  group-ordered quota prediction)
- independent verification `verify_v73_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v73, no holdout profile,
  every verdict re-evaluated from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS records carry no yangson arbitration)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE monitor depth was v72; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v73.py finalize` assembled the RS part (360) into
`train_v73_additions.jsonl` (**335**) and
`dev_v73_additions.jsonl` (**25**) and wrote
`manifest_v73_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v72 set +
v73 train/dev additions): **75,081 raw / 39,745 normalized**
(of 154,052 / 68,248 eligible; 75,081 raw = 97.4% of the
77,026-path 50% goal) — **flat vs v72**, as planned: every RS
rule-target leaf was already evidenced by v72.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v73 (gated in-generator; independently verified by
verify_v73_holdout.py / verify_v73_rs.py, all 0 errors). Git
freeze check: since the v72 coverage commit 05d88bbe, only the
v73 plan, generator, verifiers and v73 files were created — no
v1–v72 corpus file, generator, or the scoped library was touched
(the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v73: **train 106,454 + 335 = 106,789**;
dev (incl. base) 4,783 + 25 = 4,808; holdouts 11,285 + 120
(v73) = 11,405.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, and in
the v72 plan inventory for most other never-probed subtrees),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v73 the monitor tree has full IV/SR/TE/RS depth
over all 78 yangson-arbitrable classes probed in v72 plan §1
(RS over 34 of the 68 range classes; the remaining range classes
keep IV/SR/TE depth only). Next frontiers: radius (21 GO) +
tacacs (11 GO) IV/SR/TE depth from the v72 plan's probe
inventory, then RS over that ground, cross-family compositions,
or new arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v72).
