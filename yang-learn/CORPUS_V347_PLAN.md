# Corpus v347 plan — LANE B staging (RS, ospfv3-under-Tunnel v198 ground residue, FULL-SUPPLY pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v347 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v347/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per the v23–v345 RS precedent — no
yangson arbitration applies to profile rules; base ranges are
pyang facts); fresh reserved holdout generated FIRST with zero
prompt overlap vs every earlier split/holdout/benchmark and vs
the v347 RS records, gated in-generator AND by an independent
fresh checker on the staged files; independent verification
per batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v347.py +
derive_out.txt + selected_v347.json in hidden_files/v347probe/,
one supply probed per probe process; the derivation takes the
canonical v198 classes() table from the recorded canonical run
hidden_files/v198probe/derive_out.txt and re-verifies every
remaining class against the pyang wide-facts cache and the v198
records — the v345 lean-derivation precedent): the v198 ground
holds exactly 103 classes — 99 range / 4 enumeration — matching
the v198 plan §1 derivation and the v196 probe. The first RS
pass (v199, profiles P711–P716) covered 24 distinct range paths
(parsed machine-checked from the gen_corpus_v199.py P_* path
constants; all 24 present in the v198 table). Under the CURRENT
selection rule — single (non-union) ranges with width at
least 6, not previously RS-covered, with key-target and
choice-case range classes COUNTING as eligible (the v46/v48
precedent and the v337–v345 derivations) — ALL 75 remaining
range classes are eligible and 0 are excluded (every remaining
range class is a single range of width >= 6). Each of the 75
was re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free, and
present in the v198 train/dev/holdout records (75/75). 75
rules x 15 questions = 1,125 RS records, under the
~2,000-record single-tranche bound, so the pass is NOT split.
After this tranche the eligible RS supply of the v198
ospfv3-under-Tunnel ground is EXHAUSTED under the current rule
(24 v199 + 75 here = 99 of 99 range classes RS-covered; the 4
enumeration classes keep their v198 IV/SR/TE depth only). The
supply is therefore NOT exhausted before this tranche, so the
lane's next supply (Virtual-Template native) is NOT taken.

Baseline (verified 2026-12-16): corpus v345 complete; train
223,259 / dev 14,380 / holdouts 47,297; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v198, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

75 range classes selected from the v198 classes() table, in
table order (the recorded v198 derivation order). All paths
are under `/native/interface/Tunnel/ospfv3`.

- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/cost/value` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/hello-interval` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/dead-interval` — uint16 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/hello-interval` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/priority` — uint8 range 0..255
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Tunnel/ospfv3/transmit-delay` — uint32 range 1..65535

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic;
the v345 design): predicate type rotates cap -> floor ->
multiple -> exactly by class index in table order; cap
threshold = lo + max(1, 3*span/5), floor threshold = lo +
max(1, 2*span/5), multiple = first multiplier of [1000, 500,
100, 50, 25, 10, 5, 4, 3, 2] with >=3 multiples and >=3
non-multiples in range (fallback to cap when none qualifies —
count disclosed in the build log: 0 fallbacks in this
tranche), exactly target = lo + span/2; the 15 question values
per rule follow the fixed in-range patterns emitted into
gen_corpus_v347.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1550, in holdout_v345.jsonl, corpus-scanned
2026-12-16). v347 train = **P1576–P1574** (19 profiles: 18
profiles of 4 rules + 1 profile of 3 rules = 75 rules, in §1
table order); v347 holdout = **P1575/P1576** (reserved — never
in any train/dev record; the generator asserts this). Shape
follows the supply (the v341/v345 final-pass precedent): no
leaf is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

- **P1576** ospfv3 tunnel full pass group 1:
  (1) ospfv3 cost-config dynamic hysteresis threshold must not exceed 39321
  (2) ospfv3 cost-config dynamic weight L2-factor value must be at least 40
  (3) ospfv3 cost-config dynamic weight latency value must be a multiple of 50
  (4) ospfv3 cost-config dynamic weight resources value must be exactly 50
- **P1572** ospfv3 tunnel full pass group 2:
  (1) ospfv3 cost-config dynamic weight throughput value must not exceed 60
  (2) ospfv3 cost dynamic default must be at least 26214
  (3) ospfv3 cost dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 cost dynamic hysteresis threshold must be exactly 32767
