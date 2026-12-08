# Corpus v142 build log — DEPTH tranche 139 (IV + SR/TE, ipv6-under-TwoHundredGigE only)

Plan: `yang-learn/CORPUS_V142_PLAN.md` (commit 0f4b89c3, committed
BEFORE any v142 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v134 deferred the protocol-under-TwoHundredGigE
subtrees; ospfv3 landed in v136/v137, isis in v138/v139, ip in
v140/v141; this tranche takes the fourth and last deferred
subtree, ipv6. RS is deferred to v143 (the v140→v141 pattern).

Generator: `gen_corpus_v142.py` (adapted from gen_corpus_v140.py;
disclosed adaptations in CORPUS_V142_PLAN.md §3:
SCOPE_SUBTREE ip → ipv6, v140 → v142, tranche 137 → 139, holdout IP
10.140.0.1 → 10.142.0.1, frozen range v1–v139 → v1–v141, RS
deferral v141 → v143, finalize base-file set extended with the
v140–v141 additions, part names iv_200ip/srte_200ip →
iv_200ipv6/srte_200ipv6, id prefixes vc_140/scen140 → vc_142/scen142,
assertions 35 classes / 27 SR-TE-eligible → 12 classes /
11 SR-TE-eligible). The NO_GO set is carried unchanged from
gen_corpus_v140.py (the v134 probe's 61-class TwoHundredGigE
set, verified identical by AST comparison before generation).
The adapted generator was diffed against gen_corpus_v140.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/count changes above.
The class derivation was run pre-generation as a confirmation
count on 2026-12-07: exactly 12 classes (10 range / 2
enumeration), 11 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v134 probe (the v132 FiftyGigabitEthernet set after list-type
normalization, including the GO ospf/process/instance class);
the generator asserts 12 / 11. One generator fix disclosed: the
first adaptation pass double-suffixed the part names
(`iv_200ipv6v6` / `srte_200ipv6v6`) via a repeated substring
replacement; the first IV invocation failed on the batch-key
lookup before any record was written, the names were corrected
to `iv_200ipv6` / `srte_200ipv6`, and batch 2 was committed with
the corrected generator — no labels or data changed (holdout,
generated before the fix attempt, uses no part names and was
unaffected).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 141,422 / dev 7,423 / holdouts 21,743; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v142 (generated FIRST)

Generator: `gen_corpus_v142.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.142.0.1 only.

- generated **46**: IV 24 + SR 11 + TE 11
- yangson drops **0**; prompt-overlap drops **0**
- final **46**: IV 24 / SR 11 / TE 11, split held_out_v142 —
  exactly the v132 holdout shape (12 classes, 11 SR/TE-eligible)
- independent verification `verify_v142_holdout.py`: **46
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v142.py`, `verify_v142_holdout.py`,
`verify_v142_iv.py`, `verify_v142_srte.py` and
`verify_v142_common.py` were written after the plan commit
0f4b89c3 and are committed with this batch (same as v20–v141
practice); no v142 generation preceded the plan commit.

## Batch 2 — IV (`iv_200ipv6`)

Generator: `gen_corpus_v142.py iv_200ipv6`. All 12 classes.

- generated **98**; yangson drops **0**; prompt dedupes **0**
- final **98**: valid 54 / invalid 44; splits train 72 / dev 26
  (dev quota 26 assigned by whole scenario groups, the v4
  assign_splits behaviour — v132's identical 98-record set
  realized train 71 / dev 27; the one-record split shift is the
  quota grouping over the TwoHundredGigE class order, counts
  and verdicts are otherwise identical in shape)
- independent verification `verify_v142_iv.py`: **98 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **46 checked, 0 errors**

## Batch 3 — SR/TE (`srte_200ipv6`)

Generator: `gen_corpus_v142.py srte_200ipv6`. 11 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **88**; yangson drops **0**; prompt dedupes **0**
- final **88**: state_reconstruction 44 / typed_edit 44;
  splits train 62 / dev 26 — exactly 11 eligible × 4 variants × 2
  (identical to v132)
- independent verification `verify_v142_srte.py`: **88 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v143; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v142.py finalize` assembled the IV part (98) and the
SR/TE part (88) into `train_v142_additions.jsonl` (**134**) and
`dev_v142_additions.jsonl` (**52**) and wrote
`manifest_v142_addendum.json`. By family: train = IV 72 / SR 31 /
TE 31; dev = IV 26 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v141 set
+ v142 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v141**, the usual depth
pattern: every IV/SR/TE target leaf was already evidenced by
earlier tranches, so this tranche adds depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v142 (gated in-generator; independently verified by
verify_v142_holdout.py / verify_v142_iv.py / verify_v142_srte.py,
all 0 errors). Git freeze check: the v142 commits (plan
0f4b89c3, batches 33ce3360 / 4c64b3b4 / 14e54b47 and this
finalize) touch only v142 files — no v1–v141 corpus file,
generator, or the scoped library was modified (the interleaved
corrected-snapshot commit a00bcffd is separate parent work, not
part of this tranche).

Corpus totals after v142: **train 141,422 + 134 = 141,556**;
dev 7,423 + 52 = 7,475; holdouts 21,743 + 46 = 21,789.

MILESTONE: with v142 the ipv6-under-TwoHundredGigE subtree has
IV/SR/TE depth (12 classes), and with it every protocol subtree
deferred in v134 is built (ospfv3 v136/v137, isis v138/v139, ip
v140/v141, ipv6 v142). Next frontiers: RS profiles over the
ipv6-under-TwoHundredGigE classes (v143), the other interface
list types, cross-family compositions tranche 2+, or the held
B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
