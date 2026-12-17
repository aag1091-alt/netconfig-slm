# Corpus v354 build log — LANE A staging (RS, ospfv3-under-Port-channel v188 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V354_PLAN.md` (written BEFORE any v354
generation). RS-only tranche over the v188 ospfv3-under-Port-channel
ground — the residue pass over ALL range classes remaining after the
era RS pass (v189), under the CURRENT selection rule (single
non-union range, width >= 6, not previously RS-covered; key-target
and choice-case classes COUNT as eligible — the era subset
convention NOT applied). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v354probe/)

- derive_v354.py takes the v188 classes() table from
  probe_v186_result.json (the v186 yangson arbitration GO list,
  reused as the v188 ground per the v188 plan) filtered to the
  ospfv3 subtree: 103 classes = 99 range / 4 enumeration, matching
  the v188 plan §1 / v189 derivation counts and the frontier
  inventory exactly. Every class re-verified present in the pyang
  wide-facts cache with type identical to the probe table and
  must/when-free: 0 mismatches (the wide-facts-cache fallback of
  the v345/v349 derivations).
- Era RS coverage parsed from gen_corpus_v189.py P_[A-Z]
  constants: 24 distinct paths, all 24 present in the v188 table.
- Remaining range classes: 75. Eligible under the current rule:
  75. Rule-excluded: 0 — every remaining type text is a single
  range clause and the narrowest remaining range (the 0..100 /
  1..100 weight and percent leaves) has width 99 >= 6.
- 75 rules x 15 = 1,125 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supply of the v188
  ospfv3-under-Port-channel ground is EXHAUSTED under the current
  rule (24 v189 + 75 here = 99 of 99 range classes RS-covered;
  the 4 enumeration classes keep their v188 IV/SR/TE depth only).
  The ip-under-Port-channel fallback supply (v192 ground) was
  NOT taken — the ospfv3 supply was not exhausted before this
  pass, and this pass exhausts it.
- Profiles allocated from the on-disk highest committed profile
  P1680 (corpus-scanned 2026-12-16): train P1681–P1699
  (19 profiles: 18 x 4 rules + 1 x 3 rules = 75 rules), holdout
  P1700/P1701.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 19 / floor 19 / multiple 19 / exactly 18
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1700/P1701
   only, split held_out_v354, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_portchannelospf_residue: generated 1,125, deduped 0, final
   1,125; verdicts allowed 676 / not_allowed 449; splits train
   1,050 / dev 75 (quota 75, realized exactly).
3. finalize (staging): train_v354_additions.jsonl 1,050;
   dev_v354_additions.jsonl 75; manifest_v354_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v354_rs.py: 1,125 checked, 0 errors (profile set
  P1681–P1699; zero prompt overlap vs every prior corpus file
  and staged holdout-v354; every verdict re-evaluated from the
  prompt text by verify_v354_common.evaluate_rs).
- verify_v354_holdout.py: 120 checked, 0 errors (split field,
  reservation P1700/P1701 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated; verified after holdout generation and again
  after the RS part landed).

## Baseline / coverage

Baseline (per tranche brief, verified): v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v188 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).
Corpus total after v354 (once the coordinator integrates):
train 230,534 / dev 14,920 / holdouts 48,377.

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
