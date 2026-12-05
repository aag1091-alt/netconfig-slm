# Corpus v77 plan — DEPTH tranche 75 (RS, cef + device-tracking + vlan profiles)

Status: written 2026-12-05 BEFORE any v77 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v76 supplied IV/SR/TE depth over
the 54 yangson-arbitrable cef + device-tracking + vlan classes and
explicitly deferred RS to this tranche (the v74→v75 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) v76-ground cef/device-tracking/vlan leaves, 15 questions per
rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the rule
text and the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-05, §1 — all
46 chosen paths present, ranges identical to the v76 §1
yangson-probed values, every class must/when-free).
Supply note: the v76 GO set carries **46 range classes** (the other
8 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75 convention). 46 distinct leaves
cannot all be covered by the 32 rule slots of the standard
8-profile × 4-rule shape, so this tranche covers 33 of them (24
train rules are globally leaf-disjoint; the 2 holdout profiles touch
9 further leaves, one holdout rule being a pair over two leaves) and
discloses the 13 uncovered leaves in §1 rather than padding: every
profile targets at least four DISTINCT leaves and no profile reuses
the same leaf in two of its rules (the v23 guard, held in full).
RS rules predicate over the leaf value in the prompt only, so the
key-target / choice-case chain shapes that made some classes IV-only
for SR/TE in v76 do not restrict RS (the v48 precedent). Holdout
profiles touch only leaves unused in train, with different
predicates, thresholds and question values from every train profile,
so holdout prompts are disjoint from train prompts by construction
as well as by the zero-overlap gate. No Codex gate. Corpus v1–v76
files are FROZEN. All v77 work lands as new files:
`gen_corpus_v77.py`, `corpus/parts_v77/`,
`corpus/train_v77_additions.jsonl`,
`corpus/dev_v77_additions.jsonl`, `corpus/holdout_v77.jsonl`,
`corpus/BUILD_V77_LOG.md`, `corpus/manifest_v77_addendum.json`,
`verify_v77_rs.py`, `verify_v77_holdout.py`,
`verify_v77_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**108,063 train**, dev (incl. base) 4,945, holdouts total 11,816.
Coverage after v76 (strict, v3_coverage.py): **75,085 raw /
39,749 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,085 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v76, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 46 v76 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present (transparent form), type/range identical to the v76 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Cef (19 range classes, all under `/native/cef`):

- `/native/cef/table/consistency-check/ipv4/auto-repair/delay` uint16 10..300
- `/native/cef/table/consistency-check/ipv4/auto-repair/holddown` uint16 300..3000
- `/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv6/auto-repair/delay` uint16 10..300
- `/native/cef/table/consistency-check/ipv6/auto-repair/holddown` uint16 300..3000
- `/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/period` uint16 30..3600
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/count` uint16 2..10000
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/period` uint16 30..3600
- `/native/cef/table/rate-monitor-period` uint8 1..60

Device-tracking (17 range classes, all under `/native/device-tracking`):

- `/native/device-tracking/binding/down-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/max-entries/entry` uint32 1..1000000
- `/native/device-tracking/binding/max-entries/mac-limit` uint32 1..100000
- `/native/device-tracking/binding/max-entries/port-limit` uint32 1..100000
- `/native/device-tracking/binding/max-entries/vlan-limit` uint32 1..200000
- `/native/device-tracking/binding/reachable-lifetime/down-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/reachable-lifetime/stale-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/reachable-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/stale-lifetime/down-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/stale-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/binding/vlan/numbers` uint16 1..4096
- `/native/device-tracking/policy/limit/address-count` uint16 1..32000
- `/native/device-tracking/policy/limit/address-count-config/address-count` uint16 1..32000
- `/native/device-tracking/policy/limit/address-count-config/ipv4-per-mac/address-count` uint16 1..1000
- `/native/device-tracking/policy/limit/address-count-config/ipv6-per-mac/address-count` uint16 1..1000
- `/native/device-tracking/policy/tracking/enable-tracking/reachable-lifetime/seconds` uint32 1..86400
- `/native/device-tracking/tracking/retry-interval` uint16 1..3600

Vlan (10 range classes, all under `/native/vlan`):

- `/native/vlan/access-log/maxflow` uint16 0..2048
- `/native/vlan/access-log/ratelimit` uint16 10..5000
- `/native/vlan/access-log/threshold` uint32 0..2147483647
- `/native/vlan/access-map/value` uint16 0..65535
- `/native/vlan/configuration/member/evpn-instance/evpn-instance` uint16 1..65535
- `/native/vlan/configuration/member/evpn-instance/vni` uint32 4096..16777215
- `/native/vlan/configuration/member/vni` uint32 4096..16777215
- `/native/vlan/configuration/vlan-id` uint16 1..4094
- `/native/vlan/filter/vlan-lists` uint16 1..4094
- `/native/vlan/vlan-list/id` uint16 1..4094

NOT RS targets (enumerations, IV/SR/TE depth only, per the
numeric-predicates-only convention): device-tracking export
oper-data, device-tracking policy device-role-config, the two
device-tracking pref-limit classes, vlan access-map action, vlan
internal allocation policy, vlan-list state, vlan-list uni-vlan.

NOT covered by any v77 profile (13 of the 46 range leaves; they
keep their v76 IV/SR/TE depth only — the standard 32-slot shape
cannot cover a 46-leaf supply, disclosed here, never padded):
cef scan-rib-ios period ipv4; cef scan-ios-rib period ipv6; cef
scan-lc-rp period ipv6; cef scan-rp-lc count ipv6; cef scan-rp-lc
period ipv6; device-tracking reachable-lifetime down-lifetime
seconds; device-tracking reachable-lifetime stale-lifetime
seconds; device-tracking stale-lifetime down-lifetime seconds;
device-tracking binding vlan numbers; device-tracking
address-count-config address-count; device-tracking
enable-tracking reachable-lifetime seconds; vlan access-map
value; vlan-list id.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75 style): cap,
floor, multiple, exactly, and one pair comparison per profile at
most ("X must be below Y", both values in the question; pair
nouns carry no standalone digits). Every tested value lies inside
the leaf's base schema range — the profile is always the stricter
constraint. Holdout profiles use leaves unused in train, so no
holdout rule touches a train leaf at all.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P229/P230 v75 holdout;
v76 authored no RS profiles). v77 train = **P231–P236**; v77
holdout = **P237/P238** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules × 15
= 60 each, 360 total):

- **P231 cef ipv4 standard**: (1) cef ipv4 auto-repair delay
  cap 120; (2) cef ipv4 auto-repair holddown floor 600; (3) cef
  ipv4 scan-ios-rib count multiple of 100; (4) cef ipv4
  scan-ios-rib period exactly 300.
- **P232 cef ipv6 and rate standard**: (1) cef ipv6 auto-repair
  delay floor 30; (2) cef ipv6 auto-repair holddown cap 1800;
  (3) cef ipv6 scan-ios-rib count multiple of 50; (4) cef
  rate-monitor-period exactly 15.
- **P233 cef scan standard**: (1) cef ipv4 scan-lc-rp count cap
  5000; (2) cef ipv4 scan-lc-rp period floor 60; (3) cef ipv4
  scan-rp-lc count multiple of 250; (4) cef ipv4 scan-rp-lc
  period exactly 600.
- **P234 device-tracking binding standard**: (1) device-tracking
  max-entries entry cap 500000; (2) device-tracking max-entries
  mac-limit floor 1000; (3) device-tracking max-entries
  port-limit multiple of 1000; (4) device-tracking max-entries
  vlan-limit exactly 100000.
- **P235 device-tracking lifetime standard**: (1) device-tracking
  binding down-lifetime seconds cap 3600; (2) device-tracking
  binding reachable-lifetime seconds floor 7200; (3)
  device-tracking binding stale-lifetime seconds multiple of
  3600; (4) device-tracking policy address-count exactly 16000.
- **P236 vlan standard**: (1) vlan access-log maxflow cap 1024;
  (2) vlan access-log ratelimit floor 100; (3) vlan evpn-instance
  vni multiple of 4096; (4) vlan filter vlan-lists exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST):

- **P237 cef and device-tracking holdout standard**: (1) cef
  ipv4 scan-rib-ios count floor 100; (2) device-tracking
  retry-interval cap 600; (3) vlan access-log threshold multiple
  of 1000000; (4) device-tracking ipv4-per-mac address-count
  exactly 500.
- **P238 vlan holdout standard**: (1) pair — vlan configuration
  member evpn-instance must be below vlan configuration member
  vni; (2) vlan configuration vlan-id cap 2000; (3)
  device-tracking ipv6-per-mac address-count floor 100; (4) cef
  ipv6 scan-lc-rp count multiple of 200.

Leaf accounting: train rules touch 24 leaf-slots over 24 distinct
range leaves (globally leaf-disjoint across all six train
profiles); holdout rules touch 9 further distinct leaves (the
P238 pair counts two slots). 33 of the 46 range leaves are
covered by v77; within-profile leaf-disjointness holds for all
eight profiles (P231 4 distinct, P232 4, P233 4, P234 4, P235 4,
P236 4, P237 4, P238 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v77** — RS P237/P238 only, split `held_out_v77`,
   zero prompt overlap against every v1–v76 file, gated
   in-generator.
2. **RS cef+device-tracking+vlan** — P231–P236, prompt-deduped
   against ALL prior files + holdout-v77, splits by the v4
   group-ordered quota (quota 24: 360 records → train 335 / dev
   25 expected).
3. **Finalize** — additions assembly, manifest_v77_addendum with
   strict coverage before/after, BUILD_V77_LOG completion, git
   freeze check on v1–v76 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V77_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  and for Cisco-IOS-XE-mdns-gateway (v76 §1). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v77

With v77 the cef, device-tracking and vlan trees have full
IV/SR/TE/RS depth on the v76 probe map (RS over 33 of the 46 range
classes; the 8 enumeration classes and the 13 disclosed range
leaves keep IV/SR/TE depth only). Next frontiers: cross-family
compositions, or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
(The full-corpus Tinker run launched 2026-12-04 at Avinash's
direct word in chat is separate work, observed running and left
untouched by this job; this tranche does no training, $0 spend.)
