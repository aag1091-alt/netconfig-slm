# Corpus v77 build log — DEPTH tranche 75 (RS, cef + device-tracking + vlan profiles)

Plan: `yang-learn/CORPUS_V77_PLAN.md` (commit 18c1e7ea, committed
BEFORE any v77 generation). RS only for the v76 cef /
device-tracking / vlan ground: authored profiles P231–P236 train,
P237/P238 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 108,063 / dev 4,945 / holdouts 11,816; coverage
75,085 raw / 39,749 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v77 (2026-12-05)

Generator: `gen_corpus_v77.py holdout`. RS profiles P237/P238 only
(plan §2 reservations; holdout profiles touch only leaves unused in
train).

- total **120**: revised_schema 120 (P237 60 / P238 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v76 train/dev files, parts_v3–v76,
  holdout-v3–v76, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v77_holdout.py` (fresh code:
  split field, reservation — P237/P238 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v77.py`, `verify_v77_holdout.py`,
`verify_v77_rs.py` and `verify_v77_common.py` were written after
the plan commit 18c1e7ea and are committed with this batch (same
as v20–v76 practice); no v77 generation preceded the plan commit.
One generator bring-up fix, disclosed: the first holdout
invocation failed before any record was written because the
section replacement had dropped the generic `_rs_records` helper
from the v75 template; the helper was restored verbatim, no
labels changed.

## Batch 2 — RS cef+device-tracking+vlan (2026-12-05)

Generator: `gen_corpus_v77.py rs_cefvlan`. Authored profiles
P231–P236 (plan §2), each rule a declarative predicate over one
v76-ground range leaf; all 24 train rules are globally
leaf-disjoint.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 229 / not_allowed
  131); splits train 335 / dev 25 (exactly the plan's quota-24
  prediction)
- independent verification `verify_v77_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v77, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean); holdout re-verified after the train part
  landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool:
  none}` (profile rules, not base schema; v23–v75 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  cef/device-tracking/vlan depth was supplied by v76; PM breadth
  exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v77.py finalize` assembled the RS part (360) into
`train_v77_additions.jsonl` (**335**) and
`dev_v77_additions.jsonl` (**25**) and wrote
`manifest_v77_addendum.json`. By family: train = RS 335; dev =
RS 25.

Strict coverage (v3_coverage.py accounting, file set = v76 set +
v77 train/dev additions): **75,085 raw / 39,749 normalized**
(of 154,052 / 68,248 eligible; 75,085 raw = 97.4% of the
77,026-path 50% goal) — **flat vs v76**, as planned: every RS
rule-target leaf was already evidenced by v76.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v77 (gated in-generator; independently verified by
verify_v77_holdout.py / verify_v77_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v76 coverage commit d0cb03af, only
the v77 plan, generator, verifiers and v77 files were created —
no v1–v76 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v77: **train 108,063 + 335 = 108,398**;
dev (incl. base) 4,945 + 25 = 4,970; holdouts 11,816 + 120
(v77) = 11,936.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, and in
the v76 plan §1 for Cisco-IOS-XE-mdns-gateway),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v77 the cef, device-tracking and vlan trees have
full IV/SR/TE/RS depth over the v76 probe map (RS over 33 of the
46 range classes; the 8 enumeration classes and the 13 range
leaves disclosed in the plan §1 keep IV/SR/TE depth only).
Next frontiers: cross-family compositions, or new arbitrable
ground. The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v76).
