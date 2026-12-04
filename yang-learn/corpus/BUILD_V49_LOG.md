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
