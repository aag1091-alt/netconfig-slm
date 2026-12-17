# Corpus v369 build log — LANE C staging (RS, router-tree tail v90 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V369_PLAN.md` (written BEFORE any v369
generation). RS-only tranche over the v90 ground (the 36 tail
trees) — the residue pass over ALL range classes remaining after
the era RS pass (v91), under the CURRENT selection rule (single
non-union range, width >= 6, not previously RS-covered;
key-target and choice-case classes COUNT as eligible — the era
plain-only convention NOT applied). STAGING MODE: nothing was
written to `yang-learn/corpus/` and no git commit/push was made;
the coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v369probe/)

- derive_v369.py replicates the gen_corpus_v90.classes() filter
  over the pyang wide-facts cache (the v361/v364 wide-facts-cache
  fallback; chain flags are not needed under the current rule),
  including the v90 plan §1 scoped-module filter applied via each
  cached fact's source (defining) module against
  scoped-library.json (64 modules): 120 candidates before the
  scoped filter, 85 scoped candidates in the 36 chosen trees,
  NO_GO = 18 (parsed from gen_corpus_v90.py), PRE_EXCLUDED = 2
  (`/native/l2tp-class/cookie/size`,
  `/native/mab/request/format/attribute/one/groupsize/size` —
  range forms the established _values_for derivation cannot
  build), 65 classes = 40 range / 25 enumeration, matching the
  v90 plan §1 derivation (85 candidates, 65 GO / 18 NO-GO + 2
  PRE_EXCLUDED). The coordinator's ~54-class inventory estimate
  is superseded by this machine-checked count of 65 ground
  classes.
- Era RS coverage parsed from gen_corpus_v91.py P_* constants:
  25 distinct paths (24 rules; the P292 pair rule counts both of
  its leaves), all 25 present in the v90 table.
- Remaining range classes: 15. Eligible under the current rule:
  15 (boot 1, eap 1, energywise 1, fabric 1, iox 1,
  l2vpn-config 1, network-clock 5, network-policy-v2 2,
  sampler 1, switch 1). Rule-excluded: 0 — no remaining class
  is multi-range/union and none has width < 6.
- 15 rules x 15 = 225 RS records <= ~2,000 bound: NOT split.
- After this tranche the v90 ground's eligible RS supply is
  EXHAUSTED under the current rule (25 v91 + 15 here = 40 of 40
  range classes RS-covered; the 25 enumeration classes keep
  their v90 IV/SR/TE depth only).
- The two network-clock MFR leaves are numeric choice-case
  leaves of the network-clock tree (already IV-covered in v90),
  NOT MFR-subinterface leaves; PCS_PARENT_MUST is untouched and
  RS records build no instance state.
- Profiles allocated NEW from P1879 per the tranche brief
  (on-disk highest P1863; parallel lanes also allocate from
  P1861 — coordinator renumbers at integration): train
  P1879–P1882 (4 profiles: 4+4+4+3 rules = 15 rules), holdout
  P1883/P1884, sequential, no gaps.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 4 / floor 4 / multiple 4 / exactly 3
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range. Train specs (kind, threshold):
  boot enable-break switch cap 10; eap pac-ttl floor 280000000;
  energywise udp port multiple of 1000; fabric truncated
  threshold exactly 5; iox switch cap 10; l2vpn-config
  destination service-instance-id floor 3200; network-clock
  input-source-list CEM-ACR multiple of 100; network-clock
  input-source-list Loopback exactly 1073741823; network-clock
  input-source-list MFR cap 1288490188; network-clock
  input-source CEM-ACR floor 102; network-clock input-source
  MFR multiple of 1000; network-policy voice-signaling cos
  exactly 3; network-policy voice-signaling vlan-id cap 2456;
  sampler random out-of floor 13108; switch number multiple
  of 5. Holdout profiles re-predicate train classes 0–7 with
  the NEXT predicate type (P1883 over classes 0–3, P1884 over
  classes 4–7), different thresholds and question values.

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1883/P1884
   only, split held_out_v369, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_tail_residue: generated 225, deduped 0, final 225;
   verdicts allowed 136 / not_allowed 89; splits train 210 /
   dev 15 (quota 15; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 3 groups x 5 = 15).
3. finalize (staging): train_v369_additions.jsonl 210;
   dev_v369_additions.jsonl 15; manifest_v369_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v369_rs.py: 225 checked, 0 errors (profile set
  {P1879, P1880, P1881, P1882}; zero prompt overlap vs every
  prior corpus file and staged holdout-v369; every verdict
  re-evaluated from the prompt text by
  verify_v369_common.evaluate_rs).
- verify_v369_holdout.py: 120 checked, 0 errors (split field,
  reservation P1883/P1884 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief): corpus v364 complete; train
238,199 / dev 15,490 / holdouts 49,577. RS-only depth over
leaves already evidenced in v90 — coverage expected flat; NOT
recomputed in this staging tranche (coordinator confirms at
integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
