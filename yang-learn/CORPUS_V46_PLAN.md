# Corpus v46 plan — DEPTH tranche 44 (RS, LISP rest-of-tree profiles)

Status: written 2026-12-03 BEFORE any v46 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v45 supplied IV/SR/TE depth over
the LISP rest-of-tree (the ground v24/v25 did not use) and explicitly
deferred RS to this tranche (the v43→v44 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
LISP rest-of-tree leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value(s)
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules
(v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-03, §1 — all
25 v45 §1 range paths present, ranges identical to the v45 §1
yangson-probed values, every class must/when-free). Design guard
from v23: no profile reuses the same leaf in two of its rules; every
profile targets at least four DISTINCT leaves (a pair rule targets
two distinct leaves and counts both). No Codex gate. Corpus v1–v45
files are FROZEN. All v46 work lands as new files:
`gen_corpus_v46.py`, `corpus/parts_v46/`,
`corpus/train_v46_additions.jsonl`, `corpus/dev_v46_additions.jsonl`,
`corpus/holdout_v46.jsonl`, `corpus/BUILD_V46_LOG.md`,
`corpus/manifest_v46_addendum.json`, `verify_v46_rs.py`,
`verify_v46_holdout.py`, `verify_v46_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**85,252 train**, dev (incl. base) 3,797, holdouts total 4,931.
Coverage after v45 (strict, v3_coverage.py): **74,981 raw /
39,645 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,981 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v45, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 25 v45 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present, type/range identical to the v45 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf. The 22 plain-container classes:

- `/native/router/lisp/ipv4/path-mtu-discovery/min` uint16 68..65535
- `/native/router/lisp/ipv6/path-mtu-discovery/max` uint16 68..65535
- `/native/router/lisp/ipv6/path-mtu-discovery/min` uint16 68..65535
- `/native/router/lisp/map-server/nmr/non-site-ttl` uint16 1..1440
- `/native/router/lisp/platform/resource-usage/local-host` uint8 1..100
- `/native/router/lisp/platform/resource-usage/warning` uint8 1..95
- `/native/router/lisp/service/ipv4/etr/map-cache-ttl` uint16 60..10080
- `/native/router/lisp/service/ipv4/itr/nmr-ttl` uint16 1..900
- `/native/router/lisp/service/ipv4/map-cache-limit/max-map-cache-entries` uint32 0..100000
- `/native/router/lisp/service/ipv4/map-cache-limit/warning-threshold` uint8 0..100
- `/native/router/lisp/service/ipv4/map-cache-persistent/interval` uint16 1..1440
- `/native/router/lisp/service/ipv4/registration-history/limit` uint32 0..1000000
- `/native/router/lisp/service/ipv4/site-registration/limit` uint32 1..4294967295
- `/native/router/lisp/service/ipv4/site-registration/warning-threshold` uint8 1..100
- `/native/router/lisp/service/ipv4/solicit-map-request/max-per-entry` uint8 1..100
- `/native/router/lisp/service/ipv4/solicit-map-request/suppression-time` uint16 1..600
- `/native/router/lisp/service/ipv4/distance/alt` uint8 1..255
- `/native/router/lisp/service/ipv6/etr/map-cache-ttl` uint16 60..10080
- `/native/router/lisp/service/ipv6/itr/nmr-ttl` uint16 1..900
- `/native/router/lisp/service/ethernet/etr/map-cache-ttl` uint16 60..10080
- `/native/router/lisp/service/ethernet/map-cache-limit/max-map-cache-entries` uint32 0..100000
- `/native/router/lisp/service/ethernet/site-registration/warning-threshold` uint8 1..100

The 3 list-bearing classes (entry keys are part of the state in
v45's IV records; RS rules predicate over the leaf value only, as
in every prior RS tranche):

- `/native/router/lisp/site/site-id` uint32 0..4294967295
- `/native/router/lisp/remote-locator-set/ipv4-address/weight` uint8 0..100
- `/native/router/lisp/locator-set/ip-address/priority-and-weight/weight` uint8 0..100

All 25 classes are used as rule targets across the 8 profiles
below (24 train rules + 8 holdout rules = 32 rule slots; the two
pair rules each target two distinct leaves). The two v45 §1
enumeration classes (site service-etr address-family, extranet
service-type) are NOT RS targets (numeric predicates only, the
v38/v40/v42/v44 convention — excluded at plan time, never
generated).

Predicate vocabulary (v38/v40/v42/v44 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P117/P118 v44
holdout). v46 train = **P119–P124**; v46 holdout = **P125/P126**
(reserved — never in any train/dev record; the generator asserts
this). Train profiles (4 rules × 15 = 60 each, 360 total):

- **P119 lisp rest mtu standard**: (1) ipv4 path-mtu-discovery
  min cap 2000; (2) ipv6 path-mtu-discovery max floor 1000;
  (3) ipv6 path-mtu-discovery min cap 9000; (4) map-server nmr
  non-site-ttl floor 100.
- **P120 lisp rest platform standard**: (1) platform
  resource-usage local-host cap 80; (2) platform resource-usage
  warning floor 20; (3) service ipv4 etr map-cache-ttl cap 7200;
  (4) service ipv4 itr nmr-ttl floor 60.
- **P121 lisp rest cache standard**: (1) service ipv4
  map-cache-limit max-map-cache-entries cap 50000; (2) service
  ipv4 map-cache-limit warning-threshold floor 10; (3) service
  ipv4 map-cache-persistent interval multiple of 60; (4) service
  ipv4 registration-history limit floor 1000.
- **P122 lisp rest registration standard**: (1) service ipv4
  site-registration limit cap 100000; (2) service ipv4
  site-registration warning-threshold floor 25; (3) service ipv4
  solicit-map-request max-per-entry cap 50; (4) service ipv4
  solicit-map-request suppression-time floor 30.
- **P123 lisp rest service standard**: (1) service ipv4 distance
  alt cap 200; (2) service ipv6 etr map-cache-ttl floor 120;
  (3) service ipv6 itr nmr-ttl cap 600; (4) service ethernet etr
  map-cache-ttl multiple of 100.
- **P124 lisp rest relation standard**: (1) pair — remote-locator-set
  ipv4-address weight below locator-set ip-address
  priority-and-weight weight; (2) service ethernet map-cache-limit
  max-map-cache-entries floor 2000; (3) service ethernet
  site-registration warning-threshold cap 90; (4) site site-id
  exactly 4242.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P125 lisp rest reserved standard**: (1) ipv4
  path-mtu-discovery min floor 500; (2) service ipv4 etr
  map-cache-ttl floor 300; (3) service ipv4 map-cache-limit
  max-map-cache-entries floor 5000; (4) service ipv4
  site-registration warning-threshold cap 75.
- **P126 lisp rest holdout relation standard**: (1) pair —
  service ipv4 etr map-cache-ttl below service ipv6 etr
  map-cache-ttl; (2) platform resource-usage local-host floor
  30; (3) service ipv4 site-registration limit floor 5000;
  (4) service ipv4 solicit-map-request max-per-entry floor 5.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v46** — RS P125/P126 only, split `held_out_v46`,
   zero prompt overlap against every v1–v45 file, gated
   in-generator.
2. **RS LISP rest-of-tree** — P119–P124, prompt-deduped against
   ALL prior files + holdout-v46, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v46_addendum with
   strict coverage before/after, BUILD_V46_LOG completion, git
   freeze check on v1–v45 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V46_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v46

With v46 the LISP rest-of-tree has full IV/SR/TE/RS depth on the
v45 probe map. Remaining frontiers: second pass for the remaining
first-pass family (policy rest-of-tree), cross-family
compositions, or new arbitrable ground. Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it).
