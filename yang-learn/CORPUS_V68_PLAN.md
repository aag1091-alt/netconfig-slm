# Corpus v68 plan — DEPTH tranche 66 (RS, segment-routing profiles)

Status: written 2026-12-04 BEFORE any v68 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v67 supplied IV/SR/TE depth over
the 76 yangson-arbitrable segment-routing classes and explicitly
deferred RS to this tranche (the v65→v66 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v67-ground segment-routing leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts`, and
every rule's source path is a real constrained fact in that supply
(re-verified 2026-12-04, §1 — all 34 chosen paths present, ranges
identical to the v67 §1 yangson-probed values, every class
must/when-free). Note on class eligibility: only 18 of the v67
range classes are "plain" (IV + SR/TE eligible), fewer than the 34
distinct leaves the standard RS layout needs, so the chosen subset
also includes choice/case-chain and list-key range classes. That is
sound for RS: a profile rule is a predicate over a leaf VALUE only —
no yangson instance state is built for RS records in any tranche —
and every chosen leaf's range was yangson-arbitrated in v67 §1.
Design guard from v23: no profile reuses the same leaf (source
path) in two of its rules; every profile targets at least four
DISTINCT leaves (a pair rule targets two distinct leaves and counts
both). No Codex gate. Corpus v1–v67 files are FROZEN. All v68 work
lands as new files: `gen_corpus_v68.py`, `corpus/parts_v68/`,
`corpus/train_v68_additions.jsonl`, `corpus/dev_v68_additions.jsonl`,
`corpus/holdout_v68.jsonl`, `corpus/BUILD_V68_LOG.md`,
`corpus/manifest_v68_addendum.json`, `verify_v68_rs.py`,
`verify_v68_holdout.py`, `verify_v68_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**103,988 train**, dev (incl. base) 4,593, holdouts total 10,545.
Coverage after v67 (strict, v3_coverage.py): **75,073 raw /
39,737 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,073 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v67, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 34 chosen v67 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present exactly once, type/range identical to the v67 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf. The
remaining v67 range classes keep their v67 IV/SR/TE depth only —
RS targets are a representative, noun-distinct subset, as in every
prior RS tranche, never padded to exhaust the supply.

- `/native/segment-routing/mpls/global-block/range-start` uint32 16..1048575
- `/native/segment-routing/mpls/local-block/range-start` uint32 16..1048575
- `/native/segment-routing/srv6/encapsulation/hop-limit/count` uint32 1..255
- `/native/segment-routing/srv6/encapsulation/mtu/value` uint32 1280..9960
- `/native/segment-routing/srv6/locators/locator/algorithm` uint32 128..255
- `/native/segment-routing/srv6/sid/holdtime` uint32 0..60
- `/native/segment-routing/traffic-eng/affinity-map/name/bit-position` uint8 0..31
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/identifier` uint16 1..65535
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/bandwidth` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/algorithm` uint32 128..255
- `/native/segment-routing/traffic-eng/on-demand/performance-measurement/delay-measurement-config/reverse-path/label` uint32 16..1048575
- `/native/segment-routing/traffic-eng/policy/binding-sid/mpls` uint32 16..1048575
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/association-group/identifier` uint16 1..65535
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/bandwidth` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/segments/algorithm` uint32 128..255
- `/native/segment-routing/traffic-eng/policy/color-endpoint/color` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/policy/performance-measurement/delay-measurement-config/reverse-path/label` uint32 16..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number` uint32 128..255
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number` uint32 128..255
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/preference` uint32 1..65535
- `/native/segment-routing/traffic-eng/on-demand/color` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/pcc/profile/id` uint32 1..65534
- `/native/segment-routing/traffic-eng/segment-list/index/index` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/forward-class-value` uint32 0..7
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/per-flow/forward-class/value/forward-class-value` uint32 0..7
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range-start` uint32 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range` uint32 1..1048575
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/relative` uint8 0..100
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/sid-limit` uint8 1..255
- `/native/segment-routing/traffic-eng/pcc/pce/pce-ipv4-list/preference` uint8 1..255
- `/native/segment-routing/traffic-eng/pcc/pce/pce-ipv6-list/preference` uint8 1..255
- `/native/segment-routing/traffic-eng/segment-list/index/mpls/label` uint32 16..1048575
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/explicit/segment-list/weight` uint32 1..4294967295
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/explicit/segment-list/weight` uint32 1..4294967295

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56/v58/v60/v62/v64/
v66 style): cap, floor, multiple, exactly, and one pair comparison
per profile at most ("X must be below Y", both values in the
question; pair nouns carry no standalone digits). Every tested
value lies inside the leaf's base schema range — the profile is
always the stricter constraint. Holdout thresholds and question
values are disjoint from the train profiles' by construction (per
leaf, §2 — the holdout profiles use leaves the train profiles do
not touch at all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P197/P198 v66 holdout;
v67 authored no RS profiles). v68 train = **P199–P204**; v68
holdout = **P205/P206** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P199 segment-routing mpls blocks and srv6 encapsulation
  standard**: (1) mpls global-block range-start cap 100000;
  (2) mpls local-block range-start floor 1000; (3) srv6
  encapsulation hop-limit count multiple of 16; (4) srv6
  encapsulation mtu value exactly 9000.
- **P200 segment-routing srv6 and affinity standard**: (1) srv6
  locator algorithm cap 200; (2) srv6 sid holdtime floor 10;
  (3) traffic-eng affinity-map bit-position multiple of 4;
  (4) traffic-eng on-demand association-group identifier
  exactly 100.
- **P201 segment-routing on-demand constraints standard**:
  (1) on-demand constraints bandwidth cap 1000000000; (2)
  on-demand segments algorithm floor 160; (3) on-demand
  reverse-path label multiple of 1024; (4) traffic-eng policy
  binding-sid mpls exactly 16000.
- **P202 segment-routing policy constraints standard**:
  (1) policy association-group identifier cap 5000; (2) policy
  constraints bandwidth floor 1000000; (3) policy segments
  algorithm multiple of 16; (4) policy color-endpoint color
  exactly 1000.
- **P203 segment-routing flex-algo relation standard**:
  (1) pair — connected-prefix-sid-map flex-algo number must be
  below mapping-server flex-algo number; (2) policy reverse-path
  label cap 500000; (3) on-demand preference floor 100;
  (4) on-demand color multiple of 1000.
- **P204 segment-routing lists and forward-class standard**:
  (1) traffic-eng pcc profile id cap 1000; (2) traffic-eng
  segment-list index floor 10000; (3) on-demand forward-class
  value multiple of 2; (4) policy forward-class value
  exactly 3.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P205 segment-routing holdout prefix-sid standard**:
  (1) connected-prefix-sid-map prefixes index range-start cap
  250000; (2) mapping-server prefixes absolute range floor
  5000; (3) on-demand metric margin relative multiple of 10;
  (4) on-demand metric sid-limit exactly 64.
- **P206 segment-routing holdout relation standard**: (1) pair —
  traffic-eng pcc pce ipv4-list preference must be below
  traffic-eng pcc pce ipv6-list preference; (2) traffic-eng
  segment-list mpls label cap 200000; (3) on-demand
  segment-list weight floor 5000; (4) policy segment-list
  weight multiple of 10000.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v68** — RS P205/P206 only, split `held_out_v68`,
   zero prompt overlap against every v1–v67 file, gated
   in-generator.
2. **RS segment-routing** — P199–P204, prompt-deduped against
   ALL prior files + holdout-v68, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v68_addendum with
   strict coverage before/after, BUILD_V68_LOG completion, git
   freeze check on v1–v67 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V68_LOG.md entry → commit,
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

## 5. After v68

With v68 the segment-routing tree has full IV/SR/TE/RS depth on
the v67 probe map. Next frontiers: the other subtrees probed in
v61 plan §1 (cts 32 GO, object-group 43 GO), cross-family
compositions, or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
