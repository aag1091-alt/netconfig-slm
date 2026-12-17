# Corpus v364 build log — LANE C staging (RS, domain + hw-module + redundancy v78 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V364_PLAN.md` (written BEFORE any v364
generation). RS-only tranche over the v78 ground (domain,
hw-module and redundancy trees) — the residue pass over ALL
range classes remaining after the era RS pass (v79), under the
CURRENT selection rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes COUNT
as eligible — the era plain-only convention NOT applied).
STAGING MODE: nothing was written to `yang-learn/corpus/` and
no git commit/push was made; the coordinator integrates,
re-checks overlap vs the full corpus, and commits.

## Derivation (machine-checked, hidden_files/v364probe/)

- derive_v364.py replicates the gen_corpus_v78.classes() filter
  over the pyang wide-facts cache (the v361 wide-facts-cache
  fallback; chain flags are not needed under the current rule):
  58 candidates before NO_GO, NO_GO = 7 (parsed from
  gen_corpus_v78.py), 51 classes = 38 range / 13 enumeration,
  matching the v78 plan §1 derivation (58 probed, 51 GO / 7
  NO-GO). Per tree: domain 17 (12 range / 5 enum), hw-module 17
  (12 range / 5 enum), redundancy 17 (14 range / 3 enum). The
  coordinator's ~54-class inventory estimate is superseded by
  this machine-checked count of 51.
- Era RS coverage parsed from gen_corpus_v79.py P_* constants:
  33 distinct paths, all 33 present in the v78 table.
- Remaining range classes: 5. Eligible under the current rule:
  4 (domain 1, hw-module 2, redundancy 1). Rule-excluded: 1 —
  `/native/redundancy/application/redundancy/group/id` (uint8
  range 1..2, width 1 < 6). No remaining class is multi-range
  or union.
- 4 rules x 15 = 60 RS records <= ~2,000 bound: NOT split.
- After this tranche the v78 ground's eligible RS supply is
  EXHAUSTED under the current rule (33 v79 + 4 here = 37 of 38
  range classes RS-covered; the width<6 class and the 13
  enumeration classes keep their v78 IV depth only).
- Profiles allocated NEW from P1861 per the tranche brief
  (on-disk highest P1844; parallel lanes also allocate from
  P1861 — coordinator renumbers at integration): train P1861
  (1 profile x 4 rules = 4 rules), holdout P1862/P1863,
  sequential, no gaps.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 1 / floor 1 / multiple 1 / exactly 1
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range. Train specs: domain
  traffic-class-ageout interval cap 39323; hw-module switch
  breakout end-port floor 26; hw-module switch breakout
  start-port multiple of 10; redundancy md5 key-string timeout
  exactly 16383. Holdout profiles re-predicate the 4 train
  leaves with the next predicate type (P1862) and the type two
  steps ahead (P1863), different thresholds and question values.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1862/P1863
   only, split held_out_v364, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_dhr_residue: generated 60, deduped 0, final 60; verdicts
   allowed 36 / not_allowed 24; splits train 55 / dev 5 (quota
   4; scenario groups are 5-question blocks, so the realized
   dev count is the first whole groups in hash order — 1 group
   x 5 = 5).
3. finalize (staging): train_v364_additions.jsonl 55;
   dev_v364_additions.jsonl 5; manifest_v364_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v364_rs.py: 60 checked, 0 errors (profile set {P1861};
  zero prompt overlap vs every prior corpus file and staged
  holdout-v364; every verdict re-evaluated from the prompt text
  by verify_v364_common.evaluate_rs).
- verify_v364_holdout.py: 120 checked, 0 errors (split field,
  reservation P1862/P1863 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief): corpus v361 complete; train
237,544 / dev 15,440 / holdouts 49,217. RS-only depth over
leaves already evidenced in v78 — coverage expected flat; NOT
recomputed in this staging tranche (coordinator confirms at
integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
