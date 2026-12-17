# Corpus v357 build log — LANE D staging (RS, flow rest-of-tree v59 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V357_PLAN.md` (written BEFORE any v357
generation). RS-only tranche over the v59 flow rest-of-tree
ground — the residue pass over ALL range classes remaining after
the era RS pass (v60), under the CURRENT selection rule (single
non-union range, width >= 6, not previously RS-covered;
key-target and choice-case classes COUNT as eligible — the era
plain-only convention NOT applied). STAGING MODE: nothing was
written to `yang-learn/corpus/` and no git commit/push was made;
the coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v357probe/)

- derive_v357.py replicates the gen_corpus_v59.classes() filter
  over the pyang wide-facts cache (the v345/v349/v353
  wide-facts-cache fallback; chain flags are not needed under the
  current rule): 158 classes = 147 range / 11 enumeration,
  matching the v59 plan §1 derivation (158 candidates, NO_GO
  empty).
- Era RS coverage parsed from gen_corpus_v60.py P_* constants:
  34 distinct paths, all 34 present in the v59 table.
- Remaining range classes: 113. Eligible under the current rule:
  113. Rule-excluded: 0 — every remaining range class is a single
  non-union range with width >= 6.
- 113 rules x 15 = 1,695 RS records <= ~2,000 bound: NOT split.
- After this tranche the v59 flow rest-of-tree eligible RS supply
  is EXHAUSTED under the current rule (34 + 113 = 147 of 147
  range classes; 11 enumeration classes keep v59 IV depth only).
- Profiles allocated from the on-disk highest committed profile
  P1680: train P1756–P1784 (29 profiles: 28 x 4 rules + 1 x 1
  rule = 113 rules), holdout P1785/P1786.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 29 / floor 28 / multiple 28 / exactly 28
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1785/P1786
   only, split held_out_v357, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_flow_residue: generated 1,695, deduped 0, final 1,695;
   verdicts allowed 1,018 / not_allowed 677; splits train 1,580 /
   dev 115 (quota 113; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 23 groups x 5 = 115).
3. finalize (staging): train_v357_additions.jsonl 1,580;
   dev_v357_additions.jsonl 115; manifest_v357_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v357_rs.py: 1,695 checked, 0 errors (profile set
  P1756–P1784; zero prompt overlap vs every prior corpus file
  and staged holdout-v357; every verdict re-evaluated from the
  prompt text by verify_v357_common.evaluate_rs).
- verify_v357_holdout.py: 120 checked, 0 errors (split field,
  reservation P1785/P1786 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v59 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
