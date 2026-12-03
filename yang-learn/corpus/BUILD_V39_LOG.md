# Corpus v39 build log — DEPTH tranche 37 (IV + SR/TE, crypto headroom)

Plan: `yang-learn/CORPUS_V39_PLAN.md` (committed before
generation, 3d831c6). IV + SR/TE depth over the probed-GO
headroom classes the v37 plan (§1) arbitrated but left out of
the v37 rotation (the v34 AAA-headroom precedent, applied to
crypto); RS deferred to v40 (v37→v38 pattern). Method: pyang
facts only, yangson verdicts only, fresh reserved holdout first
with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend,
no training.

Baseline: train 82,625 / dev 3,622 / holdouts 4,064; coverage
74,965 raw / 39,629 normalized (97.3% of the 77,026 goal).

Pre-generation probes (plan §1): 218 yangson instances over all
54 candidate classes (40 range + 14 enum/pattern), 0 failures —
every bad value rejected at the expected node, every valid
value accepted. One builder-map addition was required: the
gdoi replay-time leaf lives inside the `sa/ipsec` list (key
`sequence`, ctx field `gdseq`).

## Batch 1 — Holdout-v39 (2026-12-03)

Generator: `gen_corpus_v39.py holdout`. IV + SR/TE from
reserved material only (plan §2): -HOLDOUT names, policy
number 99, dynamic-map sequence 99, map seq 99, gdoi sa
sequence 99, disjoint value pools; nameless top-level enum
classes use a third bogus string plus the unused member or a
companion leaf (v37 mechanism).

- total **156**: instance_validity 108, state_reconstruction
  24, typed_edit 24
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v38
  train/dev files, parts_v3–parts_v38, holdout-v3–v38, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v39_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs
  all other files, yangson re-validation of every instance,
  independent apply-check): **156 checked, 0 errors** (first
  run clean)

Note: `gen_corpus_v39.py`, `verify_v39_holdout.py`,
`verify_v39_iv.py`, `verify_v39_srte.py` and
`verify_v39_common.py` were written after the plan commit
3d831c6 and are committed with this batch (same as v20–v38);
no v39 generation preceded the plan commit.

## Batch 2 — IV crypto headroom (2026-12-03)

Generator: `gen_corpus_v39.py iv_crypto_headroom`. The plan §1
rotation: 40 range classes (two rounds over the train
name/value domains; round B bads carry a companion leaf so
prompts stay distinct) + 14 enum/pattern special classes × 4.

- generated **356** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v39: **0 dropped**
- final **356**: instance_validity 356; verdicts invalid 168 /
  valid 188; splits train 340 / dev 16
- independent verification `verify_v39_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v39, holdout-marker
  exclusion, yangson re-validation of every instance):
  **356 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE crypto headroom (2026-12-03)

Generator: `gen_corpus_v39.py srte_crypto_headroom`. 24 set
templates (plan §3) × 4 variants × SR/TE pair, over the v4
transparent-path applier as the apply-check.

- generated **192** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v39 + the IV part:
  **0 dropped**
- final **192**: state_reconstruction 96, typed_edit 96;
  splits train 182 / dev 10
- independent verification `verify_v39_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v39 and the IV part,
  holdout-marker exclusion, yangson validity of every
  before/after state, independent apply-check): **192
  checked, 0 errors** (first run clean); holdout-v39
  re-verified in the same session: **156 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches (holdout 0, IV 0,
  SR/TE 0 — every intended label confirmed)
- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0,
  SR/TE 0)
- ambiguous-schema exclusions: none new; the plan §1 NO-GO
  classes (union-typed leaves as arbitrated values,
  choice-variant duplicate facts, leaf-list identifier facts,
  the ipsec top-level lifetime/days fact whose pyang range
  has no establishable upper bound, must/when-bearing facts,
  unqualified members, the crypto-map subtree, the pki
  server duplicate-key class) were excluded at plan time,
  never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — IV/SR/TE
  depth only per plan (PV NO_RENDERER; RS deferred to v40)

## Finalize (2026-12-03)

`gen_corpus_v39.py finalize` assembled the IV part (356) and
SR/TE part (192) into `train_v39_additions.jsonl` (**522**)
and `dev_v39_additions.jsonl` (**26**) and wrote
`manifest_v39_addendum.json`. By family: train = IV 340,
SR 91, TE 91; dev = IV 16, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v38
set + v39 train/dev additions): **74,970 raw / 39,634
normalized** (of 154,052 / 68,248 eligible; 74,970 raw =
97.3% of the 77,026-path 50% goal) — **+5/+5** over v38's
74,965 / 39,629: a handful of headroom leaves are first
evidenced by IV/SR/TE instance states rather than PM records;
the tranche's gain is depth, not breadth, as the plan
predicted.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v39 (gated in-generator; independently verified by
verify_v39_iv.py / verify_v39_srte.py / verify_v39_holdout.py).
Git freeze check: since the v38 coverage commit 134d614,
only v39 files were created — no v1–v38 corpus file,
generator, or the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v39: **train 82,625 + 522 = 83,147**;
dev (incl. base) 3,622 + 26 = 3,648; holdouts 4,064 + 156
(v39) = 4,220.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v39 every probed-GO class on the v37
§1 map (rotation + headroom) has IV/SR/TE depth; RS profiles
over the headroom classes are the v40 frontier. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer
file absent on this VM, same as v4–v38).
