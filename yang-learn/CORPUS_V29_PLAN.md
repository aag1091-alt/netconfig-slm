# Corpus v29 plan — DEPTH tranche 27 (RS, crypto profiles)

Status: written 2026-12-02 BEFORE any v29 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method — IS-IS RS (v23), LISP IV/SR/TE (v24), LISP RS (v25), policy
IV/SR/TE (v26), policy RS (v27), crypto IV/SR/TE (v28), then crypto
RS here, then SNMP, AAA. No Codex gate (the board does not block
generation). Corpus v1–v28 files are FROZEN: no earlier corpus file,
part, manifest, holdout or combined train file is modified. All v29
work lands as new files: `gen_corpus_v29.py`,
`corpus/parts_v29/`, `corpus/train_v29_additions.jsonl`,
`corpus/dev_v29_additions.jsonl`, `corpus/holdout_v29.jsonl`,
`corpus/BUILD_V29_LOG.md`, `corpus/manifest_v29_addendum.json`,
`verify_v29_rs.py`, `verify_v29_holdout.py`,
`verify_v29_common.py`.

Why RS, why crypto: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v28 added
IV + SR/TE depth for `/native/crypto` (Cisco-IOS-XE-crypto) and
explicitly deferred RS: "crypto RS profiles need new declarative
predicate design over crypto instances" (v28 plan §3,
BUILD_V28_LOG drops summary). This tranche supplies that design,
following the v23/v25/v27 RS method exactly: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one (or two) crypto leaves, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value(s) back out of the prompt. RS
records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v3–v5, v23, v25, v27 precedent); the base
schema facts (ranges, enumerations) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (probed 2026-12-02, §1). Design
guard from the v23 build, applied in v25/v27 and here: no profile
reuses the same leaf in two of its rules (the v23 P32 rules
(1)/(4) collision — same noun, same value, same scenario number,
opposite verdicts — cost one dedupe drop); every v29 profile
targets at least four DISTINCT leaves (a pair rule targets two
distinct leaves and counts both).

Baseline (re-verified 2026-12-02 by line count): corpus total
**79,356 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426),
dev (incl. base) 3,375, holdouts total 2,994. Coverage after v28
(strict, v3_coverage.py): **74,945 raw / 39,609 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 74,945 = 97.3%
of the goal). This is a DEPTH tranche over leaves already
PM/IV/SR/TE-evidenced in v5/v6/v28, so raw/normalized coverage is
expected to stay flat — the gain is RS depth on a previously
RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-02)

All thirty rule-target leaves are constrained facts in the wide
pyang supply (ranges/enumerations below are the v28 §1
yangson-probed values, re-confirmed against `wide_facts`
2026-12-02 — every path present, every range identical):

Call admission (`/native/crypto/call/admission/limit`):

- `/native/crypto/call/admission/limit/ike/sa` — uint32 0..99999
- `/native/crypto/call/admission/limit/ipsec/sa` — uint32 0..99999
- `/native/crypto/call/admission/limit/ike/in-negotiation-sa`
  — uint32 10..99999

IKEv2 cluster-options (`/native/crypto/ikev2/cluster-options`):

- `/native/crypto/ikev2/cluster-options/holdtime` — uint32
  100..120000
- `/native/crypto/ikev2/cluster-options/port` — uint32 1..65535
- `/native/crypto/ikev2/cluster-options/master/overload-limit`
  — uint8 50..99
- `/native/crypto/ikev2/cluster-options/master/weight/crypto-load`
  — uint8 0..100
- `/native/crypto/ikev2/cluster-options/master/weight/system-load`
  — uint8 0..100
- `/native/crypto/ikev2/cluster-options/secondary/hello` — uint32
  100..30000
- `/native/crypto/ikev2/cluster-options/secondary/update` — uint32
  100..60000
- `/native/crypto/ikev2/cluster-options/secondary/priority`
  — uint16 1..100
- `/native/crypto/ikev2/cluster-options/secondary/max-session`
  — uint32 1..100000
- `/native/crypto/ikev2/cluster-options/slave/hello` — uint32
  100..30000
- `/native/crypto/ikev2/cluster-options/slave/priority` — uint16
  1..100

IKEv2 misc (`/native/crypto/ikev2`):

- `/native/crypto/ikev2/cookie-challenge` — uint16 0..1000
- `/native/crypto/ikev2/dpd-container/dpd` — uint16 10..3600
- `/native/crypto/ikev2/dpd-container/dpd-query` — enumeration
  {on-demand, periodic}
- `/native/crypto/ikev2/dpd-container/retry-interval` — uint8
  2..60
- `/native/crypto/ikev2/fragmentation/mtu` — uint16 68..1500
- `/native/crypto/ikev2/nat/keepalive` — uint16 5..3600
- `/native/crypto/ikev2/redirect/gateway` — enumeration
  {auth, init}
- `/native/crypto/ikev2/redirect/client/max-redirects` — uint8
  1..255
- `/native/crypto/ikev2/diagnose/error` — uint16 1..1000

IKEv2 authorization policy
(`/native/crypto/ikev2/authorization/policy`):

- `/native/crypto/ikev2/authorization/policy/session-lifetime`
  — uint64 120..25920000 (RS questions state plain integers; the
  uint64 JSON-string encoding is an instance-format concern and
  does not arise in RS text questions)
- `/native/crypto/ikev2/authorization/policy/dhcp/timeout`
  — uint8 4..30
- `/native/crypto/ikev2/authorization/policy/ipv6/prefix`
  — uint8 1..128
- `/native/crypto/ikev2/authorization/policy/configuration/version`
  — uint32 1..32767
