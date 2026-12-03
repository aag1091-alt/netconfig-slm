# Corpus v37 build log — DEPTH tranche 35 (IV + SR/TE, crypto rest-of-tree)

Plan: `yang-learn/CORPUS_V37_PLAN.md` (committed before
generation, 37db8e0). IV + SR/TE depth over the crypto
rest-of-tree the v28 plan left un-probed (ipsec, isakmp, pki,
gdoi, ssl, dynamic-map, map subtrees under /native/crypto);
RS deferred to v38 (v28→v29 pattern). Method: pyang facts only,
yangson verdicts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 81,768 / dev 3,575 / holdouts 3,780; coverage
74,956 raw / 39,620 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v37 (2026-12-03)

Generator: `gen_corpus_v37.py holdout`. IV + SR/TE from
reserved material only (plan §2): -HOLDOUT names, policy
number 99, dynamic-map sequence 99, map seq 99, disjoint
value pools.

- total **164**: instance_validity 112, state_reconstruction
  26, typed_edit 26
- yangson drops: 0 (first generation run dropped 3 — the
  ipsec top-level security-association lifetime holdout pool
  had copied the profile class's 120..2592000 values
  ("424242") over this class's 120..86400 range; the pool was
  corrected to "42424" / SRTE pair ("42424", "50000"), the
  batch was regenerated before any commit, and the corrected
  run is clean — disclosed here, no labels were relabeled)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v36 train/dev files, parts_v3–
  parts_v36, holdout-v3–v36, held_out_v3, bench v1) passed
  before writing: 0 dropped. Two nameless ipsec enum classes
  (df-bit, fragmentation) needed holdout companions /
  an unused member ("copy") to stay disjoint — see
  gen_corpus_v37.py `_special_cases`.
- independent verification: `verify_v37_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs
  all other files, yangson re-validation of every instance,
  independent apply-check): **164 checked, 0 errors** (first
  run clean)

Note: `gen_corpus_v37.py`, `verify_v37_holdout.py`,
`verify_v37_iv.py`, `verify_v37_srte.py` and
`verify_v37_common.py` were written after the plan commit
37db8e0 and are committed with this batch (same as v20–v36);
no v37 generation preceded the plan commit. One generator
correction during bring-up: the map duplicate-key class's
source path is the pair's `seq` key-leaf fact (the `name`
key leaf has no wide pyang fact — it sits under choice
variants), disclosed in the generator.

## Batch 2 — IV crypto rest-of-tree (2026-12-03)

Generator: `gen_corpus_v37.py iv_crypto_rest`. The plan §1
rotation: 30 range classes × 8 (two rounds over the train
name/value domains; round B bads carry a companion leaf so
prompts stay distinct) + 16 enum/pattern special classes × 4
+ 10 duplicate-key special classes × 4.

- generated **336** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v37: **0 dropped**
- final **336**: instance_validity 336; verdicts invalid 164 /
  valid 172; splits train 324 / dev 12
- independent verification `verify_v37_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v37, holdout-marker
  exclusion, yangson re-validation of every instance):
  **336 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE crypto rest-of-tree (2026-12-03)

Generator: `gen_corpus_v37.py srte_crypto_rest`. 26 templates
(plan §3: 22 set templates + add/remove ipsec profile +
add/remove dynamic-map) × 4 variants × SR/TE pair, over the
v4 transparent-path applier as the apply-check.

- generated **208** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v37 + the IV part:
  **0 dropped**
- final **208**: state_reconstruction 104, typed_edit 104;
  splits train 198 / dev 10
- independent verification `verify_v37_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v37 and the IV part,
  holdout-marker exclusion, yangson validity of every
  before/after state, independent apply-check): **208
  checked, 0 errors** (first run clean); holdout-v37
  re-verified in the same session: **164 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 in the committed batches (the 3
  pre-commit holdout drops from the first generation run
  were a disclosed value-pool error, corrected and
  regenerated before commit — batch 1 note)
- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0,
  SR/TE 0)
- ambiguous-schema exclusions: none new; the plan §1
  exclusions (union-typed leaves as arbitrated values,
  must/when-bearing facts, unqualified members, the
  crypto-map subtree with no simple classes, the pki
  server duplicate-key class whose list is max-elements 1)
  were excluded at plan time, never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — IV/SR/TE
  depth only per plan (PV NO_RENDERER; RS deferred to v38)

## Finalize (2026-12-03)

`gen_corpus_v37.py finalize` assembled the IV part (336)
and SR/TE part (208) into `train_v37_additions.jsonl`
(**522**) and `dev_v37_additions.jsonl` (**22**) and wrote
`manifest_v37_addendum.json`. By family: train = IV 324,
SR 99, TE 99; dev = IV 12, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v36
set + v37 train/dev additions): **74,965 raw / 39,629
normalized** (of 154,052 / 68,248 eligible; 74,965 raw =
97.3% of the 77,026-path 50% goal) — **+9/+9** over v36's
74,956 / 39,620: a handful of rest-of-tree leaves are first
evidenced by IV/SR/TE instance states rather than PM
records; the tranche's gain is depth, not breadth, as the
plan predicted.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v37 (gated in-generator; independently verified by
verify_v37_iv.py / verify_v37_srte.py / verify_v37_holdout.py).
Git freeze check: since the v36 coverage commit 1bbf967,
only v37 files were created — no v1–v36 corpus file,
generator, or the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries
predate this build and are unrelated).

Corpus totals after v37: **train 81,768 + 522 = 82,290**;
dev (incl. base) 3,575 + 22 = 3,597; holdouts 3,780 + 164
(v37) = 3,944.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v37 the crypto tree's named
rest-of-tree subtrees have IV/SR/TE depth; RS profiles over
them are the v38 frontier, alongside the probed-GO headroom
classes listed in the plan §1 (second-pass depth in this
same tree). The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this
VM, same as v4–v36).
