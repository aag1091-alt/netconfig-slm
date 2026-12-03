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
