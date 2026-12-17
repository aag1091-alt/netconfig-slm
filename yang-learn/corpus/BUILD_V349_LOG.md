# Corpus v349 build log — LANE D staging (RS, router OSPFv3 v55 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V349_PLAN.md` (written BEFORE any v349
generation). RS-only tranche over the v55 OSPFv3 ground — the
residue pass over ALL range classes remaining after the era RS
pass (v56), under the CURRENT selection rule (single non-union
range, width >= 6, not previously RS-covered; key-target and
choice-case classes COUNT as eligible — the era plain-only
convention NOT applied). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v349probe/)

- derive_v349.py replicates the gen_corpus_v55.classes() filter
  over the pyang wide-facts cache (the v345 wide-facts-cache
  fallback; chain flags are not needed under the current rule):
  222 classes = 168 range / 54 enumeration, matching the v55
  plan §1 derivation (589 candidates − 367 NO-GO − 4 v5-used).
- Era RS coverage parsed from gen_corpus_v56.py P_* constants:
  34 distinct paths, all 34 present in the v55 table.
- Remaining range classes: 134. Eligible under the current rule:
  132. Rule-excluded: 2 — the two
  `address-family/ipv{4,6}/unicast/default-information/originate/metric-type`
  classes, whose type text carries two range clauses
  (`ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2`),
  i.e. not a single range (width 1 would also fail the >= 6 rule).
- 132 rules x 15 = 1,980 RS records <= ~2,000 bound: NOT split.
- After this tranche the v55 OSPFv3 eligible RS supply is
  EXHAUSTED under the current rule (34 + 132 = 166 of 168 range
  classes; 54 enumeration classes keep v55 IV depth only).
- Profiles allocated from the on-disk highest committed profile
  P1550: train P1613–P1614 (33 x 4 rules), holdout P1615/P1616.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (33 of each kind realized); multiple->cap
  fallbacks: 0. Every tested value inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1615/P1616
   only, split held_out_v349, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_ospfv3_residue: generated 1,980, deduped 0, final 1,980;
   verdicts allowed 1,188 / not_allowed 792; splits train 1,845 /
   dev 135 (quota 132; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 27 groups x 5 = 135).
3. finalize (staging): train_v349_additions.jsonl 1,845;
   dev_v349_additions.jsonl 135; manifest_v349_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v349_rs.py: 1,980 checked, 0 errors (profile set
  P1613–P1614; zero prompt overlap vs every prior corpus file
  and staged holdout-v349; every verdict re-evaluated from the
  prompt text by verify_v349_common.evaluate_rs).
- verify_v349_holdout.py: 120 checked, 0 errors (split field,
  reservation P1615/P1616 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v345 complete; train
223,259 / dev 14,380 / holdouts 47,297; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v55 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
