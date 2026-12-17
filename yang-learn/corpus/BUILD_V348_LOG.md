# Corpus v348 build log — LANE C staging (RS, Loopback combined small supplies: isis-under-Loopback FULL pass + ip-under-Loopback SECOND/FINAL pass) — STAGED

Plan: `CORPUS_V348_PLAN.md` in this staging dir (written BEFORE
any v348 generation; staged, not committed by this lane — the
coordinator copies the staged files into the repo, re-runs the
overlap checker against the full on-disk corpus, and commits in
version order). RS-only tranche over TWO combined small
Loopback supplies (small-supply exception): isis-under-Loopback
(ground v230, never RS-touched; 1 range class) and
ip-under-Loopback (ground v231, first RS pass v232 over 24 of
35 range classes; 11 remaining). Hand-authored deployment
profiles P1577–P1579 train, P1580/P1581 holdout, each rule a
declarative predicate over one of the 12 selected range
classes, 15 questions per rule, verdicts computed by the
in-generator predicate and re-evaluated independently by fresh
checker code. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
$0 spend, no training, no Hugging Face publishing, NO
dashboard / coverage refresh (staging mode). Derivation
(probe_light.py in hidden_files/v348probe/, one supply per
probe process; the full classes() re-run was OOM-killed under
parallel-lane contention and the derivation was split into
light processes replicating the selection rule over the ground
tranches' machine-checked classes() outputs, every candidate
re-verified against the cached wide facts and ground records,
ALL_REM_FACTS_OK True for both supplies): isis 4 classes
(1 range / 3 enum), 0 RS-used, 1 remaining eligible, 0
excluded; ip 35 classes (35 range / 0 enum), 24 RS-used by
v232 (AST-extracted), 11 remaining eligible, 0 excluded.
Inventory note: the supply's only width<6 class (igmp version
1..3) was already RS-covered by v232, so the remaining set is
11, not 10 — 24 + 11 = 35 (plan §1). Shape: 12 eligible leaves
fill three standard 4-rule train profiles (the isis leaf
shares P1577 with three ip leaves so every profile targets
distinct leaves), so this tranche is 12 rules x 15 = 180 RS
records and the holdout keeps the standard 2 profiles x 4
rules x 15 = 120 records — no leaf reused in train and no
ineligible leaf admitted to pad it. After this tranche both
supplies' eligible RS supply is EXHAUSTED under the current
rule (isis 1 of 1 range classes; ip 35 of 35 range classes).

Baseline: train 223,259 / dev 14,380 / holdouts 47,297;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v348 (generated FIRST)

Generator: `gen_corpus_v348.py holdout` (in
hidden_files/v348probe/). Reservations: profiles P1580/P1581 only.

- generated **120**: RS 120 (P1580 60 / P1581 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v348
- independent verification `verify_v348_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed and after finalize: 120 checked, 0 errors)

## Batch 2 — RS (`rs_loopback_isis_ip`)

Generator: `gen_corpus_v348.py rs_loopback_isis_ip`. Profiles
P1577–P1579.

- generated **180**; prompt dedupes **0**
- final **180**: splits train 165 / dev 15 (exactly the split
  predicted in plan §3 for quota 12); verdicts allowed 114 /
  not_allowed 66
- independent verification `verify_v348_rs.py`: **180
  checked, 0 errors** (first run clean; re-verified after
  finalize: 180 checked, 0 errors)
- holdout re-verified after the train part landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v230/v231 classes()
  tables, re-verified against the cached wide facts)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +165 / dev +15; holdout-v348 120
- corpus total after v348 (once the coordinator integrates):
  **train 223,424** / dev 14,395 / holdouts 47,417
- coverage (strict, v3_coverage.py accounting): before v348
  75,194 raw / 39,780 normalized -> expected after v348
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v230/v231; 97.6%
  of the 77,026 goal). NOT recomputed in this staging tranche
  (no coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 12 further classes, reported as such.
- manifest: staging `manifest_v348_addendum.json`
- staged files: CORPUS_V348_PLAN.md, BUILD_V348_LOG.md,
  manifest_v348_addendum.json, train_v348_additions.jsonl,
  dev_v348_additions.jsonl, holdout_v348.jsonl (plus the
  intermediate part parts_v348/rs_loopback_isis_ip.jsonl in
  hidden_files/v348probe/)
- MILESTONE: with v348 the isis-under-Loopback ground has RS
  depth over its only range class (1 of 1; the 3 enumeration
  classes keep their v230 IV depth), and the ip-under-Loopback
  ground has RS depth over all 35 of its range classes
  cumulatively (24 in v232, 11 here); the eligible RS supply
  of both grounds under the current selection rule is
  EXHAUSTED. Blockers unchanged (B1, VRF_DEF_MUST,
  PCS_PARENT_MUST, NO_RENDERER); L2LISP-subinterface /
  MFR-subinterface never touched; reserved pools stay
  holdout-only; no training launched in this generation
  tranche, $0 spend.
