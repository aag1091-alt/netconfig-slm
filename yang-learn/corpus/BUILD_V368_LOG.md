# Corpus v368 build log — LANE D staging (RS, v88-ground errdisable + pnp + system + mac + service-template + mac-address-table + username residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V368_PLAN.md` (written BEFORE any v368
generation). RS-only tranche over the v88-ground trees, in the
brief's order. STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v368probe/)

- derive_v368.py replicates the v88 ground generator's
  classes() filter over the pyang wide-facts cache (the
  v345/v349/v353/v357/v361/v363 wide-facts-cache fallback;
  chain flags are not needed under the current rule),
  including the _values_for PRE_EXCLUDED replication.
- Ground (v88): 51 candidates before NO-GO, NO-GO = 6,
  PRE_EXCLUDED = 3 (`/native/mac/address-table/aging-time/
  aging-time-list/val`, `/native/mac/address-table/aging-time/
  val`, `/native/system/mtu/routing`), 42 classes = 36 range /
  6 enumeration, matching the v88 plan §1 derivation. The
  unverified ~54-class inventory estimate is NOT confirmed —
  the machine-checked ground total is 42.
- Era RS coverage parsed from gen_corpus_v89.py P_* constants:
  25 distinct paths, all 25 present in the v88 table.
  Remaining range classes: 11. Eligible under the current
  rule: **11**. Rule-excluded: 0 — every remaining range class
  is a single non-union range with width >= 6 (two of the 11
  are key-target classes, eligible under the current rule).
- Per-tree remaining: errdisable 2 (pagp-flap max-flaps/time),
  mac-address-table 3 (learning vlan id, learning vlan module,
  limit bdomain number), pnp 3 (https host/ipv4/ipv6 ports),
  system 3 (the three switch-number classes); mac 0,
  service-template 0, username 0 — those trees' range classes
  were fully covered by v89 and derive to 0 here.
- 11 rules x 15 = 165 RS records <= ~2,000 bound: NOT split.
- After this tranche the eligible RS supply of the v88 grounds
  is EXHAUSTED under the current rule (25 v89 + 11 here = 36
  of 36 range classes RS-covered; enumeration classes keep
  their v88 IV depth only).
- Profiles allocated per the tranche brief from P1874 (the
  brief's stated current on-disk highest profile is P1860;
  parallel lanes also allocate from P1874 — the coordinator
  renumbers at integration): train P1874–P1876 (3 profiles:
  2 x 4 rules + 1 x 3 rules = 11 rules, the v358/v360
  partial-last-profile precedent), holdout P1877/P1878.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 3 / floor 3 / multiple 3 / exactly 2
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1877/P1878
   only, split held_out_v368, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_v88grounds_residue: generated 165, deduped 0, final 165;
   verdicts allowed 100 / not_allowed 65; splits train 150 /
   dev 15 (quota 11; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. finalize (staging): train_v368_additions.jsonl 150;
   dev_v368_additions.jsonl 15; manifest_v368_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v368_rs.py: 165 checked, 0 errors (profile set
  P1874–P1876; zero prompt overlap vs every prior corpus file
  and staged holdout-v368; every verdict re-evaluated from the
  prompt text by verify_v368_common.evaluate_rs).
- verify_v368_holdout.py: 120 checked, 0 errors (split field,
  reservation P1877/P1878 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v363 complete; train
238,144 / dev 15,485 / holdouts 49,457; coverage 75,194 raw /
39,780 normalized (97.6%). RS-only depth over leaves already
evidenced in v88 — coverage expected flat; NOT recomputed in
this staging tranche (coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
