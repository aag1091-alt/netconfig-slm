# Corpus v56 plan — DEPTH tranche 54 (RS, OSPFv3 rest-of-tree profiles)

Status: written 2026-12-04 BEFORE any v56 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v55 supplied IV/SR/TE depth over
the 222 yangson-arbitrable OSPFv3 rest-of-tree classes and explicitly
deferred RS to this tranche (the v53→v54 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v55-ground OSPFv3 leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value(s)
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules
(v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
34 chosen paths present, ranges identical to the v55 §1
yangson-probed values, every class must/when-free and "plain"
(IV + SR/TE eligible) in the v55 §1 classification). Design guard
from v23: no profile reuses the same leaf (source path) in two of
its rules; every profile targets at least four DISTINCT leaves (a
pair rule targets two distinct leaves and counts both). No Codex
gate. Corpus v1–v55 files are FROZEN. All v56 work lands as new
files: `gen_corpus_v56.py`, `corpus/parts_v56/`,
`corpus/train_v56_additions.jsonl`,
`corpus/dev_v56_additions.jsonl`, `corpus/holdout_v56.jsonl`,
`corpus/BUILD_V56_LOG.md`, `corpus/manifest_v56_addendum.json`,
`verify_v56_rs.py`, `verify_v56_holdout.py`,
`verify_v56_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**93,167 train**, dev (incl. base) 4,102, holdouts total 7,361.
Coverage after v55 (strict, v3_coverage.py): **75,047 raw /
39,711 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,047 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v55, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v55 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v55 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 34 are "plain"
classes in the v55 §1 classification (IV + SR/TE eligible there);
the remaining 134 v55 range classes keep their v55 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/router/ospfv3/packet-size` uint32 576..10000
- `/native/router/ospfv3/auto-cost/reference-bandwidth` uint32 1..4294967
- `/native/router/ospfv3/event-log/size` uint32 1..65534
- `/native/router/ospfv3/graceful-restart/restart-interval` uint16 1..1800
- `/native/router/ospfv3/manet/willingness` uint8 0..255
- `/native/router/ospfv3/manet/peering/selective/redundancy` uint8 0..10
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/distance` uint32 1..255
- `/native/router/ospfv3/address-family/ipv4/unicast/maximum-paths` uint32 1..32
- `/native/router/ospfv3/max-metric/router-lsa-config/external-lsa/metric` uint32 1..16777215
- `/native/router/ospfv3/max-metric/router-lsa-config/inter-area-lsas/metric` uint32 1..16777215
- `/native/router/ospfv3/address-family/ipv4/unicast/default-metric` uint32 1..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/distance` uint32 1..254
- `/native/router/ospfv3/timers/lsa/arrival` uint32 0..600000
- `/native/router/ospfv3/timers/pacing/flood` uint32 5..100
- `/native/router/ospfv3/timers/pacing/lsa-group` uint32 10..1800
- `/native/router/ospfv3/timers/pacing/retransmission` uint32 5..200
- `/native/router/ospfv3/timers/throttle/lsa/all/delay` uint32 0..600000
- `/native/router/ospfv3/timers/throttle/lsa/all/max-delay` uint32 1..600000
- `/native/router/ospfv3/timers/throttle/spf/delay` uint32 1..600000
- `/native/router/ospfv3/timers/throttle/spf/min-delay` uint32 1..600000
- `/native/router/ospfv3/timers/manet/ackwait` uint32 0..10000
- `/native/router/ospfv3/timers/manet/pushback` uint32 0..60000
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/maximum-prefix/number` uint32 1..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/external` uint32 1..254
- `/native/router/ospfv3/address-family/ipv6/unicast/auto-cost/reference-bandwidth` uint32 1..4294967
- `/native/router/ospfv3/address-family/ipv4/unicast/area-config/packet-size` uint32 576..10000
- `/native/router/ospfv3/address-family/ipv6/unicast/area-config/range/cost` uint32 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/min-delay` uint32 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/peering` uint32 0..10000
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/bgp/redist-options/tag` uint32 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/static/redist-options/metric` uint32 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/maximum-paths` uint32 1..32
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/flood` uint32 5..100
- `/native/router/ospfv3/address-family/ipv6/unicast/event-log/size` uint32 1..65534

Predicate vocabulary (v38/v40/v42/v44/v46/v54 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2 — the
holdout profiles use leaves the train profiles do not touch at
all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P149/P150 v54
holdout; v55 authored no RS profiles). v56 train =
**P151–P156**; v56 holdout = **P157/P158** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P151 ospfv3 core standard**: (1) packet-size cap 8000;
  (2) auto-cost reference-bandwidth floor 100000; (3) event-log
  size cap 50000; (4) graceful-restart restart-interval floor 300.
- **P152 ospfv3 manet standard**: (1) manet willingness cap 200;
  (2) manet peering selective redundancy floor 3; (3) ipv4
  distance distance cap 200; (4) ipv4 maximum-paths multiple of 4.
- **P153 ospfv3 max-metric standard**: (1) max-metric
  external-lsa metric cap 10000000; (2) max-metric inter-area-lsas
  metric floor 1000; (3) ipv4 default-metric cap 1000000;
  (4) ipv6 distance distance floor 50.
- **P154 ospfv3 timers standard**: (1) timers lsa arrival cap
  300000; (2) timers pacing flood floor 20; (3) timers pacing
  lsa-group multiple of 100; (4) timers pacing retransmission
  cap 150.
- **P155 ospfv3 throttle standard**: (1) timers throttle lsa
  delay floor 1000; (2) timers throttle lsa max-delay cap
  500000; (3) timers throttle spf delay multiple of 1000;
  (4) timers throttle spf min-delay exactly 5000.
- **P156 ospfv3 relation standard**: (1) pair — timers manet
  ackwait must be below timers manet pushback; (2) ipv6
  redistribute maximum-prefix number cap 100000000; (3) ipv4
  distance ospf external floor 100; (4) ipv6 auto-cost
  reference-bandwidth floor 500000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P157 ospfv3 reserved standard**: (1) ipv4 area-config
  packet-size floor 1000; (2) ipv6 area-config range cost cap
  5000000; (3) ipv4 timers throttle lsa min-delay floor 2000;
  (4) ipv6 timers manet peering cap 8000.
- **P158 ospfv3 holdout relation standard**: (1) pair — ipv4
  redistribute bgp redist-options tag must be below ipv6
  redistribute static redist-options metric; (2) ipv6
  maximum-paths exactly 16; (3) ipv6 timers pacing flood cap 80;
  (4) ipv6 event-log size floor 10000.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v56** — RS P157/P158 only, split `held_out_v56`,
   zero prompt overlap against every v1–v55 file, gated
   in-generator.
2. **RS OSPFv3 rest-of-tree** — P151–P156, prompt-deduped against
   ALL prior files + holdout-v56, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v56_addendum with
   strict coverage before/after, BUILD_V56_LOG completion, git
   freeze check on v1–v55 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V56_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP and
  Cisco-IOS-XE-ip (v55 §1). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v56

With v56 the OSPFv3 rest-of-tree has full IV/SR/TE/RS depth on
the v55 probe map. Remaining frontiers: the router-ospf
rest-of-tree probe remainder (166 GO classes, v55 plan §1),
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base
model is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini",
name as he stated it).
