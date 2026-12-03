# Corpus v38 plan — DEPTH tranche 36 (RS, crypto rest-of-tree profiles)

Status: written 2026-12-03 BEFORE any v38 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v37 supplied IV/SR/TE depth over the crypto rest-of-tree
(ipsec/isakmp/pki/gdoi/ssl/dynamic-map/map) and explicitly deferred
RS to v38 (the v28→v29 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) crypto rest-of-tree
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-03, §1 — all
26 paths present, ranges identical to the v37 §1 yangson-probed
values, every class must/when-free). Design guard from v23: no
profile reuses the same leaf in two of its rules; every profile
targets at least four DISTINCT leaves (a pair rule targets two
distinct leaves and counts both). No Codex gate. Corpus v1–v37
files are FROZEN. All v38 work lands as new files:
`gen_corpus_v38.py`, `corpus/parts_v38/`,
`corpus/train_v38_additions.jsonl`, `corpus/dev_v38_additions.jsonl`,
`corpus/holdout_v38.jsonl`, `corpus/BUILD_V38_LOG.md`,
`corpus/manifest_v38_addendum.json`, `verify_v38_rs.py`,
`verify_v38_holdout.py`, `verify_v38_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**82,290 train**, dev (incl. base) 3,597, holdouts total 3,944.
Coverage after v37 (strict, v3_coverage.py): **74,965 raw /
39,629 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,965 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v37, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 26 rule-target leaves are constrained facts in the wide pyang
supply, must/when-free, ranges identical to v37 §1:

- ipsec: `optional/retry` 60..86400; `security-association/idle-time`
  60..86400; `security-association/lifetime/seconds` 120..86400;
  `profile/set/security-policy/limit` 0..50000;
  `profile/set/reverse-route/distance` 1..255 (unused here, headroom)
- isakmp: `keepalive/number` 10..3600; `policy/lifetime` 60..86400;
  `client/configuration/group/dhcp/timeout` 4..30;
  `client/configuration/group/max-users` 1..5000;
  `profile/qos-group` 1..1023
- dynamic-map: `set/reverse-route/distance` 1..255;
  `set/security-association/idle-time-container/idle-time` 60..86400
- ssl: `ssl-authorization/policy/dpd-interval/client` 5..3600;
  `ssl-authorization/policy/keepalive` 10..600;
  `ssl-authorization/policy/mtu` 576..1406;
  `ssl-authorization/policy/timeout/session` 1..1209600;
  `ssl-profile/max-users` 1..10000; `diagnose/error` 1..1000
- pki: `server/lifetime/days` 0..7305; `crl/cache/size` 0..131072;
  `trustpoint/enrollment/retry/count` 1..100;
  `trustpoint/http-proxy/port` 1..10000;
  `token/token-name/removal/timeout` 0..480
- gdoi: `group/client/recovery-check/interval` 100..1000;
  `group/server/local/redundancy/protocol/pdu` 1..65000;
  `group/server/local/sa/d3p/window/msec` 1000..100000

Predicate vocabulary (v36 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below Y",
both values in the question; pair nouns carry no digits). Every
tested value lies inside the leaf's base schema range — the
profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P79–P84 v36 train,
P85/P86 v36 holdout). v38 train = **P87–P92**; v38 holdout =
**P93/P94** (reserved — never in any train/dev record; the
generator asserts this). Train profiles (4 rules × 15 = 60 each,
360 total):

- **P87 crypto ipsec standard**: (1) ipsec retry cap 3600;
  (2) ipsec idle-time floor 600; (3) ipsec lifetime seconds cap
  43200; (4) ipsec profile limit cap 10000.
- **P88 crypto isakmp standard**: (1) isakmp keepalive cap 300;
  (2) isakmp policy lifetime floor 3600; (3) isakmp group dhcp
  timeout exactly 10; (4) isakmp group max-users cap 500.
- **P89 crypto dynamic-map ssl standard**: (1) dynamic-map
  reverse-route distance cap 100; (2) ssl-authorization dpd
  client floor 60; (3) ssl-authorization keepalive cap 300;
  (4) ssl-authorization mtu floor 1000.
- **P90 crypto pki standard**: (1) pki server lifetime days cap
  365; (2) pki crl cache size cap 4096; (3) pki trustpoint retry
  count multiple of 5; (4) pki trustpoint proxy port exactly 8080.
- **P91 crypto gdoi token standard**: (1) gdoi recovery interval
  floor 300; (2) gdoi redundancy pdu cap 10000; (3) gdoi window
  msec multiple of 1000; (4) pki token removal timeout cap 120.
- **P92 crypto relation standard**: (1) pair — ipsec retry below
  isakmp policy lifetime; (2) isakmp profile qos-group cap 512;
  (3) ssl-profile max-users floor 100; (4) ssl-authorization
  session timeout cap 86400.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P93 crypto reserved standard**: (1) ipsec retry floor 300;
  (2) ipsec profile limit exactly 1000; (3) ssl diagnose error
  cap 100; (4) dynamic-map idle-time floor 3600.
- **P94 crypto holdout relation standard**: (1) pair —
  ssl-authorization dpd client below ssl-authorization session
  timeout; (2) pki server lifetime days floor 30; (3) gdoi
  recovery interval cap 800; (4) pki token removal timeout
  multiple of 30.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v38** — RS P93/P94 only, split `held_out_v38`, zero
   prompt overlap against every v1–v37 file, gated in-generator.
2. **RS crypto rest-of-tree** — P87–P92, prompt-deduped against
   ALL prior files + holdout-v38, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v38_addendum with
   strict coverage before/after, BUILD_V38_LOG completion, git
   freeze check on v1–v37 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V38_LOG.md entry → commit,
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

## 5. After v38

With v38 the crypto rest-of-tree has full IV/SR/TE/RS depth.
Remaining frontiers: the v37 §1 probed-GO headroom classes
(second-pass depth in the same tree), the SNMP rest-of-tree named
in v30 §1, cross-family compositions, or new arbitrable ground.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).
