# Corpus v62 plan — DEPTH tranche 60 (RS, parameter-map profiles)

Status: written 2026-12-04 BEFORE any v62 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v61 supplied IV/SR/TE depth over
the 88 yangson-arbitrable parameter-map classes and explicitly
deferred RS to this tranche (the v59→v60 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v61-ground parameter-map leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60 precedent); the base schema facts (ranges) come
from pyang only, via `gen_corpus_v4.wide_facts`, and every rule's
source path is a real constrained fact in that supply (re-verified
2026-12-04, §1 — all 34 chosen paths present, ranges identical to
the v61 §1 yangson-probed values, every class must/when-free and
"plain" (IV + SR/TE eligible) in the v61 §1 classification). Design
guard from v23: no profile reuses the same leaf (source path) in
two of its rules; every profile targets at least four DISTINCT
leaves (a pair rule targets two distinct leaves and counts both).
No Codex gate. Corpus v1–v61 files are FROZEN. All v62 work lands
as new files: `gen_corpus_v62.py`, `corpus/parts_v62/`,
`corpus/train_v62_additions.jsonl`, `corpus/dev_v62_additions.jsonl`,
`corpus/holdout_v62.jsonl`, `corpus/BUILD_V62_LOG.md`,
`corpus/manifest_v62_addendum.json`, `verify_v62_rs.py`,
`verify_v62_holdout.py`, `verify_v62_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**100,106 train**, dev (incl. base) 4,348, holdouts total 9,275.
Coverage after v61 (strict, v3_coverage.py): **75,060 raw /
39,724 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,060 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v61, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v61 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v61 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 34 are "plain"
classes in the v61 §1 classification (IV + SR/TE eligible there);
the remaining v61 range classes keep their v61 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/parameter-map/type/inspect/dns-timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/sessions/maximum` uint32 1..2147483647
- `/native/parameter-map/type/inspect/sessions/packet` uint8 25..100
- `/native/parameter-map/type/inspect/tcp/max-incomplete/host/block-time` uint16 0..35791
- `/native/parameter-map/type/inspect/tcp/idle-time/timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/udp/idle-time/timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/icmp/idle-time/timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/tcp/synwait-time/timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/max-incomplete/low` uint32 1..2147483647
- `/native/parameter-map/type/inspect/max-incomplete/high` uint32 1..2147483647
- `/native/parameter-map/type/inspect/one-minute/high` uint32 1..2147483647
- `/native/parameter-map/type/inspect/sessions/rate/high/value` uint32 1..2147483647
- `/native/parameter-map/type/cws-tunnel/global/whitelist/download/interval` uint16 5..10080
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/number` uint32 1..4294967295
- `/native/parameter-map/type/inspect-global/tcp/syn-flood/limit` uint32 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/total` uint32 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/packet` uint8 25..100
- `/native/parameter-map/type/inspect-zone/max-destination` uint32 1..4294967295
- `/native/parameter-map/type/inspect-zone/tcp/syn-flood/rate/per-destination` uint32 1..1000000000
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/average-time-frame` uint16 600..3600
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/burst-threshold` uint32 1..1000000000
- `/native/parameter-map/type/webauth/max-http-conns` uint8 1..200
- `/native/parameter-map/type/webauth/timeout/init-state/sec` uint32 60..3932100
- `/native/parameter-map/type/webauth/sleeping-client/timeout` uint16 10..43200
- `/native/parameter-map/type/webauth-global/webauth/global/http/port` uint16 81..65535
- `/native/parameter-map/type/inspect-vrf/session/total` uint32 1..4294967295
- `/native/parameter-map/type/inspect-vrf/tcp/syn-flood/limit` uint32 1..4294967295
- `/native/parameter-map/type/webauth-global/webauth/global/max-http-conns` uint8 1..200
- `/native/parameter-map/type/webauth-global/webauth/global/sleeping-client/timeout` uint32 10..43200
- `/native/parameter-map/type/inspect/tcp/finwait-time/timeout` uint32 1..2147483
- `/native/parameter-map/type/inspect/sessions/rate/low/value` uint32 1..2147483647
- `/native/parameter-map/type/inspect-vrf/max-incomplete/half-open-sessions/number` uint32 1..4294967295
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/burst-threshold` uint32 1..1000000000
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/average-threshold` uint32 1..4294967295

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56/v58/v60 style):
cap, floor, multiple, exactly, and one pair comparison per profile
at most ("X must be below Y", both values in the question; pair
nouns carry no standalone digits). Every tested value lies inside
the leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2 — the
holdout profiles use leaves the train profiles do not touch at
all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P173/P174 v60
holdout; v61 authored no RS profiles). v62 train =
**P175–P180**; v62 holdout = **P181/P182** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P175 parameter-map inspect session standard**: (1) inspect
  dns-timeout cap 600; (2) inspect sessions maximum floor 1000;
  (3) inspect sessions packet exactly 50; (4) inspect tcp
  max-incomplete host block-time multiple of 60.
- **P176 parameter-map inspect timeout standard**: (1) inspect
  tcp idle-time timeout cap 3600; (2) inspect udp idle-time
  timeout floor 300; (3) inspect icmp idle-time timeout multiple
  of 60; (4) inspect tcp synwait-time timeout exactly 120.
- **P177 parameter-map inspect limits relation standard**:
  (1) pair — inspect max-incomplete low must be below inspect
  max-incomplete high; (2) inspect one-minute high cap 5000;
  (3) inspect sessions rate high value floor 500; (4) cws-tunnel
  whitelist download interval multiple of 60.
- **P178 parameter-map inspect-global standard**: (1) inspect-global
  max-incomplete half-open-sessions number cap 10000;
  (2) inspect-global tcp syn-flood limit floor 1000;
  (3) inspect-global-deprecate session total multiple of 1000;
  (4) inspect-global-deprecate session packet exactly 75.
- **P179 parameter-map inspect-zone standard**: (1) inspect-zone
  max-destination cap 100000; (2) inspect-zone tcp syn-flood rate
  per-destination floor 10000; (3) inspect-zone threat-detection
  fw-drop average-time-frame multiple of 60; (4) inspect-zone
  threat-detection syn-attack burst-threshold exactly 500000.
- **P180 parameter-map webauth standard**: (1) webauth
  max-http-conns cap 100; (2) webauth timeout init-state sec
  floor 3600; (3) webauth sleeping-client timeout multiple of
  300; (4) webauth-global http port exactly 8443.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P181 parameter-map reserved standard**: (1) inspect-vrf
  session total floor 5000; (2) inspect-vrf tcp syn-flood limit
  cap 20000; (3) webauth-global max-http-conns exactly 150;
  (4) webauth-global sleeping-client timeout multiple of 600.
- **P182 parameter-map holdout relation standard**: (1) pair —
  inspect tcp finwait-time timeout must be below inspect
  sessions rate low value; (2) inspect-vrf max-incomplete
  half-open-sessions number cap 5000; (3) inspect-zone
  threat-detection fw-drop burst-threshold floor 100000;
  (4) inspect-zone threat-detection inspect-drop
  average-threshold multiple of 1000.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v62** — RS P181/P182 only, split `held_out_v62`,
   zero prompt overlap against every v1–v61 file, gated
   in-generator.
2. **RS parameter-map** — P175–P180, prompt-deduped against
   ALL prior files + holdout-v62, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v62_addendum with
   strict coverage before/after, BUILD_V62_LOG completion, git
   freeze check on v1–v61 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V62_LOG.md entry → commit,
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

## 5. After v62

With v62 the parameter-map tree has full IV/SR/TE/RS depth on the
v61 probe map. Next frontiers: the other subtrees probed in v61
plan §1 (l2vpn 120 GO, mpls 106 GO, segment-routing 76 GO,
cts 32 GO, object-group 43 GO), cross-family compositions, or new
arbitrable ground. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
