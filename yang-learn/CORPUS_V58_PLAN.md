# Corpus v58 plan — DEPTH tranche 56 (RS, router OSPF rest-of-tree profiles)

Status: written 2026-12-04 BEFORE any v58 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v57 supplied IV/SR/TE depth over
the 165 yangson-arbitrable router-OSPF rest-of-tree classes and
explicitly deferred RS to this tranche (the v55→v56 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) v57-ground router-OSPF leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56 precedent); the base schema facts (ranges) come from
pyang only, via `gen_corpus_v4.wide_facts`, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-04, §1 — all 34 chosen paths present, ranges identical to
the v57 §1 yangson-probed values, every class must/when-free and
"plain" (IV + SR/TE eligible) in the v57 §1 classification). Design
guard from v23: no profile reuses the same leaf (source path) in
two of its rules; every profile targets at least four DISTINCT
leaves (a pair rule targets two distinct leaves and counts both).
No Codex gate. Corpus v1–v57 files are FROZEN. All v58 work lands
as new files: `gen_corpus_v58.py`, `corpus/parts_v58/`,
`corpus/train_v58_additions.jsonl`,
`corpus/dev_v58_additions.jsonl`, `corpus/holdout_v58.jsonl`,
`corpus/BUILD_V58_LOG.md`, `corpus/manifest_v58_addendum.json`,
`verify_v58_rs.py`, `verify_v58_holdout.py`,
`verify_v58_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**95,687 train**, dev (incl. base) 4,187, holdouts total 8,089.
Coverage after v57 (strict, v3_coverage.py): **75,047 raw /
39,711 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,047 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v57, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v57 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v57 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 34 are "plain"
classes in the v57 §1 classification (IV + SR/TE eligible there);
the remaining v57 range classes keep their v57 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/router/router-ospf/ospf/process-id/packet-size` uint32 576..10000
- `/native/router/router-ospf/ospf/process-id/auto-cost/reference-bandwidth` uint32 1..4294967
- `/native/router/router-ospf/ospf/process-id/adjacency/stagger/max-adjacencies` uint32 1..65535
- `/native/router/router-ospf/ospf/process-id/affinity-map/affinity/bit-position` uint32 0..255
- `/native/router/router-ospf/ospf/process-id/area/packet-size` uint32 576..10000
- `/native/router/router-ospf/ospf/process-id/area/ipv4-range/range/cost` uint32 0..16777214
- `/native/router/router-ospf/ospf/process-id/area/sham-link/cost` uint16 1..65535
- `/native/router/router-ospf/ospf/process-id/area/sham-link/ttl-security/hops` uint8 1..254
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/dead-interval/dead-interval-value` uint16 1..8192
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/hello-interval/hello-interval-value` int16 1..8192
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/retransmit-interval/retransmit-interval-value` uint16 1..8192
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/transmit-delay/transmit-delay-value` uint16 1..8192
- `/native/router/router-ospf/ospf/process-id/distance/distance` uint32 1..255
- `/native/router/router-ospf/ospf/process-id/distance/ospf/external` uint32 1..255
- `/native/router/router-ospf/ospf/process-id/distance/ospf/inter-area` uint32 1..255
- `/native/router/router-ospf/ospf/process-id/default-metric` uint32 1..16777214
- `/native/router/router-ospf/ospf/process-id/max-lsa/number` uint32 1..4294967294
- `/native/router/router-ospf/ospf/process-id/max-lsa/threshold-value` uint32 1..100
- `/native/router/router-ospf/ospf/process-id/neighbor/cost` uint32 1..65535
- `/native/router/router-ospf/ospf/process-id/maximum-paths-config/max-paths` uint32 1..32
- `/native/router/router-ospf/ospf/process-id/timers/pacing/flood` uint32 5..100
- `/native/router/router-ospf/ospf/process-id/timers/pacing/lsa-group` uint32 10..1800
- `/native/router/router-ospf/ospf/process-id/timers/lsa/arrival` uint32 0..600000
- `/native/router/router-ospf/ospf/process-id/timers/throttle/lsa/delay` uint32 0..600000
- `/native/router/router-ospf/ospf/process-id/timers/throttle/spf/delay` uint32 1..600000
- `/native/router/router-ospf/ospf/process-id/domain-tag` uint32 1..4294967295
- `/native/router/router-ospf/ospf/process-id/flex-algo/priority` uint32 0..255
- `/native/router/router-ospf/ospf/process-id/microloop/avoidance/rib-update-delay` uint32 1..600000
- `/native/router/router-ospf/ospf/process-id/process-min-time/percent` uint32 1..100
- `/native/router/router-ospf/ospf/process-id/timers/nsf/flush` uint32 1..3600
- `/native/router/router-ospf/ospf/process-id/timers/nsf/wait` uint32 1..65535
- `/native/router/router-ospf/ospf/process-id/neighbor/poll-interval` uint32 0..65535
- `/native/router/router-ospf/ospf/process-id/ttl-security/all-interfaces/hops` uint8 1..254
- `/native/router/router-ospf/ospf/process-id/distance/ospf/intra-area` uint32 1..255

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56 style): cap,
floor, multiple, exactly, and one pair comparison per profile at
most ("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2 — the
holdout profiles use leaves the train profiles do not touch at
all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P157/P158 v56
holdout; v57 authored no RS profiles). v58 train =
**P159–P164**; v58 holdout = **P165/P166** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P159 router-ospf core standard**: (1) process-id packet-size
  cap 8000; (2) auto-cost reference-bandwidth floor 100000;
  (3) adjacency stagger max-adjacencies cap 50000;
  (4) affinity-map affinity bit-position cap 200.
