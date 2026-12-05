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

## Drops summary (whole build)

- yangson drops: holdout 0, IV 0, SR/TE 0 — every GO class
  arbitrated exactly as intended in every batch
- prompt-collision dedupes: holdout 0, IV 50, SR/TE 6 (all
  context-invariant duplicates — 26 of the 42 GO classes are
  context-invariant, so repeated values across the two train
  contexts and across the variant context rotation collide;
  reported per batch, never padded)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS profiles over
  this ground are deferred to v89; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v88.py finalize` assembled the IV + SR/TE parts
(304 + 314 = 618) into `train_v88_additions.jsonl` (**562**) and
`dev_v88_additions.jsonl` (**56**) and wrote
`manifest_v88_addendum.json`. By family: train = IV 274 +
SR 144 + TE 144; dev = IV 30 + SR 13 + TE 13.

Strict coverage (v3_coverage.py accounting, file set = v87 set +
v88 train/dev additions): **75,104 raw / 39,768 normalized**
(of 154,052 / 68,248 eligible; 75,104 raw = 97.5% of the
77,026-path 50% goal) — **+4/+4 vs v87**: four leaves first
directly evidenced by IV/SR/TE records in the new trees; the
rest of the tranche is depth over already-evidenced leaves, as
planned.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v88 (gated in-generator; independently verified by
verify_v88_holdout.py / verify_v88_iv.py / verify_v88_srte.py,
all 0 errors; holdout re-verified after the train parts landed:
164 checked, 0 errors).
Git freeze check: since the v87 coverage commit 5b39c280, only
the v88 plan, generator, verifiers and v88 files were created —
no v1–v87 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v88: **train 112,076 + 562 = 112,638**;
dev (incl. base) 5,336 + 56 = 5,392; holdouts 13,143 + 164
(v88) = 13,307.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, in the v84 plan §1 for the five snmp
pimstdmib period classes, in the v86 plan §1 for all 19 buffers
candidates, and in the v88 plan §1 for the four mac NO-GO
classes, the two system mmode NO-GO classes and the 81 NO-GO
classes across the unchosen smaller subtrees), VRF_DEF_MUST,
NO_RENDERER for PV on the new families.
MILESTONE: with v88 the errdisable, pnp, system, mac,
service-template, mac-address-table and username trees have
full IV/SR/TE depth over the v88 probe map (40 of the 42 GO
classes with SR/TE; the 2 key-target mac-address-table classes
keep IV only). Next frontiers: RS profiles over the v88 range
classes (v89), cross-family compositions, or further new
arbitrable ground (71 further GO classes in smaller subtrees
remain from the v88 §1 probe). The 20,220 interface facts at
the reserved lists stay holdout-only by design, as do the
2,300 non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v87).
