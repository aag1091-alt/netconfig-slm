# Corpus v64 plan — DEPTH tranche 62 (RS, l2vpn profiles)

Status: written 2026-12-04 BEFORE any v64 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v63 supplied IV/SR/TE depth over
the 120 yangson-arbitrable l2vpn classes and explicitly deferred RS
to this tranche (the v61→v62 pattern). This tranche supplies that
RS: hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) v63-ground
l2vpn leaves, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by fresh
checker code that parses the rule text and the tested value(s) back
out of the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23/v25/v27/v29/v31/
v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62 precedent);
the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
34 chosen paths present, ranges identical to the v63 §1
yangson-probed values, every class must/when-free and "plain"
(IV + SR/TE eligible) in the v63 §1 classification). Design guard
from v23: no profile reuses the same leaf (source path) in two of
its rules; every profile targets at least four DISTINCT leaves (a
pair rule targets two distinct leaves and counts both). No Codex
gate. Corpus v1–v63 files are FROZEN. All v64 work lands as new
files: `gen_corpus_v64.py`, `corpus/parts_v64/`,
`corpus/train_v64_additions.jsonl`, `corpus/dev_v64_additions.jsonl`,
`corpus/holdout_v64.jsonl`, `corpus/BUILD_V64_LOG.md`,
`corpus/manifest_v64_addendum.json`, `verify_v64_rs.py`,
`verify_v64_holdout.py`, `verify_v64_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**101,449 train**, dev (incl. base) 4,433, holdouts total 9,747.
Coverage after v63 (strict, v3_coverage.py): **75,067 raw /
39,731 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,067 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v63, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v63 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v63 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 34 are "plain"
classes in the v63 §1 classification (IV + SR/TE eligible there);
the remaining v63 range classes keep their v63 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/msec` uint16 1..999
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time` uint8 0..10
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/preempt-time` uint16 1..3600
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election/wait-time` uint8 1..10
- `/native/l2vpn/evpn_cont/evpn/ip/duplication/limit` uint16 2..1000
- `/native/l2vpn/evpn_cont/evpn/ip/duplication/time` uint32 10..36000
- `/native/l2vpn/evpn_cont/evpn/mac/duplication/limit` uint16 2..1000
- `/native/l2vpn/evpn_cont/evpn/mac/duplication/time` uint32 10..36000
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/start` uint16 1..65535
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/end` uint16 1..65535
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interface-count` uint16 1..48
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interval` uint16 1..3600
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/delay/seconds` uint16 1..3600
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interface-count` uint16 1..200
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interval` uint16 1..3600
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/delay/seconds` uint16 1..3600
- `/native/l2vpn/evpn_cont/evpn/multihoming/peering/adjacent-new/bootup-delay` uint16 0..3600
- `/native/l2vpn/evpn_cont/evpn/telemetry/enable/statistics/flush-timer` uint16 1..3600
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-base` uint16 0..65535
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-id` uint16 0..65535
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/l2vni-base` uint32 4096..16777215
- `/native/l2vpn/pseudowire/static-oam/class/timeout/refresh/send/interval` uint32 1..4095
- `/native/l2vpn/pseudowire/static-oam/class/ttl` uint8 1..255
- `/native/l2vpn/vfi/context/mtu` uint16 1500..9180
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/remote/circuit/id-config` uint16 1..4095
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv4` uint32 0..32000
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv6` uint32 0..32000
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/down` uint32 1..1440
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/poll` uint32 1..1440
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/reachable` uint32 1..1440
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/stale` uint32 1..1440
- `/native/l2vpn/vfi/context/evpn/ethernet-segment/es-value` uint16 1..65535
- `/native/l2vpn/vfi/context/member/pseudowire/mem-vcid` uint32 1..4294967295
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/priority` uint8 0..16

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56/v58/v60/v62
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint. Holdout thresholds and question values are
disjoint from the train profiles' by construction (per leaf, §2 —
the holdout profiles use leaves the train profiles do not touch
at all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P181/P182 v62
holdout; v63 authored no RS profiles). v64 train =
**P183–P188**; v64 holdout = **P189/P190** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P183 l2vpn evpn ethernet-segment df election standard**:
  (1) df-election-new df-wait-time msec cap 500; (2) df-election-new
  df-wait-time wait-time floor 3; (3) df-election-new preempt-time
  multiple of 60; (4) df-election wait-time exactly 5.
- **P184 l2vpn evpn duplication standard**: (1) ip duplication
  limit cap 500; (2) ip duplication time floor 1000; (3) mac
  duplication limit multiple of 50; (4) mac duplication time
  exactly 3600.
- **P185 l2vpn evpn multihoming ethernet-segment relation
  standard**: (1) pair — multihoming ethernet-segment auto
  id-range start must be below id-range end; (2) ethernet-segment
  bringup interface-count cap 24; (3) ethernet-segment bringup
  interval floor 300; (4) ethernet-segment delay seconds multiple
  of 60.
- **P186 l2vpn evpn multihoming irb standard**: (1) irb-interface
  bringup interface-count cap 100; (2) irb-interface bringup
  interval floor 600; (3) irb-interface delay seconds exactly
  900; (4) peering adjacent-new bootup-delay multiple of 300.
- **P187 l2vpn evpn profile standard**: (1) telemetry statistics
  flush-timer cap 1800; (2) l2-profile default evi-base floor
  1000; (3) l2-profile default evi-id multiple of 100;
  (4) l2-profile default l2vni-base exactly 10000.
- **P188 l2vpn pseudowire and vfi standard**: (1) pseudowire
  static-oam refresh send interval cap 2048; (2) pseudowire
  static-oam ttl floor 64; (3) vfi mtu multiple of 100;
  (4) xconnect remote circuit id-config exactly 2048.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P189 l2vpn evpn local-learning reserved standard**:
  (1) ip local-learning limit per-mac ipv4 cap 16000; (2) ip
  local-learning limit per-mac ipv6 floor 8000; (3) ip
  local-learning time down multiple of 120; (4) ip local-learning
  time poll exactly 600.
- **P190 l2vpn holdout relation standard**: (1) pair — ip
  local-learning time reachable must be below ip local-learning
  time stale; (2) vfi evpn ethernet-segment es-value cap 32768;
  (3) vfi member pseudowire mem-vcid floor 1000000;
  (4) xconnect member ipv4 priority multiple of 4.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v64** — RS P189/P190 only, split `held_out_v64`,
   zero prompt overlap against every v1–v63 file, gated
   in-generator.
2. **RS l2vpn** — P183–P188, prompt-deduped against
   ALL prior files + holdout-v64, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v64_addendum with
   strict coverage before/after, BUILD_V64_LOG completion, git
   freeze check on v1–v63 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V64_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v64

With v64 the l2vpn tree has full IV/SR/TE/RS depth on the v63
probe map. Next frontiers: the other subtrees probed in v61
plan §1 (mpls 106 GO, segment-routing 76 GO, cts 32 GO,
object-group 43 GO), cross-family compositions, or new
arbitrable ground. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
