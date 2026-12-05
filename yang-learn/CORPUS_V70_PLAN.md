# Corpus v70 plan — DEPTH tranche 68 (RS, cts profiles)

Status: written 2026-12-04 BEFORE any v70 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v69 supplied IV/SR/TE depth over
the 31 yangson-arbitrable cts classes and explicitly deferred RS to
this tranche (the v67→v68 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v69-ground cts
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
20 chosen paths present, ranges identical to the v69 §1
yangson-probed values, every class must/when-free).
Supply note: the v69 GO set carries only **20 range classes** (the
other 11 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v42/v44 convention). 20 leaves
cannot fill 32 rule slots with leaf-disjoint profiles, so this
tranche follows the v44 pattern instead of the v68 one: leaves are
reused ACROSS profiles (with different predicates, thresholds and
question values), never within one profile. Design guard from v23:
no profile reuses the same leaf in two of its rules; every profile
targets at least four DISTINCT leaves (a pair rule targets two
distinct leaves and counts both). All 20 range classes are used as
rule targets across the 8 profiles. No Codex gate. Corpus v1–v69
files are FROZEN. All v70 work lands as new files:
`gen_corpus_v70.py`, `corpus/parts_v70/`,
`corpus/train_v70_additions.jsonl`, `corpus/dev_v70_additions.jsonl`,
`corpus/holdout_v70.jsonl`, `corpus/BUILD_V70_LOG.md`,
`corpus/manifest_v70_addendum.json`, `verify_v70_rs.py`,
`verify_v70_holdout.py`, `verify_v70_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**104,642 train**, dev (incl. base) 4,672, holdouts total 10,783.
Coverage after v69 (strict, v3_coverage.py): **75,075 raw /
39,739 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,075 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v69, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 20 v69 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present, type/range identical to the v69 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf:

- `/native/cts/critical-authentication/default/peer-sgt/range/range` uint16 2..65519
- `/native/cts/policy-server/name/port` uint16 1025..65535
- `/native/cts/policy-server/name/retransmit` uint8 0..5
- `/native/cts/policy-server/name/timeout` uint8 1..60
- `/native/cts/role-based/enforcement/logging-interval` uint32 5..86400
- `/native/cts/role-based/permissions/from/range/range` uint16 0..65519
- `/native/cts/role-based/permissions/from/range/to/range/range` uint16 0..65519
- `/native/cts/role-based/sgt-map-list/sgt` uint16 2..65519
- `/native/cts/role-based/sgt-map-vlan-list/sgt-map/sgt` uint16 2..65521
- `/native/cts/server/deadtime` uint32 0..864000
- `/native/cts/server/load-balance/method/least-outstanding/batch-size` uint32 1..2147483647
- `/native/cts/server/test/all/deadtime` uint32 0..864000
- `/native/cts/server/test/all/idle-time` uint32 0..14400
- `/native/cts/server/test/server/deadtime` uint32 0..864000
- `/native/cts/server/test/server/idle-time` uint32 0..14400
- `/native/cts/sxp/listener/delete-hold-down` uint16 120..65535
- `/native/cts/sxp/listener/hold-time/min-time` uint16 1..65534
- `/native/cts/sxp/reconciliation/period` uint32 0..64000
- `/native/cts/sxp/retry/period` uint32 0..64000
- `/native/cts/sxp/speaker/hold-time` uint32 1..65534

Predicate vocabulary (v38/v40/v42/v44/v68 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout profiles use different predicates, thresholds
and question values from every train profile touching the same
leaf, so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P205/P206 v68 holdout;
v69 authored no RS profiles). v70 train = **P207–P212**; v70
holdout = **P213/P214** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P207 cts policy-server standard**: (1) policy-server port
  cap 20000; (2) policy-server timeout floor 10; (3)
  policy-server retransmit multiple of 2; (4) role-based
  enforcement logging-interval exactly 3600.
- **P208 cts role-based standard**: (1) critical-authentication
  peer-sgt range cap 30000; (2) role-based sgt-map-list sgt
  floor 100; (3) role-based sgt-map-vlan sgt multiple of 100;
  (4) role-based permissions from range exactly 1000.
- **P209 cts server standard**: (1) server deadtime cap
  432000; (2) server load-balance batch-size floor 100; (3)
  server test all deadtime multiple of 1000; (4) server test
  all idle-time exactly 3600.
- **P210 cts server test and sxp listener standard**:
  (1) server test server deadtime cap 100000; (2) server test
  server idle-time floor 600; (3) sxp listener delete-hold-down
  multiple of 10; (4) sxp listener hold-time min-time exactly
  3600.
- **P211 cts sxp relation standard**: (1) pair — sxp
  reconciliation period must be below sxp retry period;
  (2) sxp speaker hold-time cap 30000; (3) policy-server port
  floor 2000; (4) server deadtime multiple of 10000.
- **P212 cts timers standard**: (1) policy-server timeout cap
  30; (2) role-based enforcement logging-interval floor 60;
  (3) sxp listener hold-time min-time multiple of 100;
  (4) sxp reconciliation period exactly 3600.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST):

- **P213 cts holdout standard**: (1) role-based sgt-map-list
  sgt cap 20000; (2) sxp listener delete-hold-down floor 1000;
  (3) sxp retry period multiple of 500; (4) policy-server
  retransmit exactly 3.
- **P214 cts holdout relation standard**: (1) pair — server
  test all idle-time must be below server test server
  idle-time; (2) role-based permissions from-to range cap
  40000; (3) sxp speaker hold-time floor 5000; (4) server
  load-balance batch-size multiple of 1000.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v70** — RS P213/P214 only, split `held_out_v70`,
   zero prompt overlap against every v1–v69 file, gated
   in-generator.
2. **RS cts** — P207–P212, prompt-deduped against ALL prior
   files + holdout-v70, splits by the v4 group-ordered quota
   (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v70_addendum with
   strict coverage before/after, BUILD_V70_LOG completion, git
   freeze check on v1–v69 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V70_LOG.md entry → commit,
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

## 5. After v70

With v70 the cts tree has full IV/SR/TE/RS depth on the v69 probe
map. Next frontiers: the last subtree probed in v61 plan §1
(object-group 43 GO, almost all enumerations), cross-family
compositions, or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
