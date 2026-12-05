# Corpus v84 build log — DEPTH tranche 82 (IV + SR/TE, snmp + login + identity + user-name trees)

Plan: `yang-learn/CORPUS_V84_PLAN.md` (commit dfd1cef1, committed
BEFORE any v84 generation). Further new arbitrable ground from
the remaining v78 §1 inventory supply: fresh inventory probe of
the next four trees (52 candidates — snmp 17, login 13, identity
12, user-name 10, matching the v78 §1 counts exactly; 46 GO /
5 NO-GO, all five NO-GO the snmp pimstdmib notification-period
period leaves failing RawMemberError on the
Cisco-IOS-XE-multicast:pimstdmib member, plus 1 PRE_EXCLUDED
multi-part-range candidate). The snmp tree built here is
`/native/snmp/`, DISTINCT from the v30/v31-covered
`/native/snmp-server` tree, which is not touched. Method: pyang
facts only, yangson verdicts only against the unmodified scoped
library, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 110,436 / dev 5,172 / holdouts 12,611; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

Split quotas (plan §3): v80's quota 26 carried unchanged (v84's
expected yield is of v80's order) — IV quota 26, SR/TE quota 26,
applied per batch with the v4 group-ordered rule.

## Batch 1 — Holdout-v84 (2026-12-05)

Generator: `gen_corpus_v84.py holdout`. Reservations only (plan
§2: HOLD84SN, pid 8400, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part. 22 of the 46 GO classes
(all 13 login + 9 snmp) are context-invariant, so for those
disjointness rests on the disjoint value pools + the
zero-prompt-overlap gate (plan §2).

- generated **166**: IV 92 + SR/TE 74 (37 pairs)
- yangson drops **0**; prompt-overlap dedupes **0** — zero-overlap
  gate inside the generator (against all v1–v83 train/dev files,
  parts, holdouts, bench v1) passed before writing
- final **166**: instance_validity 92, state_reconstruction 37,
  typed_edit 37
- independent verification: `verify_v84_holdout.py` (fresh code:
  split field, reservation tokens — with the 22 context-invariant
  classes enumerated as CTX_INVARIANT_PATHS, computed by direct
  state comparison under both contexts — zero overlap vs all
  other files, yangson re-validation of every instance file,
  SR/TE apply-check): **166 checked, 0 errors** (first run clean)

Note: `gen_corpus_v84.py`, `verify_v84_holdout.py`,
`verify_v84_iv.py`, `verify_v84_srte.py` and
`verify_v84_common.py` were written after the plan commit
dfd1cef1 and are committed with this batch (same as v20–v83
practice); no v84 generation preceded the plan commit. No
generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.
