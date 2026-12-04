# Corpus v49 build log — DEPTH tranche 47 (IV + SR/TE, policy new ground)

Plan: `yang-learn/CORPUS_V49_PLAN.md` (commit b2737ca, committed
BEFORE any v49 generation). IV + SR/TE depth over the policy
candidates v26/v47 did not use: 250 candidates probed with a
generic chain-driven builder (500 yangson instances) — 241 GO,
9 NO-GO (all isg-class: Cisco-IOS-XE-isg absent from the scoped
library, RawMemberError at /isg-class; library unmodified).
Generation covers 97 GO classes (all 49 non-application classes
+ 48 application classes from the sip / h323 / cisco-phone /
rtsp families, both match and match/not sides); the remaining
144 application classes are probed-GO headroom, disclosed in the
plan. RS deferred to v50. Method: pyang facts only, yangson
verdicts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 86,344 / dev 3,874 / holdouts 5,285; coverage
74,982 raw / 39,646 normalized (97.3% of the 77,026 goal).

Sizing note: application classes are generated at the CM-CORE /
PM-CORE name domain only (1 bad + 1 valid per class), the
reading of plan §3 implemented here; non-application classes
follow the full v47 two-round pattern.

## Batch 1 — Holdout-v49 (2026-12-03)

Generator: `gen_corpus_v49.py holdout`. IV + SR/TE from
reserved material only (plan §2): CM-HOLDOUT49 / PM-HOLDOUT49
names and disjoint value pools (holdout IV covers all 49
non-application classes + the sip application family, both
sides; SR/TE = 7 reserved scenarios).

- total **136**: instance_validity 122, state_reconstruction 7,
  typed_edit 7
- yangson drops: 0 (IV 0, SR/TE 0)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v48 train/dev files, parts_v3–
  parts_v48, holdout-v3–v48, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v49_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs all
  other files, yangson re-validation of every on-disk instance
  file, independent apply-check): **136 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v49.py`, `verify_v49_holdout.py`,
`verify_v49_iv.py`, `verify_v49_srte.py` and
`verify_v49_common.py` were written after the plan commit
b2737ca and are committed with this batch (same as v20–v48);
no v49 generation preceded the plan commit.

## Batch 2 — IV policy new ground (2026-12-03)

Generator: `gen_corpus_v49.py iv_policy_new`. The 97 plan §1
generation classes, each with matched valid controls over the
train name/value domains (non-application classes: two rounds,
round-B bads carry a description companion; application
classes: 1 bad + 1 valid at the CORE domain, per the sizing
note above).

- generated **376** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v49: **0 dropped**
- final **376**: instance_validity 376 (invalid 192 / valid
  184); splits train 360 / dev 16 (group-ordered quota 16)
- independent verification `verify_v49_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v49, HOLDOUT49-marker
  exclusion, yangson re-validation of every on-disk instance
  file against the intended verdict + expected node):
  **376 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE policy new ground (2026-12-03)

Generator: `gen_corpus_v49.py srte_policy_new`. Paired
state_reconstruction / typed_edit records over the
transparent-path applier: set scenarios over 6 classes, add
over 3, unset over 2 (11 templates × 4 variants = 44
scenarios; the template set was trimmed from the 38 eligible
plain classes so the tranche stays comparable to v47, and the
remaining eligible classes stay SR/TE headroom). The
list-keyed classes (application keys, join-time-of-day, rtp,
packet-tag, pppoe name), the choice-form access-group index
classes and the event activate precedence class are IV-only,
per plan §3.

- generated **88** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v49 + the IV part:
  **0 dropped**
- final **88**: state_reconstruction 44, typed_edit 44;
  splits train 78 / dev 10 (group-ordered quota 10)
- independent verification `verify_v49_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v49 and the IV part,
  HOLDOUT49-marker exclusion, yangson validity of every
  on-disk before/after file, independent apply-check):
  **88 checked, 0 errors** (first run clean); holdout-v49
  re-verified in the same session: **136 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0, SR/TE 0)
- yangson drops: 0 across all batches (IV 0, SR/TE 0,
  holdout IV/SR/TE 0) — every probed-GO class arbitrated as
  intended at generation time as well
- NO-GO at plan time: the 9 isg-class candidates
  (Cisco-IOS-XE-isg absent from the scoped library) and the
  police/* subtrees (must/when on every candidate leaf) —
  never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — RS profiles
  over the v49 classes are deferred to v50 per plan §5
  (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v49.py finalize` assembled the IV (376) and SR/TE
(88) parts into `train_v49_additions.jsonl` (**438**) and
`dev_v49_additions.jsonl` (**26**) and wrote
`manifest_v49_addendum.json`. By family: train = IV 360,
SR 39, TE 39; dev = IV 16, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v48
set + v49 train/dev additions): **74,994 raw / 39,658
normalized** (of 154,052 / 68,248 eligible; 74,994 raw =
97.3% of the 77,026-path 50% goal) — **+12 / +12** vs v48:
twelve leaves (deep application / not / no-match forms) are
first directly evidenced by v49 instance records; the rest of
the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v49 (gated in-generator; independently verified by
verify_v49_iv.py / verify_v49_srte.py / verify_v49_holdout.py).
Git freeze check: since the v48 coverage commit 1dedf08, only
v49 files were created — no v1–v48 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v49: **train 86,344 + 438 = 86,782**;
dev (incl. base) 3,874 + 26 = 3,900; holdouts 5,285 + 136
(v49) = 5,421.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the isg-class NO-GO is the same class of
blocker), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. With v49 the policy tree's remaining arbitrable
ground is the 144 probed-GO application headroom classes and
SR/TE over the remaining 27 eligible plain classes. Next:
RS profiles over the v49 classes (v50), then that headroom.
The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not
computed (tokenizer file absent on this VM, same as v4–v48).