- **P1573** ospfv3 tunnel full pass group 3:
  (1) ospfv3 cost dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 cost dynamic weight latency value must be at least 40
  (3) ospfv3 cost dynamic weight resources value must be a multiple of 50
  (4) ospfv3 cost dynamic weight throughput value must be exactly 50
- **P1574** ospfv3 tunnel full pass group 4:
  (1) ospfv3 manet peering link-metrics-config link-metrics-value must not exceed 39321
  (2) ospfv3 multi-area-config multi-area-id-cost cost must be at least 26214
  (3) ospfv3 multi-area cost must be a multiple of 1000
  (4) ospfv3 process-id cost-config dynamic default must be exactly 32767
- **P1575** ospfv3 tunnel full pass group 5:
  (1) ospfv3 process-id cost-config dynamic hysteresis percent must not exceed 60
  (2) ospfv3 process-id cost-config dynamic weight L2-factor value must be at least 40
  (3) ospfv3 process-id cost-config dynamic weight latency value must be a multiple of 50
  (4) ospfv3 process-id cost-config dynamic weight resources value must be exactly 50
- **P1576** ospfv3 tunnel full pass group 6:
  (1) ospfv3 process-id cost-config dynamic weight throughput value must not exceed 60
  (2) ospfv3 process-id cost dynamic default must be at least 26214
  (3) ospfv3 process-id cost dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 process-id cost dynamic hysteresis threshold must be exactly 32767
- **P1572** ospfv3 tunnel full pass group 7:
  (1) ospfv3 process-id cost dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 process-id cost dynamic weight resources value must be at least 40
  (3) ospfv3 process-id cost dynamic weight throughput value must be a multiple of 50
  (4) ospfv3 process-id cost value must be exactly 32768
- **P1573** ospfv3 tunnel full pass group 8:
  (1) ospfv3 process-id hello-interval must not exceed 39321
  (2) ospfv3 process-id ipv4 cost-config dynamic default must be at least 26214
  (3) ospfv3 process-id ipv4 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 process-id ipv4 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1574** ospfv3 tunnel full pass group 9:
  (1) ospfv3 process-id ipv4 cost-config dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 process-id ipv4 cost-config dynamic weight latency value must be at least 40
  (3) ospfv3 process-id ipv4 cost-config dynamic weight resources value must be a multiple of 50
  (4) ospfv3 process-id ipv4 cost-config dynamic weight throughput value must be exactly 50
- **P1575** ospfv3 tunnel full pass group 10:
  (1) ospfv3 process-id ipv4 cost-config value must not exceed 39321
  (2) ospfv3 process-id ipv4 cost dynamic default must be at least 26214
  (3) ospfv3 process-id ipv4 cost dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 process-id ipv4 cost dynamic hysteresis threshold must be exactly 32767
- **P1576** ospfv3 tunnel full pass group 11:
  (1) ospfv3 process-id ipv4 cost dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 process-id ipv4 cost dynamic weight latency value must be at least 40
  (3) ospfv3 process-id ipv4 cost dynamic weight resources value must be a multiple of 50
  (4) ospfv3 process-id ipv4 cost dynamic weight throughput value must be exactly 50
- **P1572** ospfv3 tunnel full pass group 12:
  (1) ospfv3 process-id ipv4 dead-interval must not exceed 39321
  (2) ospfv3 process-id ipv4 manet peering link-metrics-config link-metrics-value must be at least 26214
  (3) ospfv3 process-id ipv4 multi-area-config multi-area-id-cost cost must be a multiple of 1000
  (4) ospfv3 process-id ipv4 multi-area cost must be exactly 32768
- **P1573** ospfv3 tunnel full pass group 13:
  (1) ospfv3 process-id ipv4 retransmit-interval must not exceed 39321
  (2) ospfv3 process-id ipv4 transmit-delay must be at least 26214
  (3) ospfv3 process-id ipv6 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 process-id ipv6 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1574** ospfv3 tunnel full pass group 14:
  (1) ospfv3 process-id ipv6 cost-config dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 process-id ipv6 cost-config dynamic weight latency value must be at least 40
  (3) ospfv3 process-id ipv6 cost-config dynamic weight resources value must be a multiple of 50
  (4) ospfv3 process-id ipv6 cost-config dynamic weight throughput value must be exactly 50
