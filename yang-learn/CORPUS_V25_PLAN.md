# Corpus v25 plan — DEPTH tranche 23 (RS, router LISP profiles)

Status: written 2026-12-02 BEFORE any v25 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs); when path-meaning breadth is exhausted, proceed into
IV/SR/TE/RS depth tranches by the established method — IS-IS RS
first (done, v23), then LISP (IV/SR/TE done, v24; RS here), then
policy, crypto, SNMP, AAA. No Codex gate (the board does not block
generation). Corpus v1–v24 files are FROZEN: no earlier corpus
file, part, manifest, holdout or combined train file is modified.
All v25 work lands as new files: `gen_corpus_v25.py`,
`corpus/parts_v25/`, `corpus/train_v25_additions.jsonl`,
`corpus/dev_v25_additions.jsonl`, `corpus/holdout_v25.jsonl`,
`corpus/BUILD_V25_LOG.md`, `corpus/manifest_v25_addendum.json`,
`verify_v25_rs.py`, `verify_v25_holdout.py`,
`verify_v25_common.py`.

Why RS, why LISP: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v24 added
IV + SR/TE depth for `/native/router/lisp` and explicitly deferred
RS: "RS profiles need new declarative predicate design over LISP
instances" (v24 plan §3, BUILD_V24_LOG drops summary). This
tranche supplies that design, following the v23 RS method exactly:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) LISP leaves,
15 questions per rule, verdicts computed by the predicate in the
generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v3–v5, v23 precedent); the
base schema facts (ranges, enumerations) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (probed 2026-12-02, §1).
Design guard from the v23 build: no profile reuses the same leaf
in two of its rules (the v23 P32 rules (1)/(4) collision — same
noun, same value, same scenario number, opposite verdicts — cost
one dedupe drop); every v25 profile targets four DISTINCT leaves.

Baseline (re-verified 2026-12-02 by line count): corpus total
**77,963 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192), dev (incl. base) 3,281, holdouts total
2,524. Coverage after v24 (strict, v3_coverage.py): **74,936 raw /
39,600 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,936 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM/IV/SR/TE-evidenced in v5/v6/v24, so
raw/normalized coverage is expected to stay flat — the gain is RS
depth on a previously RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-02)

All ten rule-target leaves are constrained facts in the wide
pyang supply (module Cisco-IOS-XE-lisp for every one; ranges and
enumerations are the v24 §1 yangson-probed values):

- `/native/router/lisp/control-packet/mtu` — uint32 304..10000
- `/native/router/lisp/ddt/cache-limit` — uint32 1..100000
- `/native/router/lisp/domain-id` — uint32 1..4294967038
- `/native/router/lisp/multihoming-id` — uint16 1..65535
- `/native/router/lisp/other-xtr-probe/period` — uint16 5..900
- `/native/router/lisp/publication-delete-timer` — uint16 3..1440
- `/native/router/lisp/map-server/site-registration/warning-threshold`
  — uint8 1..100
- `/native/router/lisp/ipv4/path-mtu-discovery/max` — uint16
  68..65535
- `/native/router/lisp/service/ipv4/encapsulation` — enumeration
  {lisp, vxlan}
- `/native/router/lisp/site/allow-locator-default-etr/address-family`
  — enumeration {ipv4, ipv6}

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23 verifier style): cap ("must not exceed
N"), floor ("must be at least N"), multiple ("must be a multiple
of N"), exactly ("must be exactly N"), enumeration set ("must be
one of A, B"), enumeration equality / exclusion ("must be X" /
"must not be X"), and one pair comparison per profile at most
("X must be below Y", both values in the question). Every tested
value lies inside the leaf's base schema range/enumeration — the
profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout. v25 train = **P39–P44**; v25 holdout
= **P45/P46** (reserved — never in any train/dev record; the
generator asserts no train/dev prompt contains "profile P45" or
"profile P46").

Train profiles (4 rules × 15 questions = 60 records each, 360
total; four distinct leaves per profile):

- **P39 LISP core design standard**: (1) control-packet mtu cap
  1500; (2) ddt cache-limit floor 1000; (3) other-xtr-probe
  period cap 300; (4) service ipv4 encapsulation must be lisp.
- **P40 LISP timer discipline**: (1) publication-delete-timer
  floor 60; (2) other-xtr-probe period multiple of 60;
  (3) ipv4 path-mtu-discovery max cap 1500; (4) domain-id cap
  1000.
- **P41 LISP threshold policy**: (1) site-registration
  warning-threshold floor 50; (2) multihoming-id cap 100;
  (3) ddt cache-limit multiple of 1000; (4) site address-family
  must be ipv4.
- **P42 LISP conservative edge**: (1) control-packet mtu floor
  1400; (2) publication-delete-timer cap 720;
  (3) site-registration warning-threshold cap 90;
  (4) multihoming-id floor 10.
- **P43 LISP relation standard**: (1) pair — other-xtr-probe
  period below publication-delete-timer; (2) domain-id floor
  100; (3) service ipv4 encapsulation must not be vxlan;
  (4) ddt cache-limit exactly 10000.
- **P44 LISP strict core**: (1) control-packet mtu multiple of
  100; (2) ipv4 path-mtu-discovery max floor 1400;
  (3) other-xtr-probe period floor 30; (4) site-registration
  warning-threshold exactly 75.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P45 LISP reserved standard**: (1) ddt cache-limit cap 50000;
  (2) control-packet mtu floor 2000; (3) site address-family
  must be ipv6; (4) publication-delete-timer multiple of 120.
- **P46 LISP holdout relation standard**: (1) domain-id exactly
  777; (2) pair — control-packet mtu below ipv4
  path-mtu-discovery max; (3) multihoming-id multiple of 25;
  (4) other-xtr-probe period cap 600.

Question values are fixed per rule in `gen_corpus_v25.py`
(boundary-hugging mixes in the v23/v5 style: values on both sides
of every threshold, the threshold itself repeated, scenario
numbers in the question text so repeated values still yield
distinct prompts). Profile rule texts are authored, never
templated from schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v25** — RS P45/P46 only, split `held_out_v25`,
   zero prompt overlap against every v1–v24 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS LISP** — P39–P44, prompt-deduped against ALL prior
   files + holdout-v25, splits by the v4 group-ordered quota
   (quota 24, v23 RS precedent: 360 records → ~335 train /
   ~25 dev).
3. **Finalize** — additions assembly, manifest_v25_addendum
   with strict coverage before/after (same file-set convention
   as v24 finalize — v24 set + v25 train/dev additions),
   BUILD_V25_LOG completion, git freeze check on v1–v24 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v25_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v25_holdout.py` does the same
for P45/P46 plus zero-overlap and reservation checks) →
BUILD_V25_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing:
push to origin + Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche (it failed an execution-risk check in the v23
run — its v23–v25 log rows stay pending). Hugging Face
publishing still waits for milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).

## 5. After v25

Remaining depth frontiers: IV/SR/TE/RS depth probes for policy,
then crypto, SNMP, AAA (order per Avinash's 2026-12-02
clarification, Muse/Codex judgment), each plan-first with new
yangson probes per family. Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