- **P160 router-ospf area standard**: (1) area packet-size floor
  1000; (2) area ipv4-range range cost cap 10000000; (3) area
  sham-link cost floor 1000; (4) area sham-link ttl-security
  hops cap 200.
- **P161 router-ospf virtual-link standard**: (1) virtual-link
  dead-interval cap 6000; (2) virtual-link hello-interval floor
  100; (3) virtual-link retransmit-interval multiple of 500;
  (4) virtual-link transmit-delay exactly 2000.
- **P162 router-ospf distance standard**: (1) distance distance
  cap 200; (2) distance ospf external floor 50; (3) distance
  ospf inter-area cap 180; (4) default-metric cap 1000000.
- **P163 router-ospf max-metric standard**: (1) max-lsa number
  cap 100000000; (2) max-lsa threshold-value exactly 75;
  (3) neighbor cost floor 1000; (4) maximum-paths-config
  max-paths multiple of 4.
- **P164 router-ospf relation standard**: (1) pair — timers
  pacing flood must be below timers pacing lsa-group;
  (2) timers lsa arrival cap 300000; (3) timers throttle lsa
  delay floor 1000; (4) timers throttle spf delay multiple
  of 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P165 router-ospf reserved standard**: (1) domain-tag floor
  1000000; (2) flex-algo priority cap 200; (3) microloop
  avoidance rib-update-delay cap 500000; (4) process-min-time
  percent exactly 50.
- **P166 router-ospf holdout relation standard**: (1) pair —
  timers nsf flush must be below timers nsf wait; (2) neighbor
  poll-interval cap 50000; (3) ttl-security all-interfaces hops
  floor 50; (4) distance ospf intra-area cap 220.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v58** — RS P165/P166 only, split `held_out_v58`,
   zero prompt overlap against every v1–v57 file, gated
   in-generator.
2. **RS router-OSPF rest-of-tree** — P159–P164, prompt-deduped
   against ALL prior files + holdout-v58, splits by the v4
   group-ordered quota (quota 24: 360 records → train 335 /
   dev 25 expected).
3. **Finalize** — additions assembly, manifest_v58_addendum with
   strict coverage before/after, BUILD_V58_LOG completion, git
   freeze check on v1–v57 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V58_LOG.md entry → commit,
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

## 5. After v58

With v58 the router-OSPF rest-of-tree has full IV/SR/TE/RS depth
on the v57 probe map. Remaining frontiers: cross-family
compositions or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he
stated it).
