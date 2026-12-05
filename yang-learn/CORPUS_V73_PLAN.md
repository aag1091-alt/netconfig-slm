# Corpus v73 plan — DEPTH tranche 71 (RS, monitor profiles)

Status: written 2026-12-04 BEFORE any v73 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v72 supplied IV/SR/TE depth over
the 78 yangson-arbitrable monitor classes and explicitly deferred RS
to this tranche (the v69→v70 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v72-ground monitor
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
34 chosen paths present, ranges identical to the v72 §1
yangson-probed values, every class must/when-free).
Supply note: the v72 GO set carries **68 range classes** (the other
10 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v42/v44 convention). 68 leaves fill the
32 rule slots with leaf-disjoint profiles, so no leaf is reused
anywhere in this tranche: every profile targets four DISTINCT leaves
and no leaf appears in two profiles (stronger than the v44
cross-profile-reuse pattern, possible here because the supply is
large). The three multi-part-range leaves
(session destination/remote vlan, session source/remote vlan,
erspan-destination destination vlan — `1..1001 | 1006..4094` /
`2..1001 | 1006..4094`) and the narrow header-type leaf (2..3) are
NOT used as rule targets, disclosed, not padded. Design guard from
v23: no profile reuses the same leaf in two of its rules; every
profile targets at least four DISTINCT leaves (a pair rule targets
two distinct leaves and counts both). No Codex gate. Corpus v1–v72
files are FROZEN. All v73 work lands as new files:
`gen_corpus_v73.py`, `corpus/parts_v73/`,
`corpus/train_v73_additions.jsonl`, `corpus/dev_v73_additions.jsonl`,
`corpus/holdout_v73.jsonl`, `corpus/BUILD_V73_LOG.md`,
`corpus/manifest_v73_addendum.json`, `verify_v73_rs.py`,
`verify_v73_holdout.py`, `verify_v73_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**106,454 train**, dev (incl. base) 4,783, holdouts total 11,285.
Coverage after v72 (strict, v3_coverage.py): **75,081 raw /
39,745 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,081 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v72, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v72 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present, type/range identical to the v72 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf:

- `/native/monitor/drop/match/ip/interval` uint32 0..4294967295
- `/native/monitor/drop/match/ip/threshold-count` uint32 1..4294967295
- `/native/monitor/event-trace/crypto/ikev2/error/size` uint32 1..1000000
- `/native/monitor/event-trace/crypto/ikev2/error/stacktrace/depth` uint8 1..16
- `/native/monitor/event-trace/crypto/ikev2/event/stacktrace/depth` uint8 1..16
- `/native/monitor/event-trace/crypto/ipsec/event/size` uint32 1..1000000
- `/native/monitor/event-trace/crypto/ipsec/exception/stacktrace/depth` uint8 1..16
- `/native/monitor/event-trace/dmvpn/crypto-options/crypto/size` uint32 1..1000000
- `/native/monitor/event-trace/dmvpn/nhrp/error-options/error/size` uint32 1..1000000
- `/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/size` uint32 1..1000000
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/rate-limiting` uint8 1..100
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/size` uint32 1..1000000
- `/native/monitor/event-trace/flexvpn/crypto-options/crypto/stacktrace/depth` uint8 1..16
- `/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/size` uint32 1..1000000
- `/native/monitor/event-trace/gdoi/coop/size` uint32 1..1000000
- `/native/monitor/event-trace/gdoi/infra/size` uint32 1..1000000
- `/native/monitor/event-trace/gdoi/registration/size` uint32 1..1000000
- `/native/monitor/event-trace/gdoi/rekey/size` uint32 1..1000000
- `/native/monitor/event-trace/isis/adj-trace/adj/size` uint32 1..1000000
- `/native/monitor/event-trace/isis/sr-trace/sr/size` uint32 1..1000000
- `/native/monitor/event-trace/tunnel/tunnel-options/size` uint32 1..1000000
- `/native/monitor/event-trace/tunnel/tunnel-options/stacktrace/depth` uint8 1..16
- `/native/monitor/session/filter/vlan/id` uint16 1..4094
- `/native/monitor/session/id` uint8 1..66
- `/native/monitor/session/source/vlan-list/vlan_set` uint16 1..4094
- `/native/monitor/session/source/vlan/vlan` uint16 1..4094
- `/native/monitor/session/type/erspan-destination/source/erspan-id` uint16 1..1023
- `/native/monitor/session/type/erspan-source/destination/erspan-id` uint16 1..1023
- `/native/monitor/session/type/erspan-source/destination/ip/dscp` uint16 0..63
- `/native/monitor/session/type/erspan-source/destination/ip/ttl` uint16 2..255
- `/native/monitor/session/type/erspan-source/destination/mtu` uint16 176..9000
- `/native/monitor/session/type/erspan-source/filter/sgt` uint16 0..65535
- `/native/monitor/session/type/erspan-source/source/vlan/vlan1` uint16 1..4094
- `/native/monitor/session/type/local/source/vlan/vlan1` uint16 1..4094

Predicate vocabulary (v38/v40/v42/v44/v68/v70 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout profiles use different predicates, thresholds
and question values from every train profile touching the same
leaf, so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate (in this tranche
the holdout profiles touch no train-profile leaf at all).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P213/P214 v70 holdout;
v71 and v72 authored no RS profiles). v73 train = **P215–P220**;
v73 holdout = **P221/P222** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules × 15
= 60 each, 360 total):

- **P215 monitor event-trace crypto standard**: (1) ikev2 error
  size cap 500000; (2) ikev2 error stacktrace depth floor 4; (3)
  ipsec event size multiple of 1000; (4) ikev2 event stacktrace
  depth exactly 8.
- **P216 monitor dmvpn and flexvpn standard**: (1) dmvpn crypto
  size cap 750000; (2) dmvpn nhrp error size floor 1000; (3)
  dmvpn tunnel size multiple of 10000; (4) flexvpn crypto
  stacktrace depth exactly 12.
- **P217 monitor gdoi and tunnel standard**: (1) gdoi coop size
  cap 250000; (2) gdoi rekey size floor 5000; (3) tunnel-options
  size multiple of 5000; (4) tunnel stacktrace depth exactly 4.
- **P218 monitor session standard**: (1) session id cap 32; (2)
  session source vlan floor 100; (3) erspan-source destination
  mtu multiple of 100; (4) erspan-source destination ip ttl
  exactly 64.
- **P219 monitor relation standard**: (1) pair — eigrp
  perf-events size must be below flexvpn tunnel size; (2) drop
  match ip threshold-count cap 1000000; (3) drop match ip
  interval floor 10; (4) eigrp perf-events rate-limiting
  exactly 50.
- **P220 monitor erspan standard**: (1) erspan-source
  destination erspan-id cap 512; (2) erspan-destination source
  erspan-id floor 100; (3) erspan-source destination ip dscp
  multiple of 8; (4) erspan-source filter sgt exactly 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST):

- **P221 monitor holdout standard**: (1) isis adj-trace size cap
  600000; (2) isis sr-trace size floor 2000; (3) session filter
  vlan id multiple of 100; (4) session source vlan-list vlan_set
  exactly 2000.
- **P222 monitor holdout relation standard**: (1) pair — gdoi
  infra size must be below gdoi registration size; (2) local
  source vlan vlan1 cap 2000; (3) erspan-source source vlan
  vlan1 floor 500; (4) ipsec exception stacktrace depth
  exactly 16.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v73** — RS P221/P222 only, split `held_out_v73`,
   zero prompt overlap against every v1–v72 file, gated
   in-generator.
2. **RS monitor** — P215–P220, prompt-deduped against ALL prior
   files + holdout-v73, splits by the v4 group-ordered quota
   (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v73_addendum with
   strict coverage before/after, BUILD_V73_LOG completion, git
   freeze check on v1–v72 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V73_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), and — per
  the v72 plan inventory — for the defining modules of most other
  never-probed subtrees (template, voice, line, controller,
  alarm-profile, diagnostic, bridge-domain, ethernet CFM/OAM,
  logging, route-map). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v73

With v73 the monitor tree has full IV/SR/TE/RS depth on the v72
probe map. Next frontiers: radius (21 GO / 1 NO-GO) + tacacs
(11 GO / 0 NO-GO) IV/SR/TE depth from the v72 plan's probe
inventory, then RS over that ground, cross-family compositions,
or new arbitrable ground. Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it). (The
full-corpus Tinker run launched 2026-12-04 at Avinash's direct
word in chat is separate work, observed running and left
untouched by this job; this tranche does no training, $0 spend.)
