# Corpus v167 build log — DEPTH tranche 164 (RS, ospfv3-under-AppGigabitEthernet profiles)

Plan: yang-learn/CORPUS_V167_PLAN.md (commit 2346d852a, committed
BEFORE any v167 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-08): train 156,014 / dev 8,422 /
holdouts 25,953; coverage strict 75,147 raw / 39,775 normalized
(97.5% of the 77,026 goal).

Generator `gen_corpus_v167.py` and verifiers `verify_v167_common.py`,
`verify_v167_holdout.py`, `verify_v167_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v166
practice); no v167 generation preceded the plan commit. The generator
is adapted from gen_corpus_v157.py (the ospfv3-under-FastEthernet
RS tranche): FastEthernet → AppGigabitEthernet in all paths, profile ids
P583–P588 train / P589/P590 holdout, part rs_feospf → rs_ageospf,
finalize base-file set extended through v166, validation-method
list extended with v157–v165, blocker text updated with the v164
probe's 63 NO-GO AppGigabitEthernet classes; the adapted generator
was diffed against gen_corpus_v157.py (normalizing the renamed
tokens) before any generation — only the intended token, tranche,
precedent-list and finalize base-set changes differ. The 24 rule
leaves were re-verified before generation against the v166
classes() derivation (103 classes; all 24 paths present, ranges
identical to the plan §1 values).

## Batch 1 — holdout-v167 (`holdout`)

Generator: `gen_corpus_v167.py holdout`. Profiles P589/P590 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v167`
- independent verification `verify_v167_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_ageospf`)

Generator: `gen_corpus_v167.py rs_ageospf`. Profiles P583–P588.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127 (identical counts to v157's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v167_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v166; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v167.py finalize` assembled the RS part (360) into
`train_v167_additions.jsonl` (**335**) and
`dev_v167_additions.jsonl` (**25**) and wrote
`manifest_v167_addendum.json`. By family: all revised_schema.

Strict coverage (v3_coverage.py accounting, file set = v166 set
+ v167 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v166**, the usual depth
pattern: every ospfv3-under-AppGigabitEthernet leaf in scope was
already direct-evidenced, so this tranche adds RS depth, not
new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v167 (gated in-generator; independently verified by
verify_v167_holdout.py / verify_v167_rs.py, all 0 errors;
holdout re-verified after finalize: 120 checked, 0 errors).
Git freeze check: the v167 commits (plan 2346d852a, batches
0d181a480 / 784da9b57 and this finalize) touch only v167 files —
no v1–v166 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v167: **train 156,014 + 335 = 156,349**;
dev 8,422 + 25 = 8,447; holdouts 25,953 + 120 = 26,073.

MILESTONE: with v167 the ospfv3-under-AppGigabitEthernet subtree
has full IV/SR/TE/RS depth (RS over 24 of the 99 range classes,
mirroring v157's ospfv3-under-FastEthernet). Next frontiers:
the remaining deferred protocol-under-AppGigabitEthernet
subtrees (isis, then ip/ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
