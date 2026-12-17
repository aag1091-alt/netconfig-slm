# Corpus v356 plan — LANE C staging (RS, lane-C group FULL-SUPPLY final pass: ospfv3-under-vmi + Serial + ATM-subinterface residues; four supplies machine-checked EXHAUSTED)

Status: written 2026-12-16 BEFORE any v356 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v356/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v353 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v356 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16,
probe_one356.py + probe_<supply>_out.txt +
selected_v356_<supply>.json in hidden_files/v356probe/, ONE
supply probed per process; ground tables taken from the ground
tranches' own machine-checked artifacts — derive_out.txt class
tables for v250/v270/v272/v274/v276/v278 and the
probe_v246_result.json GO list for v246; RS-covered paths
AST-extracted from each first-pass RS generator's P_* constants
with BASE/DI concatenation resolved, plus a text scan of every
gen_corpus_v*.py for later-pass coverage; every remaining
candidate re-verified against the cached pyang wide facts —
type identical, must/when-free — and for presence in the ground
train/dev records; the wide-facts-cache fallback of the
v345/v349/v353 derivations is used, disclosed here, since the
chain flags are not needed under the current rule):

Selection rule (CURRENT): range classes only, single
(non-union) range, width >= 6, not previously RS-covered;
key-target and choice-case range classes COUNT as eligible
(the v46/v48 precedent and the v337–v353 derivations).

| supply | ground | range | RS-covered (first pass) | remaining eligible | rule-excluded among remaining |
|---|---|---|---|---|---|
| ospfv3-under-vmi | v250 | 99 | 24 (v251) | **75** | 0 |
| Serial (all subtrees) | v246 | 26 | 24 (v247) | **2** | 0 |
| CEM-ACR (all subtrees) | v270 | 21 | 21 (v271) | **0 — EXHAUSTED** | 0 |
| ATM-subinterface (all subtrees) | v272 | 29 | 24 (v273) | **5** | 0 |
| Serial-subinterface (all subtrees) | v274 | 8 | 8 (v275) | **0 — EXHAUSTED** | 0 |
| LISP-subinterface (all subtrees) | v276 | 8 | 8 (v277) | **0 — EXHAUSTED** | 0 |
| ATM-ACRsubinterface (all subtrees) | v278 | 21 | 21 (v279) | **0 — EXHAUSTED** | 0 |

82 eligible classes x 15 questions = 1,230 RS records, under
the ~2,000-record single-tranche bound, so the pass is NOT
split. Supply (6) is the grounded LISP-subinterface tree
(v276) — NOT the blocked L2LISP-subinterface, which is never
touched. After this tranche the ENTIRE lane-C group is
EXHAUSTED under the current rule.

Baseline (verified 2026-12-16): corpus v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in the ground tranches, so coverage is
expected to stay flat — the gain is RS depth, reported as
such (the coordinator confirms coverage at integration; no
refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

82 range classes, in supply order (ospfv3-under-vmi in v250
classes()-table order, then Serial, then ATM-subinterface):

- `/native/interface/vmi/ospfv3/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost-config/value` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost-config/value` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv4/hello-interval` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/packet-size` — uint32 range 576..10000
- `/native/interface/vmi/ospfv3/process-id/ipv4/priority` — uint8 range 0..255
- `/native/interface/vmi/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/vmi/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/multi-area/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/vmi/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/multi-area/cost` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/vmi/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Serial/uplink-extension/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Serial/xconnect/vcid` — uint32 range 1..4294967295
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/backup/peer/vcid` — uint32 range 1..4294967295
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/vcid` — uint32 range 1..4294967295
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/CEM-ACR` — uint8 range 0..255
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/MFR` — uint32 range 0..2147483647

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
global class index in §1 order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v356.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche. Every
profile targets DISTINCT leaves within itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1680). v356 train = **P1733–P1753** (21 profiles:
20 profiles of 4 rules + 1 profile of 2 rules = 82 rules, in
§1 order); v356 holdout = **P1754/P1755** (reserved — never in
any train/dev record; the generator asserts this). Shape
follows the supply: no leaf is reused to pad the tranche and
no ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v356** — RS from P1754/P1755 only, split
   `held_out_v356`, zero prompt overlap against every v1–v353
   file, gated in-generator.
2. **RS lane-C residue** — profiles P1733–P1753 (part
   `rs_lanec_residue`), prompt-deduped against ALL prior files
   + holdout-v356.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v356_addendum.json, BUILD_V356_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (82 rules -> quota 82), so the realized
split is expected to be about train 1,148 / dev 82 (scenario
groups are 5-question blocks; the first groups in hash order
fill the dev quota).

Generator: `gen_corpus_v356.py` in hidden_files/v356probe/
(adapted from the v352 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 82 residue classes
loaded from the machine-checked selected_v356_*.json files,
split quota 82, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v356_common.py`, `verify_v356_rs.py`,
`verify_v356_holdout.py` in hidden_files/v356probe/
(adapted from the v352 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1733..P1753} and
the holdout verifier's is {P1754, P1755}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
  (Supply (6) is the separate, already-grounded
  LISP-subinterface tree.)
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
