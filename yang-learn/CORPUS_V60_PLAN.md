# Corpus v60 plan — DEPTH tranche 58 (RS, flow rest-of-tree profiles)

Status: written 2026-12-04 BEFORE any v60 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v59 supplied IV/SR/TE depth over
the 158 yangson-arbitrable flow rest-of-tree classes and explicitly
deferred RS to this tranche (the v57→v58 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v59-ground flow leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value(s)
back out of the prompt. RS records carry `validation: {tool: none}`
— no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all 32
chosen paths present, ranges identical to the v59 §1 yangson-probed
values, every class must/when-free and "plain" (IV + SR/TE eligible)
in the v59 §1 classification). Design guard from v23: no profile
reuses the same leaf (source path) in two of its rules; every
profile targets at least four DISTINCT leaves (a pair rule targets
two distinct leaves and counts both). No Codex gate. Corpus v1–v59
files are FROZEN. All v60 work lands as new files:
`gen_corpus_v60.py`, `corpus/parts_v60/`,
`corpus/train_v60_additions.jsonl`, `corpus/dev_v60_additions.jsonl`,
`corpus/holdout_v60.jsonl`, `corpus/BUILD_V60_LOG.md`,
`corpus/manifest_v60_addendum.json`, `verify_v60_rs.py`,
`verify_v60_holdout.py`, `verify_v60_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**98,525 train**, dev (incl. base) 4,265, holdouts total 8,827.
Coverage after v59 (strict, v3_coverage.py): **75,056 raw /
39,720 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,056 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v59, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 32 chosen v59 §1 range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present, type/range identical to the v59 §1 yangson-probed
values, `must=[]` / `when=[]` on every leaf. All 32 are "plain"
classes in the v59 §1 classification (IV + SR/TE eligible there);
the remaining v59 range classes keep their v59 IV/SR/TE depth
only — RS targets are a representative, noun-distinct subset, as
in every prior RS tranche, never padded to exhaust the supply.

- `/native/flow/exporter/dscp` uint8 0..63
- `/native/flow/exporter/mtu` uint16 1..65535
- `/native/flow/exporter/option/interface-table/timeout` uint32 1..86400
- `/native/flow/exporter/option/sampler-table/export-spread` uint32 1..86400
- `/native/flow/exporter/template/data/timeout` uint32 1..86400
- `/native/flow/monitor/cache/entries` uint32 16..2000000
- `/native/flow/monitor/cache/timeout/active` uint32 1..604800
- `/native/flow/monitor/cache/timeout/inactive` uint32 1..604800
- `/native/flow/monitor/cache/timeout/synchronized` uint32 1..86400
- `/native/flow/monitor/cache/timeout/update` uint32 1..604800
- `/native/flow/monitor/history/size` uint8 0..60
- `/native/flow/monitor/history/timeout` uint8 1..30
- `/native/flow/record/collect/ipv4/destination/mask/minimum-mask` uint8 1..32
- `/native/flow/record/collect/ipv4/section/header/size` uint16 1..1200
- `/native/flow/record/collect/ipv6/source/mask/minimum-mask` uint8 1..128
- `/native/flow/record/collect/ipv6/destination/mask/minimum-mask` uint8 1..128
- `/native/flow/record/collect/ipv6/section/header/size` uint16 1..1200
- `/native/flow/record/match/ipv6/section/payload/size` uint16 1..1200
- `/native/flow/record/match/ipv4/section/payload/size` uint16 1..1200
- `/native/flow/record/match/ipv6/source/mask/minimum-mask` uint8 1..128
- `/native/flow/record/default/match/ipv4/source/prefix/minimum-mask` uint8 1..32
- `/native/flow/file-export/default/file/max-count` uint8 1..10
- `/native/flow/file-export/default/file/max-size` uint8 1..50
- `/native/flow/file-export/default/file/max-create-interval` uint8 1..60
- `/native/flow/file-export/default/destination-cfg/dest-port` uint32 1..65535
- `/native/flow/exporter/option/application-table/timeout` uint32 1..86400
- `/native/flow/exporter/option/application-attributes/timeout` uint32 1..86400
- `/native/flow/exporter/option/exporter-stats/export-spread` uint32 1..86400
- `/native/flow/exporter/option/vrf-table/timeout` uint32 1..86400
- `/native/flow/exporter/option/interface-table/export-spread` uint32 1..86400
- `/native/flow/record/collect/ipv4/source/mask/minimum-mask` uint8 1..32
- `/native/flow/record/collect/ipv4/source/prefix/minimum-mask` uint8 1..32
- `/native/flow/record/collect/ipv6/destination/prefix/minimum-mask` uint8 1..128
- `/native/flow/record/collect/ipv4/destination/prefix/minimum-mask` uint8 1..32

Predicate vocabulary (v38/v40/v42/v44/v46/v54/v56/v58 style): cap,
floor, multiple, exactly, and one pair comparison per profile at
most ("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2 — the
holdout profiles use leaves the train profiles do not touch at
all, so disjointness is structural).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P165/P166 v58
holdout; v59 authored no RS profiles). v60 train =
**P167–P172**; v60 holdout = **P173/P174** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P167 flow exporter standard**: (1) exporter dscp cap 46;
  (2) exporter mtu floor 1280; (3) exporter option
  interface-table timeout cap 3600; (4) exporter option
  sampler-table export-spread multiple of 60.
- **P168 flow monitor cache standard**: (1) monitor cache
  entries cap 500000; (2) monitor cache timeout active floor
  60; (3) monitor cache timeout inactive cap 300; (4) monitor
  history size exactly 30.
- **P169 flow record collect standard**: (1) record collect
  ipv4 destination mask minimum-mask floor 24; (2) record
  collect ipv4 section header size cap 200; (3) record collect
  ipv6 source mask minimum-mask multiple of 8; (4) record match
  ipv6 section payload size floor 100.
- **P170 flow file-export standard**: (1) file-export default
  file max-count cap 8; (2) file-export default file max-size
  floor 10; (3) file-export default file max-create-interval
  multiple of 5; (4) file-export default destination-cfg
  dest-port exactly 8080.
- **P171 flow timeout relation standard**: (1) pair — exporter
  template data timeout must be below monitor cache timeout
  update; (2) monitor cache timeout synchronized cap 7200;
  (3) record collect ipv6 destination mask minimum-mask floor
  64; (4) record default match ipv4 source prefix minimum-mask
  cap 28.
- **P172 flow exporter option standard**: (1) exporter option
  application-table timeout cap 1800; (2) exporter option
  exporter-stats export-spread floor 120; (3) exporter option
  vrf-table timeout multiple of 300; (4) record collect ipv6
  section header size cap 256.

Holdout profiles (4 rules × 15 = 60 each, 120 total; thresholds
and question values disjoint from the train profiles' per leaf —
holdout leaves are disjoint from train leaves by construction):

- **P173 flow reserved standard**: (1) record collect ipv4
  source mask minimum-mask floor 16; (2) record match ipv4
  section payload size cap 512; (3) exporter option
  interface-table export-spread floor 60; (4) monitor history
  timeout exactly 15.
- **P174 flow holdout relation standard**: (1) pair — record
  collect ipv4 destination prefix minimum-mask must be below
  record collect ipv6 destination prefix minimum-mask;
  (2) exporter option application-attributes timeout cap 900;
  (3) record collect ipv4 source prefix minimum-mask floor 8;
  (4) record match ipv6 source mask minimum-mask multiple
  of 16.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v60** — RS P173/P174 only, split `held_out_v60`,
   zero prompt overlap against every v1–v59 file, gated
   in-generator.
2. **RS flow rest-of-tree** — P167–P172, prompt-deduped against
   ALL prior files + holdout-v60, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v60_addendum with
   strict coverage before/after, BUILD_V60_LOG completion, git
   freeze check on v1–v59 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V60_LOG.md entry → commit,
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

## 5. After v60

With v60 the flow rest-of-tree has full IV/SR/TE/RS depth on the
v59 probe map. Remaining frontiers: cross-family compositions or
new arbitrable ground. Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
