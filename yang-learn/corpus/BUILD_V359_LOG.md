# Corpus v359 build log — LANE B staging (RS, TWO supplies: ip-under-Vlan v222 ground residue + router l2vpn v63 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V359_PLAN.md` (written BEFORE any v359
generation). RS-only tranche over two grounds — the residue
pass over ALL range classes remaining after the era RS passes
(v223 for ip-under-Vlan, v64 for router l2vpn), under the
CURRENT selection rule (single non-union range, width >= 6,
not previously RS-covered; key-target and choice-case classes
COUNT as eligible — the era plain-only convention NOT
applied). STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v359probe/, one supply per probe process)

- Supply A (ip-under-Vlan): derive_v359a.py runs the v222
  derivation itself (derive_v222.py in-memory transformation
  of gen_corpus_v216.py; real pyang chain-loaded classes() —
  NO wide-facts-cache fallback needed for this supply):
  exactly 35 classes (35 range / 0 enumeration), matching the
  v222 plan. Era RS coverage parsed from gen_corpus_v223.py
  P_* constants: 24 distinct paths, all 24 present in the v222
  table. Remaining range classes: 11. Eligible under the
  current rule: 11. Excluded: 0.
  DISCREPANCY vs brief, disclosed: the brief stated 10
  remaining eligible / 1 width<6 excluded. The machine-checked
  derivation finds no width<6 class among the 11 remaining —
  the sole width<6 class in the whole v222 ground is igmp
  version (uint8 range 1..3), already RS-covered by v223.
  Per the brief's FULL-SUPPLY + machine-checked-derivation
  instructions all 11 were taken; the coordinator may drop
  the extra rule's 15 records at integration if its count
  stands. After this tranche the ip-under-Vlan eligible RS
  supply is EXHAUSTED under the current rule (24 + 11 = 35
  of 35 range classes).
- Supply B (router l2vpn): derive_v359b.py replicates the
  gen_corpus_v63.classes() filter over the pyang wide-facts
  cache (the v345/v349/v353/v357 wide-facts-cache fallback;
  chain flags are not needed under the current rule): 120
  classes = 65 range / 55 enumeration, matching the v63 plan
  §1 derivation (120 GO). Era RS coverage parsed from
  gen_corpus_v64.py P_* constants: 34 distinct paths, all 34
  present in the v63 table. Remaining range classes: 31.
  Eligible under the current rule: 31. Excluded: 0. After
  this tranche the l2vpn eligible RS supply is EXHAUSTED
  under the current rule (34 + 31 = 65 of 65 range classes;
  55 enumeration classes keep v63 IV depth only).
- Combined: 42 rules x 15 = 630 RS records <= ~2,000 bound:
  NOT split.
- Profiles allocated from the on-disk highest committed
  profile P1786 (verified by corpus-wide scan): train
  P1805–P1815 (11 profiles: supply A P1805–P1807 = 4+4+3
  rules; supply B P1808–P1815 = 7x4 + 1x3 rules), holdout
  P1816/P1817.
- Rule design: predicate rotates cap/floor/multiple/exactly
  by combined class index (supply A 0–10, supply B 11–41;
  cap 11 / floor 11 / multiple 10 / exactly 10 realized);
  multiple->cap fallbacks: 0. Every tested value inside the
  base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles
   P1816/P1817 only (P1816 = first 4 supply-A leaves, P1817 =
   first 4 supply-B leaves, each re-predicated with the next
   predicate type, different threshold and question values),
   split held_out_v359, overlap_dropped 0 (gated in-generator
   against every prior corpus file).
2. rs_v359_residue: generated 630, deduped 0, final 630;
   verdicts allowed 380 / not_allowed 250; splits train 585 /
   dev 45 (quota 42; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 9 groups x 5 = 45).
3. finalize (staging): train_v359_additions.jsonl 585;
   dev_v359_additions.jsonl 45; manifest_v359_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v359_rs.py: 630 checked, 0 errors (profile set
  P1805–P1815; zero prompt overlap vs every prior corpus file
  and staged holdout-v359; every verdict re-evaluated from the
  prompt text by verify_v359_common.evaluate_rs).
- verify_v359_holdout.py: 120 checked, 0 errors (split field,
  reservation P1816/P1817 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v222/v63 — coverage expected flat; NOT
recomputed in this staging tranche (coordinator confirms at
integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
