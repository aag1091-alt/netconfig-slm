# Corpus v97 build log — DEPTH tranche 95 (IV + SR/TE, /native/interface/GigabitEthernet/isis only)

Plan: `yang-learn/CORPUS_V97_PLAN.md` (commit 5afa850c, committed
BEFORE any v97 generation). Built 2026-12-05 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. RS deferred to v98 (the v95→v96 pattern).

Generator: `gen_corpus_v97.py` (adapted from gen_corpus_v95.py;
disclosed adaptations: class filter narrowed to subtree `isis`
only, holdout IP 10.97.0.1, v97 ids/groups/origins, finalize
base-file set extended with the v95/v96 additions; the chain
builder, the unqualified-`interface` encoding (_qkey),
_values_for, VARIANT_CTXS, the NO_GO set and the per-part dev
quota of 26 are unchanged from v93/v95).

Baseline (counted on disk 2026-12-05, manifest accounting):
train 117,496 / dev 5,649 / holdouts 14,705; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v93 re-probe (unqualified-`interface` encoding, 736
  instances over the 368-class GigabitEthernet slice) arbitrated
  304 GO / 64 NO-GO / 1 PRE_EXCLUDED; GO by subtree included
  isis 42, DEFERRED in v93 and scoped to this tranche.
- Pre-generation confirmation count (the generator's own class
  derivation, same filter as the probe, run 2026-12-05):
  **42 classes (24 range / 18 enumeration), 0 PRE_EXCLUDED** —
  exactly the probe count. SR/TE-eligible by the established
  rule: **24**. The generator asserts 42 / 24.

## Batch 1 — holdout-v97 (generated FIRST)

Generator: `gen_corpus_v97.py holdout`. Reservations: interface
name 1/0/24 only, holdout IP 10.97.0.1 (plus disjoint holdout
value pools).

- IV 84 + SR 23 + TE 23 = **130** records, split held_out_v97
- yangson drops: IV **0**; SR/TE **2** (after 2 — one pair, see
  the drops note below); prompt-overlap drops **0**
- independent verification `verify_v97_holdout.py` (fresh code:
  split field, reservation tokens, no train-context name, zero
  overlap vs prior files, yangson re-validation, SR/TE
  apply-check): **130 checked, 0 errors** (first run clean;
  re-verified after the train parts landed: 130 checked,
  0 errors)

Note: `gen_corpus_v97.py`, `verify_v97_holdout.py`,
`verify_v97_iv.py`, `verify_v97_srte.py` and
`verify_v97_common.py` were written after the plan commit
5afa850c and are committed with this batch (same as v20–v96
practice); no v97 generation preceded the plan commit.

## Batch 2 — IV (`iv_gi`)

Generator: `gen_corpus_v97.py iv_gi`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: valid 157 / invalid 132; splits train 262 / dev 27
- independent verification `verify_v97_iv.py`: **289 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_gi`)

Generator: `gen_corpus_v97.py srte_gi`. 24 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **192**; yangson drops **8** (after 8 — see the
  drops note below); prompt dedupes **0**
- final **184**: state_reconstruction 92 / typed_edit 92;
  splits train 158 / dev 26
- independent verification `verify_v97_srte.py` (incl.
  independent apply-check): **184 checked, 0 errors** (first
  run clean)

## Drops note — the authentication-lan mode/options class (disclosed)

All 10 yangson drops in this build (2 holdout + 8 train SR/TE)
come from the same single class,
`isis/isis-lan/authentication-lan/authentication/mode/options`
(enumeration {md5, text}): yangson rejects the SR/TE after-state
for every scenario of this class (its op is `set`, so every
after-state carries the leaf in the chain-built form), so all
4 train variant pairs and the 1 holdout pair were DROPPED —
never relabeled, never padded (the v93 probe arbitrated this
class GO on IV-style instances, and its IV records in this build
are unaffected, drops 0). The class keeps IV depth only within
SR/TE scope; the remaining 23 eligible classes have full SR/TE
depth.

## Drops summary (whole build)

- yangson drops: holdout IV 0, holdout SR/TE 2, IV 0, SR/TE 8
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v98; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v97.py finalize` assembled the parts (IV 289 +
SR/TE 184) into `train_v97_additions.jsonl` (**420**) and
`dev_v97_additions.jsonl` (**53**) and wrote
`manifest_v97_addendum.json`. By family: train = IV 262, SR 79,
TE 79; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v96 set +
v97 train/dev additions; v92 added no files): **75,111 raw /
39,775 normalized** (of 154,052 / 68,248 eligible; 75,111 raw =
97.5% of the 77,026-path 50% goal) — **flat vs v96**, the usual
depth pattern: every isis-under-Gi leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v97 (gated in-generator; independently verified by
verify_v97_holdout.py / verify_v97_iv.py / verify_v97_srte.py,
all 0 errors). Git freeze check: since the v96 coverage commit
c84e29e7, only the v97 plan, generator, verifiers and v97 corpus
files were created — no v1–v96 corpus file, generator, or the
scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and yang-learn/tinker-*
entries predate or are unrelated to this build).

Corpus totals after v97: **train 117,496 + 420 = 117,916**;
dev (incl. base) 5,649 + 53 = 5,702; holdouts 14,705 + 130
(v97) = 14,835.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, and for the 64 NO-GO GigabitEthernet
classes of the v93 plan §1), VRF_DEF_MUST, NO_RENDERER for PV
on the new families. Next frontiers: RS profiles over the v97
range classes (v98), the remaining deferred protocol-under-Gi
subtrees (ip, then ipv6 under-Gi), the other interface list
types, cross-family compositions, or the held B1 library
extension. The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v96).
