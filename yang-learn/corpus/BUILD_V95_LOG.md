# Corpus v95 build log — DEPTH tranche 93 (IV + SR/TE, /native/interface/GigabitEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V95_PLAN.md` (081e4047, committed BEFORE
any v95 generation). Built 2026-12-05 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing
direction as clarified 2026-12-02: dataset generation runs freely;
the ONLY thing held is model TRAINING ($0 spend, no paid jobs, no
Hugging Face publishing). Codex acts as coordinator/reviewer on
the Muse Board; generation never waits on the board. RS deferred
to v96 (the v93→v94 pattern).

Generator: `gen_corpus_v95.py` (adapted from gen_corpus_v93.py;
disclosed adaptations: class filter narrowed to subtree
`ospfv3` only, holdout IP 10.95.0.1, v95 ids/groups/origins;
the chain builder, the unqualified-`interface` encoding (_qkey),
_values_for, VARIANT_CTXS, the NO_GO set and the per-part dev
quota of 26 are unchanged from v93).

Baseline (counted on disk 2026-12-05, manifest accounting):
train 115,807 / dev 5,571 / holdouts 14,253; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v93 re-probe (unqualified-`interface` encoding, 736
  instances over the 368-class GigabitEthernet slice) arbitrated
  304 GO / 64 NO-GO / 1 PRE_EXCLUDED; GO by subtree included
  ospfv3 103, DEFERRED in v93 and scoped to this tranche.
- Pre-generation confirmation count (the generator's own class
  derivation, same filter as the probe): **103 classes (99 range
  / 4 enumeration), 0 PRE_EXCLUDED** — exactly the probe count.
  SR/TE-eligible by the established rule: **67** (all range; of
  the 36 ineligible, 35 carry a choice/case ancestor and 4 are
  single-member enumerations, 3 classes in both sets; all 4
  enumeration classes are ineligible). The generator asserts
  103 / 67.

## Batch 1 — holdout-v95 (generated FIRST)

Generator: `gen_corpus_v95.py holdout`. Reservations: interface
name 1/0/24 only, holdout IP 10.95.0.1 (plus disjoint holdout
value pools).

- IV 206 + SR 63 + TE 63 = **332** records, split held_out_v95
  (IV verdicts: valid 103 / invalid 103)
- yangson drops: IV **0**; SR/TE **8** (before 2 / after 6 —
  4 scenarios × SR+TE pairs, see the drops note below);
  prompt-overlap drops **0**
- independent verification `verify_v95_holdout.py` (fresh code:
  split field, reservation tokens, no train-context name, zero
  overlap vs prior files, yangson re-validation, SR/TE
  apply-check): **332 checked, 0 errors** (first run clean)

## Batch 2 — IV (`iv_gi`)

Generator: `gen_corpus_v95.py iv_gi`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: valid 499 / invalid 404; splits train 876 / dev 27
- independent verification `verify_v95_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_gi`)

Generator: `gen_corpus_v95.py srte_gi`. 67 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  see the drops note below); prompt dedupes **0**
- final **504**: state_reconstruction 252 / typed_edit 252;
  splits train 478 / dev 26
- independent verification `verify_v95_srte.py` (incl. independent
  apply-check): **504 checked, 0 errors** (first run clean)

## Drops note — the multi-area-id-cost/cost classes (disclosed)

All 40 yangson drops in this build (8 holdout + 32 train SR/TE)
come from the same four classes, the `multi-area-id-cost/cost`
leaf (uint32 range 1..65535) under four ospfv3 parents
(ospfv3/, ospfv3/process-id/, ospfv3/process-id/ipv4/,
ospfv3/process-id/ipv6/): yangson rejects any chain state whose
`multi-area-id-cost` list entry omits the `cost` leaf, so every
SR/TE scenario whose before state (add op, 1 class) or after
state (unset op, 3 classes) omits the leaf was DROPPED — never
relabeled, never padded (the v93 probe arbitrated these classes
GO on IV-style instances, which always carry a cost value; their
IV records in this build are unaffected, drops 0). The four
classes keep IV depth only within SR/TE scope; the remaining 63
eligible classes have full SR/TE depth.

## Drops summary (whole build)

- yangson drops: holdout IV 0, holdout SR/TE 8, IV 0, SR/TE 32
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v96; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v95.py finalize` assembled the parts (IV 903 +
SR/TE 504) into `train_v95_additions.jsonl` (**1,354**) and
`dev_v95_additions.jsonl` (**53**) and wrote
`manifest_v95_addendum.json`. By family: train = IV 876, SR 239,
TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v94 set +
v95 train/dev additions; v92 added no files): **75,111 raw /
39,775 normalized** (of 154,052 / 68,248 eligible; 75,111 raw =
97.5% of the 77,026-path 50% goal) — **flat vs v94**, the usual
depth pattern: every ospfv3-under-Gi leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v95 (gated in-generator; independently verified by
verify_v95_holdout.py / verify_v95_iv.py / verify_v95_srte.py,
all 0 errors). Git freeze check: since the v94 coverage commit
c2c49353, only the v95 plan, generator, verifiers and v95 corpus
files were created (plus unrelated intervening commits by other
work streams) — no v1–v94 corpus file, generator, or the scoped
library was touched by this build (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and yang-learn/tinker-*
entries predate or are unrelated to this build).

Corpus totals after v95: **train 115,807 + 1,354 = 117,161**;
dev (incl. base) 5,571 + 53 = 5,624; holdouts 14,253 + 332
(v95) = 14,585.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, and for the 64 NO-GO GigabitEthernet
classes of the v93 plan §1), VRF_DEF_MUST, NO_RENDERER for PV
on the new families. Next frontiers: RS profiles over the v95
range classes (v96), the remaining deferred protocol-under-Gi
subtrees (isis, then ip/ipv6 under-Gi), the other interface list
types, cross-family compositions, or the held B1 library
extension. The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v94).
