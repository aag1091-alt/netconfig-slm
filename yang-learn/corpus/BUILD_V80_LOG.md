# Corpus v80 build log — DEPTH tranche 78 (IV + SR/TE, radius-server + ldap + access-session trees)

Plan: `yang-learn/CORPUS_V80_PLAN.md` (commit f0b82b31, committed
BEFORE any v80 generation). Further new arbitrable ground from
the v78 §1 inventory: fresh inventory probe of the next three
trees in the standing priority order (36 candidates, 33 GO /
3 NO-GO; clock probed 14/14 GO in the same session but NOT added —
the first three trees yield 33 GO, above the ~30 threshold — and
deferred whole to a later tranche). Method: pyang facts only,
yangson verdicts only against the unmodified scoped library,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 109,218 / dev 5,053 / holdouts 12,209; coverage
75,092 raw / 39,756 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v80 (2026-12-05)

Generator: `gen_corpus_v80.py holdout`. Reservations only (plan
§2: HOLD80RS, pid 8000, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part.

- generated **130**: IV 66 + SR/TE 64 (32 pairs)
- yangson drops **0**; prompt-overlap dedupes **0** — zero-overlap
  gate inside the generator (against all v1–v79 train/dev files,
  parts, holdouts, bench v1) passed before writing
- final **130**: instance_validity 66, state_reconstruction 32,
  typed_edit 32
- independent verification: `verify_v80_holdout.py` (fresh code:
  split field, reservation tokens — with the 16 context-invariant
  classes enumerated as CTX_INVARIANT_PATHS, computed by direct
  state comparison under both contexts — zero overlap vs all
  other files, yangson re-validation of every instance file,
  SR/TE apply-check): **130 checked, 0 errors** (first run clean)

Note: `gen_corpus_v80.py`, `verify_v80_holdout.py`,
`verify_v80_iv.py`, `verify_v80_srte.py` and
`verify_v80_common.py` were written after the plan commit
f0b82b31 and are committed with this batch (same as v20–v79
practice); no v80 generation preceded the plan commit. No
generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — IV radius-server+ldap+access-session (2026-12-05)

Generator: `gen_corpus_v80.py iv_rla`. The 33 §1 GO classes, each
with matched train-context cases (plan §3 batch 2).

- generated **285** records
- yangson drops **0** — as the plan anticipated, there is no
  leaf-list class in this tranche, so the v78 citation-shape drop
  pattern does not occur
- prompt dedupes **40** (the context-invariant classes — the 16
  CTX_INVARIANT_PATHS classes of batch 1 — produce identical
  prompts across the two train contexts for repeated values;
  duplicates removed by the gate, reported, never padded)
- final **245**: invalid 79 / valid 166; splits train 218 /
  dev 27
- independent verification `verify_v80_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v80, no holdout marker,
  yangson re-validation of every instance file): **245 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE radius-server+ldap+access-session (2026-12-05)

Generator: `gen_corpus_v80.py srte_rla`. Paired SR/TE over the
32 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **256** records (128 pairs)
- yangson/apply drops **0**
- prompt dedupes **18** (context-invariant eligible classes —
  including the two-member enumerations rules-value / time-value,
  whose set variants cycle the same old/new pairs across
  contexts — produce duplicate prompts; removed by the gate,
  reported, never padded)
- final **238**: state_reconstruction 119 / typed_edit 119;
  splits train 212 / dev 26
- independent verification `verify_v80_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v80, no holdout marker,
  yangson re-validation + independent apply-check): **238
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: 130 checked, 0 errors

## Drops summary (whole build)

- yangson drops: **0 across all three batches** — every GO class
  in this tranche is a plain `leaf` (no leaf-list), so neither
  the v78 citation-shape drops nor any apply-mismatch occurred
- prompt-collision dedupes: holdout 0, IV 40, SR/TE 18 (all
  context-invariant duplicates across the two/four train
  contexts, reported per batch, never padded)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS
  radius-server/ldap/access-session profiles are deferred to
  v81 (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v80.py finalize` assembled the IV + SR/TE parts
(483) into `train_v80_additions.jsonl` (**430**) and
`dev_v80_additions.jsonl` (**53**) and wrote
`manifest_v80_addendum.json`. By family: train = IV 218 / SR 106
/ TE 106; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v79 set +
v80 train/dev additions): **75,096 raw / 39,760 normalized**
(of 154,052 / 68,248 eligible; 75,096 raw = 97.5% of the
77,026-path 50% goal) — **+4/+4 vs v79**, the usual depth
pattern: a handful of leaves first directly evidenced by
IV/SR/TE records, the rest already PM-evidenced.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v80 (gated in-generator; independently verified by
verify_v80_holdout.py / verify_v80_iv.py / verify_v80_srte.py,
all 0 errors; holdout re-verified after the train parts landed:
130 checked, 0 errors). Git freeze check: since the v79
coverage commit 56622971, only the v80 plan, generator,
verifiers and v80 files were created — no v1–v79 corpus file,
generator, or the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v80: **train 109,218 + 430 = 109,648**;
dev (incl. base) 5,053 + 53 = 5,106; holdouts 12,209 + 130
(v80) = 12,339.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, and in the v78 plan
§1 for Cisco-IOS-XE-track; the v80 plan §1 adds the narrower
member-level case of the three direct radius-server leaves),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v80 the radius-server, ldap and access-session
trees have IV/SR/TE depth over all 33 yangson-arbitrable
classes probed in §1 (32 with SR/TE; the ldap attr-type
key-target class keeps IV only). Next frontiers: RS profiles
over the v80 range classes (v81, the v78→v79 pattern),
cross-family compositions, or further new arbitrable ground
(the probed-but-unbuilt clock tree — 14 GO — and the remaining
v78 §1 inventory supply, ~187 further GO classes). The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v79).
