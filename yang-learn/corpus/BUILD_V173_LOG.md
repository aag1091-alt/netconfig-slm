# Corpus v173 build log — DEPTH tranche 170 (RS, ipv6-under-AppGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V173_PLAN.md` (commit 52b8446b6, committed
BEFORE any v173 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v172 completed IV/SR/TE depth over the
ipv6-under-AppGigabitEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v163's
ipv6-under-FastEthernet RS tranche with the list type changed.
With v173, every protocol subtree deferred in v164 (ospfv3, isis,
ip, ipv6 under AppGigabitEthernet) is complete and the
AppGigabitEthernet interface-type map is at full depth. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v173.py` (adapted from gen_corpus_v163.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
9 rule-leaf paths, profile ids P607–P612 train / P613/P614
holdout continuing the global sequence, part name rs_feipv6 →
rs_ageipv6, scenario-group prefixes rs163/hrs163 → rs173/hrs173,
finalize base-file set extended with the v163–v172 additions,
v173 ids/groups/origins, supply references v162 → v172, tranche
160 → 170, blockers text updated with the v164 probe's 63 NO-GO
AppGigabitEthernet classes, validation-method list extended with
v163–v171). Rule predicates, thresholds and question values are
carried from v163 unchanged — the 9 leaves were re-verified in
the v172 `classes()` table 2026-12-09 before generation: all
present (derivation re-run this run: exactly 11 classes, 9
range / 2 enumeration; the 9 rule-leaf paths are exactly the
v172 range set — ranges identical to the v163 §1 values after
list-type normalization), all range kind, must/when-free by the
v172 class filter. The adapted generator was diffed against
gen_corpus_v163.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. No generator bring-up fixes
were needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 158,031 / dev 8,656 / holdouts 26,609; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v173 (generated FIRST)

Generator: `gen_corpus_v173.py holdout`. Reservations: profiles
P613/P614 only — never in any train/dev record (asserted
in-generator).

- generated **120 final**: RS 120 (split held_out_v173)
- prompt-overlap drops: **0**
- independent verification `verify_v173_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v173.py`, `verify_v173_holdout.py`,
`verify_v173_rs.py` and `verify_v173_common.py` were written
after the plan commit 52b8446b6 and are committed with this batch
(same as v20–v172 practice).

## Batch 2 — RS ipv6-AppGigabitEthernet (profiles P607–P612)

Generator: `gen_corpus_v173.py rs_ageipv6`.

- generated **360**, prompt dedupes dropped **0** → **360 final**
  RS records (train 335 / dev 25 by the quota-24 split rule)
- verdicts: allowed 227 / not_allowed 133
- independent verification `verify_v173_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the RS
  batch landed: **120 checked, 0 errors**

## Finalize

- additions: train +335 / dev +25; holdout-v173 120
- corpus total after v173: **train 158,366** / dev 8,681 /
  holdouts 26,729
- coverage (strict, v3_coverage.py): before v173 75,154 raw /
  39,775 normalized → after v173 additions **75,154 raw /
  39,775 normalized** (flat by design — every RS rule-target leaf
  was already evidenced by v172; 97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v173_addendum.json`
- git freeze check: no v1–v172 corpus file modified by this
  build (all v173 work in new files)
- MILESTONE: with v173 the ipv6-under-AppGigabitEthernet subtree
  has full IV/SR/TE/RS depth, every protocol subtree deferred in
  v164 is complete, and the AppGigabitEthernet interface-type
  map is at full depth. Next frontiers: the remaining interface
  list types (same method), cross-family compositions tranche
  2+, or the held B1 library extension. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
