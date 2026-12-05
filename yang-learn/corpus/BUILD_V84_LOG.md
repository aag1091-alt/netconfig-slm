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

## Batch 2 — IV snmp+login+identity+user-name (2026-12-05)

Generator: `gen_corpus_v84.py iv_sliu`. The 46 §1 GO classes,
each with matched train-context cases (plan §3 batch 2).

- generated **379** records
- yangson drops **0** — as the plan anticipated, there is no
  leaf-list class in this tranche, so the v78 citation-shape drop
  pattern does not occur
- prompt dedupes **44** (the context-invariant classes — the 22
  CTX_INVARIANT_PATHS classes of batch 1 — produce identical
  prompts across the two train contexts for repeated values, and
  the enumeration first-member valid cases of context-invariant
  classes are identical to the holdout-v84 records generated
  first, removed train-side per the plan §2 disclosure;
  duplicates removed by the gate, reported, never padded)
- final **335**: invalid 123 / valid 212; splits train 301 /
  dev 34 (quota 26)
- independent verification `verify_v84_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v84, no holdout marker,
  yangson re-validation of every instance file): **335 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE snmp+login+identity+user-name (2026-12-05)

Generator: `gen_corpus_v84.py srte_sliu`. Paired SR/TE over the
37 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **296** records (148 pairs)
- yangson/apply drops **0**
- prompt dedupes **4** (context-invariant eligible classes
  produce duplicate prompts across the variant contexts;
  removed by the gate, reported, never padded)
- final **292**: state_reconstruction 146 / typed_edit 146;
  splits train 266 / dev 26 (quota 26)
- independent verification `verify_v84_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v84, no holdout marker,
  yangson re-validation + independent apply-check): **292
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: 166 checked, 0 errors

## Drops summary (whole build)

- yangson drops: **0 across all three batches** — every GO class
  in this tranche is a plain `leaf` (no leaf-list), so neither
  the v78 citation-shape drops nor any apply-mismatch occurred
- prompt-collision dedupes: holdout 0, IV 44, SR/TE 4 (all
  context-invariant duplicates across the train contexts, plus
  the enumeration first-member valids identical to holdout-v84
  records, removed train-side per plan §2; reported per batch,
  never padded)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS
  snmp/login/identity/user-name profiles are deferred to v85
  (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v84.py finalize` assembled the IV + SR/TE parts
(627) into `train_v84_additions.jsonl` (**567**) and
`dev_v84_additions.jsonl` (**60**) and wrote
`manifest_v84_addendum.json`. By family: train = IV 301 / SR 133
/ TE 133; dev = IV 34 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v83 set +
v84 train/dev additions): **75,098 raw / 39,762 normalized**
(of 154,052 / 68,248 eligible; 75,098 raw = 97.5% of the
77,026-path 50% goal) — **+2/+2 vs v83**, the usual depth
pattern: a handful of leaves first directly evidenced by
IV/SR/TE records, the rest already PM-evidenced.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v84 (gated in-generator; independently verified by
verify_v84_holdout.py / verify_v84_iv.py / verify_v84_srte.py,
all 0 errors; holdout re-verified after the train parts landed:
166 checked, 0 errors). Git freeze check: since the v83 coverage
commit 834c6b33, only the v84 plan, generator, verifiers and v84
files were created — no v1–v83 corpus file, generator, or the
scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v84: **train 110,436 + 567 = 111,003**;
dev (incl. base) 5,172 + 60 = 5,232; holdouts 12,611 + 166
(v84) = 12,777.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, and in the v80 plan §1 for the three
direct radius-server leaves; the v84 plan §1 adds the five snmp
pimstdmib period classes failing on the
Cisco-IOS-XE-multicast:pimstdmib member), VRF_DEF_MUST,
NO_RENDERER for PV on the new families.
MILESTONE: with v84 the snmp, login, identity and user-name
trees have IV/SR/TE depth over all 46 yangson-arbitrable
classes probed in §1 (37 with SR/TE; the 2 key-target identity
direction classes and the 7 choice/case user-name guest-user
classes keep IV only). Next frontiers: RS profiles over the
v84 range classes (v85, the v82→v83 pattern), cross-family
compositions, or further new arbitrable ground (the rest of the
v78 §1 inventory supply). The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v83).
