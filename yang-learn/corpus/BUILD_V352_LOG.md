# Corpus v352 build log — LANE C staging (RS, VirtualPortGroup interface-native + ucse interface-native combined small supplies, FULL pass under the CURRENT selection rule) — STAGED

Plan: `CORPUS_V352_PLAN.md` in this staging dir (written BEFORE
any v352 generation; staged, not committed by this lane — the
coordinator copies the staged files into the repo, re-runs the
overlap checker against the full on-disk corpus, and commits in
version order). RS-only tranche over TWO combined small
supplies (small-supply exception): VirtualPortGroup
interface-native (ground v236, first RS pass v237 over 24 of 39
range classes; 8 remaining eligible) and ucse interface-native
(ground v242, first RS pass v243 over 24 of 47 range classes;
10 remaining eligible). Hand-authored deployment profiles
P1652–P1656 train, P1657/P1658 holdout, each rule a declarative
predicate over one of the 18 selected range classes, 15
questions per rule, verdicts computed by the in-generator
predicate and re-evaluated independently by fresh checker
code. Method: pyang facts only, fresh reserved holdout first
with zero overlap, independent verification per batch, $0
spend, no training, no Hugging Face publishing, NO dashboard /
coverage refresh (staging mode). Derivation (probe_light352.py
in hidden_files/v352probe/, ONE supply per probe process;
wide-facts-cache fallback — the selection rule replicated over
the ground tranches' machine-checked probe outputs, every
candidate re-verified against the cached wide facts and ground
records, ALL_REM_FACTS_OK True for both supplies):
VirtualPortGroup 57 native classes (39 range / 18 enum), 24
RS-used by v237 (AST-extracted), 15 remaining candidates, 8
eligible, 7 excluded (cos-value2–8 typedef-chain types with two
range clauses — not single ranges, the v349 metric-type
precedent); ucse 68 native classes (47 range / 21 enum), 24
RS-used by v243 (AST-extracted), 23 remaining candidates, 10
eligible, 13 excluded (the same 7 cos typedef-chain classes +
6 private-vlan union-range classes). Inventory note: the
coordinator's advance inventory estimated ~7 / ~14 remaining
eligible; the machine-checked derivation finds 8 / 10 (plan
§1). Shape: 18 eligible leaves fill four standard 4-rule train
profiles plus one 2-rule tail profile (P1656), so this tranche
is 18 rules x 15 = 270 RS records and the holdout keeps the
standard 2 profiles x 4 rules x 15 = 120 records — no leaf
reused in train and no ineligible leaf admitted to pad it.
After this tranche both supplies' eligible RS supply is
EXHAUSTED under the current rule (VirtualPortGroup 32 of 39
range classes RS-covered; ucse 34 of 47; excluded classes stay
rule-excluded, enumeration classes keep their ground IV/SR/TE
depth, deferred protocol subtrees untouched).

Baseline: train 226,454 / dev 14,620 / holdouts 47,777;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v352 (generated FIRST)

Generator: `gen_corpus_v352.py holdout` (in
hidden_files/v352probe/). Reservations: profiles P1657/P1658 only.

- generated **120**: RS 120 (P1657 60 / P1658 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v352
- independent verification `verify_v352_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed and after finalize: 120 checked, 0 errors)

## Batch 2 — RS (`rs_vpg_ucse`)

Generator: `gen_corpus_v352.py rs_vpg_ucse`. Profiles
P1652–P1656.

- generated **270**; prompt dedupes **0**
- final **270**: splits train 250 / dev 20 (exactly the split
  predicted in plan §3 for quota 18); verdicts allowed 156 /
  not_allowed 114
- independent verification `verify_v352_rs.py`: **270
  checked, 0 errors** (first run clean; re-verified after
  finalize: 270 checked, 0 errors)
- holdout re-verified after the train part landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v236/v242 classes()
  tables, re-verified against the cached wide facts)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +250 / dev +20; holdout-v352 120
- corpus total after v352 (once the coordinator integrates):
  **train 226,704** / dev 14,640 / holdouts 47,897
- coverage (strict, v3_coverage.py accounting): before v352
  75,194 raw / 39,780 normalized -> expected after v352
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v236/v242; 97.6%
  of the 77,026 goal). NOT recomputed in this staging tranche
  (no coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 18 further classes, reported as such.
- manifest: staging `manifest_v352_addendum.json`
- staged files: CORPUS_V352_PLAN.md, BUILD_V352_LOG.md,
  manifest_v352_addendum.json, train_v352_additions.jsonl,
  dev_v352_additions.jsonl, holdout_v352.jsonl (plus the
  intermediate part parts_v352/rs_vpg_ucse.jsonl in
  hidden_files/v352probe/)
- MILESTONE: with v352 the VirtualPortGroup interface-native
  ground has RS depth over 32 of its 39 range classes
  cumulatively (24 in v237, 8 here; the 7 cos-value2–8
  typedef-chain classes stay rule-excluded) and the ucse
  interface-native ground has RS depth over 34 of its 47 range
  classes cumulatively (24 in v243, 10 here; the 7 cos
  typedef-chain classes and 6 private-vlan union-range classes
  stay rule-excluded); the eligible RS supply of both grounds
  under the current selection rule is EXHAUSTED. Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  L2LISP-subinterface / MFR-subinterface never touched;
  reserved pools stay holdout-only; no training launched in
  this generation tranche, $0 spend.