- `/native/crypto/ikev2/authorization/policy/ipsec/flow-limit`
  — uint32 0..50000
- `/native/crypto/ikev2/authorization/policy/mobileopt-serv/port-number`
  — uint32 1..65535
- `/native/crypto/ikev2/authorization/policy/route/accept/any-option/distance`
  — uint16 1..255

Excluded at plan time (never relabeled): the pattern leaves and
when-gates probed in v28 (configuration url, dns/wins/netmask/ipv6
dns patterns, wins-secondary / ipv6-dns-secondary gates) and the
duplicate-key class make poor single-value RS predicates and are
not used; the two v28 NO-GO classes (integer-form session-lifetime,
unqualified crypto children) stay excluded; the rest of the crypto
tree (ipsec/isakmp profiles, pki, gdoi, ssl, dynamic-map, map) was
not probed in v28 and stays out of scope.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23/v25/v27 verifier style): cap ("must not
exceed N"), floor ("must be at least N"), multiple ("must be a
multiple of N"), exactly ("must be exactly N"), enumeration
equality ("must be X"), enumeration exclusion ("must not be X"),
and one pair comparison per profile at most ("X must be below Y",
both values in the question). Every tested value lies inside the
leaf's base schema range/enumeration — the profile is always the
stricter constraint. Pair-rule question nouns carry no digits
(the verifier extracts both values from the question text), so
pair nouns are the short forms ("secondary hello", "secondary
update", "master weight crypto-load", "master weight
system-load").

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout, P39–P44 v25 train, P45/P46 v25
holdout, P47–P52 v27 train, P53/P54 v27 holdout. v29 train =
**P55–P60**; v29 holdout = **P61/P62** (reserved — never in any
train/dev record; the generator asserts no train/dev prompt
contains "profile P61" or "profile P62"). Holdout profiles,
thresholds and question values are disjoint from train by
construction, and the zero-prompt-overlap gate (batch order §3)
enforces it mechanically. The v28 IV/SR/TE reservations
(POL-HOLDOUT / POL-HOLDOUT-KEEP names, holdout value pools) are
untouched — RS records embed no instance states, so no policy
names appear in them at all.

Train profiles (4 rules × 15 questions = 60 records each, 360
total; at least four distinct leaves per profile):

- **P55 crypto core design standard**: (1) ikev2 cluster
  holdtime cap 60000; (2) call ike sa cap 50000; (3) ikev2 dpd
  floor 30; (4) ikev2 dpd-query must be periodic.
- **P56 crypto admission discipline**: (1) call ipsec sa floor
  100; (2) ikev2 cookie-challenge multiple of 50; (3) ikev2
  fragmentation mtu cap 1400; (4) ikev2 nat keepalive floor 60.
- **P57 crypto threshold policy**: (1) ikev2 cluster master
  overload-limit floor 60; (2) ikev2 cluster secondary priority
  cap 80; (3) authorization policy session-lifetime floor 3600;
  (4) ikev2 redirect gateway must be auth.
- **P58 crypto conservative edge**: (1) ikev2 cluster secondary
  hello floor 500; (2) authorization policy dhcp timeout cap 20;
  (3) authorization policy ipv6 prefix cap 64; (4) ikev2 cluster
  port floor 1024.
- **P59 crypto relation standard**: (1) pair — ikev2 cluster
  secondary hello below ikev2 cluster secondary update;
  (2) ikev2 cluster slave priority cap 50; (3) ikev2 dpd-query
  must not be on-demand; (4) authorization policy ipsec
  flow-limit exactly 10000.
- **P60 crypto strict core**: (1) ikev2 dpd retry-interval
  multiple of 5; (2) ikev2 redirect max-redirects cap 100;
  (3) ikev2 diagnose error floor 10; (4) authorization policy
  configuration version cap 100.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P61 crypto reserved standard**: (1) call ike
  in-negotiation-sa floor 1000; (2) ikev2 cluster slave hello
  cap 10000; (3) ikev2 redirect gateway must be init;
  (4) authorization policy route distance multiple of 25.
- **P62 crypto holdout relation standard**: (1) authorization
  policy mobileopt-serv port-number exactly 8443; (2) pair —
  ikev2 cluster master weight crypto-load below ikev2 cluster
  master weight system-load; (3) ikev2 cluster secondary
  max-session multiple of 1000; (4) authorization policy
  session-lifetime cap 86400.

Question values are fixed per rule in `gen_corpus_v29.py`
(boundary-hugging mixes in the v23/v25/v27 style: values on both
sides of every threshold, the threshold itself repeated, scenario
numbers in the question text so repeated values still yield
distinct prompts). Profile rule texts are authored, never
templated from schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v29** — RS P61/P62 only, split `held_out_v29`,
   zero prompt overlap against every v1–v28 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS crypto** — P55–P60, prompt-deduped against ALL prior
   files + holdout-v29, splits by the v4 group-ordered quota
   (quota 24, v23/v25/v27 RS precedent: 360 records → ~335 train /
   ~25 dev).
3. **Finalize** — additions assembly, manifest_v29_addendum
   with strict coverage before/after (same file-set convention
   as v28 finalize — v28 set + v29 train/dev additions),
   BUILD_V29_LOG completion, git freeze check on v1–v28 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v29_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v29_holdout.py` does the same
for P61/P62 plus zero-overlap and reservation checks) →
BUILD_V29_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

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

## 5. After v29

Remaining depth frontiers: IV/SR/TE/RS depth probes for SNMP,
then AAA (order per Avinash's 2026-12-02 clarification,
Muse/Codex judgment), each plan-first with new yangson probes
per family. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking Systems
Inkling 2 Mini", name as he stated it).
