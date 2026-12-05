# Corpus v88 build log — DEPTH tranche 86 (IV + SR/TE, errdisable + pnp + system + mac + service-template + mac-address-table + username trees)

Plan: `yang-learn/CORPUS_V88_PLAN.md` (commit 047603a7, committed
BEFORE any v88 generation; pre-generation amendment e700d616 for
the supplementary mmode probe). Further new arbitrable ground
from the remaining v78 §1 inventory supply: fresh inventory probe
of all remaining smaller /native subtrees (199 candidates in the
full inventory, 113 GO / 81 NO-GO + 5 PRE_EXCLUDED; chosen trees
51 candidates as built, 42 GO / 6 NO-GO + 3 PRE_EXCLUDED — plan
§1); chosen trees errdisable + pnp + system + mac +
service-template + mac-address-table + username (42 GO, 40
SR/TE-eligible). Method: pyang facts only, yangson verdicts only
against the unmodified scoped library, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 112,076 / dev 5,336 / holdouts 13,143; coverage
75,100 raw / 39,764 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v88 (2026-12-05)

Generator: `gen_corpus_v88.py holdout`. Reservations only (plan
§2: HOLD88SYS, pid 8800, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part.

- generated **164**: IV 84 + SR/TE 80 (40 pairs)
- yangson drops **0**
- final **164**: instance_validity 84, state_reconstruction 40,
  typed_edit 40; prompt-overlap dedupes **0** — zero-overlap gate
  inside the generator (against all v1–v87 train/dev files,
  parts, holdouts, bench v1) passed before writing
- independent verification: `verify_v88_holdout.py` (fresh code:
  split field, reservation tokens waived for the 26
  context-invariant classes — computed by direct state
  comparison under both contexts at bring-up — zero overlap vs
  all other files, yangson re-validation of every instance file,
  SR/TE apply-check): **164 checked, 0 errors** (first run clean)

Note: `gen_corpus_v88.py`, `verify_v88_holdout.py`,
`verify_v88_iv.py`, `verify_v88_srte.py` and
`verify_v88_common.py` were written after the plan commit
047603a7 and are committed with this batch (same as v20–v87
practice); no v88 generation preceded the plan commit. One
generator bring-up disclosure: the first `classes()` invocation
asserted 44 classes, not 42 — the two extra classes were the
system-tree Cisco-IOS-XE-mmode maintenance classes, which the
plan §1 source-module filter had excluded from the probe
inventory. They were probed fresh in a supplementary session
(same method, no source filter): both NO-GO (RawMemberError on
the `Cisco-IOS-XE-mmode:mode` member, a B1 case), added to the
generator NO_GO set, and the plan was amended (commit e700d616)
BEFORE any generation. The three PRE_EXCLUDED classes computed
at bring-up match the plan exactly.

## Batch 2 — IV errdisable+pnp+system+mac+service-template+mac-address-table+username (2026-12-05)

Generator: `gen_corpus_v88.py iv_sys`. The 42 §1 GO classes,
each with matched train-context cases (plan §3 batch 2).

- generated **354** records
- yangson drops **0**
- prompt dedupes **50** — context-invariant duplicates: the 26
  context-invariant GO classes (computed at bring-up) produce
  identical prompts for repeated values across the two train
  contexts, and enumeration first-member cases duplicate
  holdout-v88, which was generated first and wins (the plan §2
  disclosed consequence). Duplicates removed by the gate,
  reported, never padded (the v86 pattern)
- final **304**: invalid 107 / valid 197; splits train 274 /
  dev 30
- independent verification `verify_v88_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v88, no holdout marker,
  yangson re-validation of every instance file): **304 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE errdisable+pnp+system+mac+service-template+mac-address-table+username (2026-12-05)

Generator: `gen_corpus_v88.py srte_sys`. Paired SR/TE over the
40 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **320** records (160 pairs)
- yangson/apply drops **0**
- prompt dedupes **6** (context-invariant variant/holdout
  collisions — variants differing only in train context can
  collide for the 26 context-invariant classes; removed by the
  gate, reported, never padded)
- final **314**: state_reconstruction 157 / typed_edit 157;
  splits train 288 / dev 26
- independent verification `verify_v88_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v88, no holdout
  marker, yangson re-validation + independent apply-check):
  **314 checked, 0 errors** (first run clean); holdout
  re-verified after the train parts landed: 164 checked,
  0 errors
