# Corpus v367 build log — LANE B staging (RS, router archive+exception+memory+process+scheduler+service v86/v87 supply residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V367_PLAN.md` (written BEFORE any v367
generation). RS-only tranche over the six-tree router supply.
STAGING MODE: nothing was written to `yang-learn/corpus/` and
no git commit/push was made; the coordinator integrates,
re-checks overlap vs the full corpus, and commits.

## Derivation (machine-checked, hidden_files/v367probe/)

- derive_v367.py replicates the gen_corpus_v86.classes()
  filter over the pyang wide-facts cache (the v345/v349/v353/
  v357/v361/v363 wide-facts-cache fallback; chain flags are
  not needed under the current rule).
- Supply — archive + exception + memory + process + scheduler
  + service (ground v86, RS pass v87): 55 candidates before
  NO_GO (archive 4, buffers 19, exception 2, memory 5, process
  15, scheduler 4, service 6 — the v86 classes() filter also
  probed the sibling buffers tree), NO_GO = 17 (all buffers),
  PRE_EXCLUDED = 2 (both buffers:
  `/native/buffers/fastswitching/initial` and
  `/native/buffers/fastswitching/permanent`), 36 classes =
  35 range / 1 enumeration, matching the v86 plan §1 derivation.
  The six chosen trees contribute all 36 GO classes (archive 4,
  exception 2, memory 5, process 15, scheduler 4, service 6;
  buffers contribute 0). Era RS coverage parsed from
  gen_corpus_v87.py P_* constants: 25 distinct paths, all 25
  present in the v86 table (archive 3, exception 2, memory 5,
  process 5, scheduler 4, service 6). Remaining range classes:
  10. Eligible under the current rule: **10**. Rule-excluded:
  0 — every remaining range class is a single non-union range
  with width >= 6.
- Per-ground remaining eligible: archive **0**, exception **0**,
  memory **0**, process **10**, scheduler **0**, service **0**.
  The five 0-eligible grounds are fully RS-covered by v87
  (archive 3 of 3 range, exception 2 of 2, memory 5 of 5,
  scheduler 4 of 4, service 6 of 6) and contribute no records;
  nothing was padded. The 10 remaining match exactly the 10
  process cpu-threshold range leaves the v87 plan §1/§5
  disclosed as not used in v87 train. The coordinator inventory
  estimate of ~57 classes is superseded by this count (36
  ground classes, 10 remaining eligible).
- 10 rules x 15 = 150 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supply of this ground is
  EXHAUSTED under the current rule (25 v87 + 10 here = 35 of
  35 range classes RS-covered; the 1 enumeration class keeps
  its v86 IV depth only).
- Profiles allocated per the tranche brief from P1869 (the
  brief's stated current on-disk highest profile is P1860;
  parallel lanes also allocate from P1869 — the coordinator
  renumbers at integration): train P1869–P1871 (3 profiles:
  2 x 4 rules + 1 x 2 rules = 10 rules, the v358/v360
  partial-last-profile precedent), holdout P1872/P1873.
  Sequential, no gaps: P1869–P1873.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 3 / floor 3 / multiple 2 / exactly 2
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1872/P1873
   only, split held_out_v367, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_sys_residue: generated 150, deduped 0, final 150;
   verdicts allowed 92 / not_allowed 58; splits train 140 /
   dev 10 (quota 10; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 2 groups x 5 = 10).
3. finalize (staging): train_v367_additions.jsonl 140;
   dev_v367_additions.jsonl 10; manifest_v367_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v367_rs.py: 150 checked, 0 errors (profile set
  P1869–P1871; zero prompt overlap vs every prior corpus file
  and staged holdout-v367; every verdict re-evaluated from the
  prompt text by verify_v367_common.evaluate_rs).
- verify_v367_holdout.py: 120 checked, 0 errors (split field,
  reservation P1872/P1873 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v363 complete; train
238,144 / dev 15,485 / holdouts 49,457; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v86 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
