# Corpus v362 build log — LANE A staging (RS, router CTS v69 ground [0 eligible] + router monitor v72 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V362_PLAN.md` (written BEFORE any v362
generation). RS-only tranche over two router-tree grounds, taken
in order. STAGING MODE: nothing was written to
`yang-learn/corpus/` and no git commit/push was made; the
coordinator integrates, re-checks overlap vs the full corpus,
and commits.

## Derivation (machine-checked, hidden_files/v362probe/, one supply per process)

- Supply 1 — CTS (ground v69, era RS v70), derive_v362.py cts
  (derive_cts_out.txt, selected_v362_cts.json): replicates the
  gen_corpus_v69.classes() filter over the pyang wide-facts
  cache: 42 candidates before NO_GO, NO_GO = 11, 31 classes =
  20 range / 11 enumeration, matching the v69 plan §1 derivation
  (42 probed, 31 GO / 11 NO-GO). Era RS coverage parsed from
  gen_corpus_v70.py P_* constants: 20 distinct paths, all 20
  present in the v69 table. Remaining range classes: 0.
  Eligible under the current rule: **0**. Rule-excluded
  remaining: **0** — every CTS range class is already
  RS-covered by v70, so the CTS eligible RS supply is
  EXHAUSTED and NO CTS records were generated in this tranche
  (proceed-to-supply-2-only, per the tranche brief).
- Supply 2 — monitor (ground v72, era RS v73), derive_v362.py
  monitor (derive_monitor_out.txt, selected_v362_monitor.json):
  replicates the gen_corpus_v72.classes() filter over the
  pyang wide-facts cache: 81 candidates before NO_GO,
  NO_GO = 3, 78 classes = 68 range / 10 enumeration, matching
  the v72 plan §1 derivation (81 probed, 78 GO / 3 NO-GO). Era
  RS coverage parsed from gen_corpus_v73.py P_* constants: 34
  distinct paths, all 34 present in the v72 table. Remaining
  range classes: 34. Eligible under the current rule: **30**.
  Rule-excluded remaining: **4** —
  `/native/monitor/session/destination/remote/vlan`,
  `/native/monitor/session/source/remote/vlan` and
  `/native/monitor/session/type/erspan-destination/destination/vlan`
  (multi-range `1..1001 | 1006..4094` / `2..1001 | 1006..4094`,
  not a single non-union range), and
  `/native/monitor/session/type/erspan-source/header-type`
  (uint8 range 2..3, width 1 < 6). The coordinator inventory
  estimate of ~36 classes is superseded by this count:
  68 − 34 − 4 = 30.
- Combined: 30 rules x 15 = 450 RS records <= ~2,000 bound:
  NOT split.
- After this tranche the eligible RS supply of BOTH grounds is
  EXHAUSTED under the current rule (CTS 20 of 20 range classes
  RS-covered; monitor 34 v73 + 30 here = 64 of 68 range
  classes RS-covered, the other 4 rule-ineligible; enumeration
  classes keep their ground-tranche IV depth only).
- Profiles allocated from the on-disk highest profile P1844
  (per the tranche brief): train P1845–P1852 (8 profiles:
  7 x 4 rules + 1 x 2 rules = 30 rules; the last profile is
  short because the supply is 30 — no leaf reused to pad, no
  ineligible leaf admitted), holdout P1853/P1854. Sequential,
  no gaps: P1845–P1854.
- Rule design: predicate rotates cap/floor/multiple/exactly by
  class index (cap 8 / floor 8 / multiple 7 / exactly 7
  realized); multiple->cap fallbacks: 0. Every tested value
  inside the base schema range; multiples enumerated as
  explicit in-range lists (v361 arithmetic).

## Batches (in order)

1. holdout (generated FIRST): 120 records, profiles P1853/P1854
   only, split held_out_v362, overlap_dropped 0 (gated
   in-generator against every prior corpus file).
2. rs_monitor_residue: generated 450, deduped 0, final 450;
   verdicts allowed 272 / not_allowed 178; splits train 420 /
   dev 30 (quota 30; scenario groups are 5-question blocks, so
   the realized dev count is the first whole groups in hash
   order — 6 groups x 5 = 30).
3. finalize (staging): train_v362_additions.jsonl 420;
   dev_v362_additions.jsonl 30; manifest_v362_addendum.json.

## Drops

- Yangson drops: n/a (RS records carry validation {tool: none}
  per precedent; base ranges are pyang facts).
- Dedup drops: 0. Holdout overlap drops: 0. No record was
  relabeled or padded.

## Independent verification (fresh checker code, staged files)

- verify_v362_rs.py: 450 checked, 0 errors (profile set
  P1845–P1852; zero prompt overlap vs every prior corpus file
  and staged holdout-v362; every verdict re-evaluated from the
  prompt text by verify_v362_common.evaluate_rs).
- verify_v362_holdout.py: 120 checked, 0 errors (split field,
  reservation P1853/P1854 only, zero prompt overlap vs every
  other corpus file including the staged RS part, verdicts
  re-evaluated).

## Baseline / coverage

Baseline (per tranche brief, verified): v361 complete; train
237,544 / dev 15,440 / holdouts 49,217. RS-only depth over
leaves already evidenced in v72 (CTS supply contributed 0) —
coverage expected flat; NOT recomputed in this staging tranche
(coordinator confirms at integration).

## Blockers (carried, unchanged)

B1, VRF_DEF_MUST, PCS_PARENT_MUST (L2LISP-subinterface and
MFR-subinterface never touched), NO_RENDERER. $0 spend. No
training, no HF publishing, no dashboard refresh.