- **P1575** ospfv3 tunnel full pass group 15:
  (1) ospfv3 process-id ipv6 cost-config value must not exceed 39321
  (2) ospfv3 process-id ipv6 cost dynamic default must be at least 26214
  (3) ospfv3 process-id ipv6 cost dynamic hysteresis percent must be a multiple of 25
  (4) ospfv3 process-id ipv6 cost dynamic hysteresis threshold must be exactly 32767
- **P1576** ospfv3 tunnel full pass group 16:
  (1) ospfv3 process-id ipv6 cost dynamic weight L2-factor value must not exceed 60
  (2) ospfv3 process-id ipv6 cost dynamic weight latency value must be at least 40
  (3) ospfv3 process-id ipv6 cost dynamic weight resources value must be a multiple of 50
  (4) ospfv3 process-id ipv6 cost dynamic weight throughput value must be exactly 50
- **P1572** ospfv3 tunnel full pass group 17:
  (1) ospfv3 process-id ipv6 cost value must not exceed 39321
  (2) ospfv3 process-id ipv6 dead-interval must be at least 26214
  (3) ospfv3 process-id ipv6 hello-interval must be a multiple of 1000
  (4) ospfv3 process-id ipv6 manet peering link-metrics-config link-metrics-value must be exactly 32767
- **P1573** ospfv3 tunnel full pass group 18:
  (1) ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost must not exceed 39321
  (2) ospfv3 process-id ipv6 priority must be at least 102
  (3) ospfv3 process-id ipv6 retransmit-interval must be a multiple of 1000
  (4) ospfv3 process-id multi-area-config multi-area-id-cost cost must be exactly 32768
- **P1574** ospfv3 tunnel full pass group 19:
  (1) ospfv3 process-id retransmit-interval must not exceed 39321
  (2) ospfv3 process-id transmit-delay must be at least 26214
  (3) ospfv3 transmit-delay must be a multiple of 1000

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

- **P1575** holdout group 1:
  (1) ospfv3 cost-config dynamic hysteresis threshold must be at least 39321
  (2) ospfv3 cost-config dynamic weight L2-factor value must be a multiple of 25
  (3) ospfv3 cost-config dynamic weight latency value must be exactly 33
  (4) ospfv3 cost-config dynamic weight resources value must not exceed 50
- **P1576** holdout group 2:
  (1) ospfv3 cost-config dynamic weight throughput value must be at least 60
  (2) ospfv3 cost dynamic default must be a multiple of 500
  (3) ospfv3 cost dynamic hysteresis percent must be exactly 34
  (4) ospfv3 cost dynamic hysteresis threshold must not exceed 32767

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v347** — RS from P1575/P1576 only, split
   `held_out_v347`, zero prompt overlap against every
   v1–v345 file, gated in-generator.
2. **RS ospfv3-Tunnel residue** — profiles P1576–P1574 (part
   `rs_tunnelospf_residue`), prompt-deduped against ALL prior
   files + holdout-v347.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v347_addendum.json, BUILD_V347_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341/v345 precedent sets the RS split
quota to the rule count (75 rules -> quota 75), so the realized
split is expected to be about train 1,050 / dev 75 (scenario
groups are 5-question blocks; the first groups in hash order
fill the dev quota).

Generator: `gen_corpus_v347.py` in hidden_files/v347probe/
(adapted from gen_corpus_v199.py / the v343 staging generator
— same ospfv3-under-Tunnel supply and RS method — with output
paths redirected to the staging dir, version/profile/part
tokens updated, the 75 residue paths and fixed rule specs of
§1/§2 baked in as explicit literals by emit_v347.py, split
quota 75, and finalize rewritten to stage the additions +
manifest without corpus writes or coverage runs).
Verifiers: `verify_v347_common.py`, `verify_v347_rs.py`,
`verify_v347_holdout.py`, `check_staged.py` in
hidden_files/v347probe/ (adapted from the v343 verifiers,
re-pointed at the staged files; the RS verifier's profile set
is {P1576..P1574} and the holdout verifier's is {P1575, P1576}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. The 81 Tunnel NO-GO classes of the v196
  probe (including the 4 ospfv3 ones) remain excluded.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

