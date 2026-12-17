# Corpus v353 build log — LANE D staging (RS, router OSPF v57 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V353_PLAN.md` (written BEFORE any v353
generation). RS-only tranche over the v57 router-OSPF ground — the
residue pass over ALL range classes remaining after the era RS
pass (v58), under the CURRENT selection rule (single non-union
range, width >= 6, not previously RS-covered; key-target and
choice-case classes COUNT as eligible — the era plain-only
convention NOT applied). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v353probe/)

- derive_v353.py replicates the gen_corpus_v57.classes() filter
  over the pyang wide-facts cache (the v345/v349 wide-facts-cache
  fallback; chain flags are not needed under the current rule):
  165 classes = 114 range / 51 enumeration, matching the v57
  plan §1 derivation (338 candidates − 172 NO-GO − 1 v4-used).
- Era RS coverage parsed from gen_corpus_v58.py P_* constants:
  34 distinct paths, all 34 present in the v57 table.
- Remaining range classes: 80. Eligible under the current rule:
  79. Rule-excluded: 1 — the
  `ospf/process-id/default-information/originate/metric-type`
  class, whose type text carries two range clauses
  (`ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2`),
  i.e. not a single range (width 1 would also fail the >= 6 rule).
- 79 rules x 15 = 1,185 RS records <= ~2,000 bound: NOT split.
- After this tranche the v57 router-OSPF eligible RS supply is
  EXHAUSTED under the current rule (34 + 79 = 113 of 114 range
  classes; 51 enumeration classes keep v57 IV depth only).
- Profiles allocated from the on-disk highest committed profile
  P1616: train P1659–P1678 (20 profiles: 19 x 4 rules + 1 x 3
  rules = 79 rules), holdout P1679/P1680.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 20 / floor 20 / multiple 20 / exactly 19
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1679/P1680
   only, split held_out_v353, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_ospf_residue: generated 1,185, deduped 0, final 1,185;
   verdicts allowed 712 / not_allowed 473; splits train 1,105 /
   dev 80 (quota 79; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 16 groups x 5 = 80).
3. finalize (staging): train_v353_additions.jsonl 1,105;
   dev_v353_additions.jsonl 80; manifest_v353_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v353_rs.py: 1,185 checked, 0 errors (profile set
  P1659–P1678; zero prompt overlap vs every prior corpus file
  and staged holdout-v353; every verdict re-evaluated from the
  prompt text by verify_v353_common.evaluate_rs).
- verify_v353_holdout.py: 120 checked, 0 errors (split field,
  reservation P1679/P1680 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v57 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
