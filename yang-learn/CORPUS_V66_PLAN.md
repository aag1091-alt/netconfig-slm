# Corpus v66 plan — DEPTH tranche 64 (RS, mpls profiles)

Status: written 2026-12-04 BEFORE any v66 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v65 supplied IV/SR/TE depth over
the 106 yangson-arbitrable mpls classes and explicitly deferred RS
to this tranche (the v63→v64 pattern). This tranche supplies that
RS: hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) v65-ground
mpls leaves, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by fresh
checker code that parses the rule text and the tested value(s) back
out of the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23/v25/v27/v29/v31/
v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
34 chosen paths present, ranges identical to the v65 §1
yangson-probed values, every class must/when-free and "plain"
(IV + SR/TE eligible) in the v65 §1 classification). Design guard
from v23: no profile reuses the same leaf (source path) in two of
its rules; every profile targets at least four DISTINCT leaves (a
pair rule targets two distinct leaves and counts both). No Codex
gate. Corpus v1–v65 files are FROZEN. All v66 work lands as new
files: `gen_corpus_v66.py`, `corpus/parts_v66/`,
`corpus/train_v66_additions.jsonl`, `corpus/dev_v66_additions.jsonl`,
`corpus/holdout_v66.jsonl`, `corpus/BUILD_V66_LOG.md`,
`corpus/manifest_v66_addendum.json`, `verify_v66_rs.py`,
`verify_v66_holdout.py`, `verify_v66_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**102,995 train**, dev (incl. base) 4,512, holdouts total 10,225.
Coverage after v65 (strict, v3_coverage.py): **75,072 raw /
39,736 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,072 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v65, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v65 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v65 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 34 are "plain"
classes in the v65 §1 classification (IV + SR/TE eligible there);
the remaining v65 range classes keep their v65 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/mpls/discovery/vpn/interval` uint32 1..86400
- `/native/mpls/export/interval` uint16 0..10080
- `/native/mpls/ip/ttl-expiration/pop` uint8 1..6
- `/native/mpls/label/range/min` uint32 16..1048575
- `/native/mpls/ldp/enable2/discovery/hello/holdtime` uint16 1..65535
- `/native/mpls/ldp/enable2/discovery/hello/interval` uint16 1..65535
- `/native/mpls/ldp/enable2/discovery/targeted-hello/holdtime` uint16 1..65535
- `/native/mpls/ldp/enable2/discovery/targeted-hello/interval` uint16 1..65535
- `/native/mpls/ldp/enable2/graceful-restart/timers/forwarding-holding` uint16 30..600
- `/native/mpls/ldp/enable2/graceful-restart/timers/max-recovery` uint16 15..600
- `/native/mpls/ldp/enable2/graceful-restart/timers/neighbor-liveness` uint16 5..600
- `/native/mpls/ldp/enable2/holdtime` uint32 15..2147483
- `/native/mpls/traffic-eng/auto-tunnel/backup/tunnel-num/min-max/min` uint16 0..65535
- `/native/mpls/traffic-eng/auto-tunnel/mesh/tunnel-num/min-max/min` uint16 0..65535
- `/native/mpls/traffic-eng/auto-bw/timers/frequency` uint32 1..604800
- `/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/duration` uint32 0..604800
- `/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/interval` uint32 0..604800
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/adjustment-threshold` uint8 1..99
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/frequency` uint32 300..604800
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/limit` uint8 1..10
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/overflow-threshold` uint8 1..99
- `/native/mpls/traffic-eng/fast-reroute/timers/promotion` uint32 0..604800
- `/native/mpls/traffic-eng/link-management/timers/bandwidth-hold` uint16 1..300
- `/native/mpls/traffic-eng/link-management/timers/periodic-flooding` uint16 0..3600
- `/native/mpls/traffic-eng/reoptimize/timers/frequency` uint32 0..604800
- `/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/priority` uint8 0..7
- `/native/mpls/traffic-eng/pcc/peer/ipv4/precedence` uint8 0..255
- `/native/mpls/traffic-eng/reoptimize/timers/delay/after-frr` uint8 0..120
- `/native/mpls/traffic-eng/reoptimize/timers/delay/cleanup` uint8 0..60
- `/native/mpls/traffic-eng/path-selection/invalidation/value` int32 0..60000
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/path-selection/invalidation/value` int32 0..60000
- `/native/mpls/traffic-eng/topology/holddown/sigerr` uint16 0..300
- `/native/mpls/traffic-eng/trace/buffer-size/error` uint16 1..500
- `/native/mpls/traffic-eng/trace/buffer-size/warning` uint8 1..250

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56/v58/v60/v62/v64
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint. Holdout thresholds and question values are
disjoint from the train profiles' by construction (per leaf, §2 —
the holdout profiles use leaves the train profiles do not touch
at all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P189/P190 v64
holdout; v65 authored no RS profiles). v66 train =
**P191–P196**; v66 holdout = **P197/P198** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P191 mpls discovery and label standard**:
  (1) discovery vpn interval cap 43200; (2) export interval
  floor 60; (3) label range min multiple of 16; (4) ip
  ttl-expiration pop exactly 3.
- **P192 mpls ldp hello standard**: (1) ldp hello holdtime
  cap 180; (2) ldp hello interval floor 5; (3) ldp
  targeted-hello holdtime multiple of 15; (4) ldp
  targeted-hello interval exactly 15.
- **P193 mpls ldp graceful-restart standard**: (1)
  graceful-restart forwarding-holding cap 300; (2)
  graceful-restart max-recovery floor 60; (3)
  graceful-restart neighbor-liveness multiple of 10;
  (4) ldp holdtime exactly 900.
- **P194 mpls traffic-eng auto-tunnel relation standard**:
  (1) pair — auto-tunnel backup tunnel-num min must be below
  auto-tunnel mesh tunnel-num min; (2) auto-bw timers
  frequency cap 86400; (3) auto-tunnel backup removal unused
  duration floor 3600; (4) auto-tunnel backup removal unused
  interval multiple of 3600.
- **P195 mpls traffic-eng lsp auto-bw standard**: (1) lsp
  auto-bw adjustment-threshold cap 50; (2) lsp auto-bw
  frequency floor 3600; (3) lsp auto-bw overflow-limit limit
  multiple of 2; (4) lsp auto-bw overflow-limit
  overflow-threshold exactly 25.
- **P196 mpls traffic-eng timers standard**: (1) fast-reroute
  promotion cap 3600; (2) link-management bandwidth-hold
  floor 30; (3) link-management periodic-flooding multiple
  of 60; (4) reoptimize timers frequency exactly 86400.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P197 mpls holdout ds-te and reoptimize standard**:
  (1) ds-te te-class priority cap 3; (2) pcc peer ipv4
  precedence floor 10; (3) reoptimize delay after-frr
  multiple of 10; (4) reoptimize delay cleanup exactly 30.
- **P198 mpls holdout relation standard**: (1) pair —
  traffic-eng path-selection invalidation value must be below
  lsp path-selection invalidation value; (2) topology
  holddown sigerr cap 150; (3) trace buffer-size error floor
  100; (4) trace buffer-size warning multiple of 25.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v66** — RS P197/P198 only, split `held_out_v66`,
   zero prompt overlap against every v1–v65 file, gated
   in-generator.
2. **RS mpls** — P191–P196, prompt-deduped against
   ALL prior files + holdout-v66, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v66_addendum with
   strict coverage before/after, BUILD_V66_LOG completion, git
   freeze check on v1–v65 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V66_LOG.md entry → commit,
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

## 5. After v66

With v66 the mpls tree has full IV/SR/TE/RS depth on the v65
probe map. Next frontiers: the other subtrees probed in v61
plan §1 (segment-routing 76 GO, cts 32 GO, object-group 43 GO),
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name
as he stated it).
