# Corpus v350 build log — LANE A staging (RS, Port-channel interface-native v186 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V350_PLAN.md` (written BEFORE any v350
generation). RS-only tranche over the v186 Port-channel
interface-native ground — the residue pass over ALL range classes
remaining after the era RS pass (v187), under the CURRENT
selection rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes COUNT
as eligible — the era subset convention NOT applied). STAGING
MODE: nothing was written to `yang-learn/corpus/` and no git
commit/push was made; the coordinator integrates, re-checks
overlap vs the full corpus, and commits.

## Derivation (machine-checked, hidden_files/v350probe/)

- derive_v350.py takes the v186 classes() table from
  probe_v186_result.json (the v186 yangson arbitration GO list)
  filtered to the interface-native subtrees: 106 classes = 79
  range / 27 enumeration (191 protocol-subtree GO classes
  ospfv3/isis/ip/ipv6 deferred per the v186 plan), matching the
  v186 plan §1 / v187 derivation counts. Every class re-verified
  present in the pyang wide-facts cache with type identical to
  the probe table and must/when-free: 0 mismatches (the
  wide-facts-cache fallback of the v345/v349 derivations).
- Era RS coverage parsed from gen_corpus_v187.py P_* constants
  (BASE resolved): 25 distinct paths, all 25 present in the
  v186 table.
- Remaining range classes: 54. Eligible under the current rule:
  36. Rule-excluded: 18 — 17 with two range clauses in the type
  text (11 ios-types cos/exp derived-type leaves
  `range 0..7 -> uint8 range 0..7`; 6 private-vlan union leaves
  `uint16 range 2..1001 | 1006..4094`), i.e. not single ranges,
  and 1 width-excluded
  (`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`, uint8
  0..5, width 5 < 6 — the same leaf yangson dropped in full in
  v186). The frontier inventory's ~38-class estimate is
  superseded by this machine-checked 36.
- Note: the eligible set includes the `backup/interface/MFR`
  and `uplink-extension/interface/MFR` leaves — Port-channel
  backup/uplink target leaves of the v186 ground, NOT the
  MFR-subinterface list (never touched; PCS_PARENT_MUST stands).
- 36 rules x 15 = 540 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supply of the v186
  Port-channel interface-native ground is EXHAUSTED under the
  current rule (25 v187 + 36 here = 61 of 79 range classes
  RS-covered; the 18 rule-excluded classes and the 27
  enumeration classes keep their v186 IV/SR/TE depth only).
- Profiles allocated from the on-disk highest committed profile
  P1616 (grep-verified over the corpus jsonl files): train
  P1617–P1625 (9 x 4 rules), holdout P1626/P1627.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (9 of each kind realized); multiple->cap
  fallbacks: 0. Every tested value inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1626/P1627
   only, split held_out_v350, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_portchannel_residue: generated 540, deduped 0, final 540;
   verdicts allowed 324 / not_allowed 216; splits train 500 /
   dev 40 (quota 36; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 8 groups x 5 = 40).
3. finalize (staging): train_v350_additions.jsonl 500;
   dev_v350_additions.jsonl 40; manifest_v350_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v350_rs.py: 540 checked, 0 errors (profile set
  P1617–P1625; zero prompt overlap vs every prior corpus file
  and staged holdout-v350; every verdict re-evaluated from the
  prompt text by verify_v350_common.evaluate_rs).
- verify_v350_holdout.py: 120 checked, 0 errors (split field,
  reservation P1626/P1627 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated; verified after holdout generation and again
  after the RS part landed).

## Baseline / coverage

Baseline (per tranche brief, verified): v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v186 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).
Corpus total after v350 (once the coordinator integrates):
train 226,954 / dev 14,660 / holdouts 47,897.

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
