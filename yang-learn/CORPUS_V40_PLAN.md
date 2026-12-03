# Corpus v40 plan — DEPTH tranche 38 (RS, crypto headroom profiles)

Status: written 2026-12-03 BEFORE any v40 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v39 supplied IV/SR/TE depth over the crypto HEADROOM classes
(the probed-GO classes the v37 plan §1 arbitrated but left out of
the v37 rotation) and explicitly deferred RS to v40 (the v37→v38
pattern). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one (or two) crypto headroom leaves, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value(s) back out of the prompt. RS
records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v23/v25/v27/v29/v31/v33/v36/v38
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts`, and every rule's source path is a
real constrained fact in that supply (re-verified 2026-12-03, §1 —
all 40 headroom range paths present, ranges identical to the v39
§1 yangson-probed values, every class must/when-free). Design
guard from v23: no profile reuses the same leaf in two of its
rules; every profile targets at least four DISTINCT leaves (a pair
rule targets two distinct leaves and counts both). No Codex gate.
Corpus v1–v39 files are FROZEN. All v40 work lands as new files:
`gen_corpus_v40.py`, `corpus/parts_v40/`,
`corpus/train_v40_additions.jsonl`, `corpus/dev_v40_additions.jsonl`,
`corpus/holdout_v40.jsonl`, `corpus/BUILD_V40_LOG.md`,
`corpus/manifest_v40_addendum.json`, `verify_v40_rs.py`,
`verify_v40_holdout.py`, `verify_v40_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**83,147 train**, dev (incl. base) 3,648, holdouts total 4,220.
Coverage after v39 (strict, v3_coverage.py): **74,970 raw /
39,634 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,970 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v39, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 40 v39 §1 headroom range classes were re-checked in the wide
pyang supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every
path present exactly once, type/range identical to the v39 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf. The
34 leaves used as v40 rule targets:

- ipsec: `security-association/dummy/pps` 0..25;
  `security-association/dummy/seconds` 1..3600;
  `profile/set/security-association/idle-time-container/idle-time`
  60..86400; `profile/set/security-association/lifetime/seconds`
  120..2592000; `profile/set/security-association/dummy/seconds`
  1..3600
- isakmp: `keepalive/retry-number` 2..60; `nat/keepalive`
  5..3600; `xauth/timeout` 5..90;
  `client/configuration/group/max-logins` 1..10;
  `client/configuration/group/route-metric` 1..255;
  `client/configuration/group/configuration/version` 1..32767;
  `profile/keepalive/number` 10..3600;
  `profile/virtual-template-option/virtual-template-number`
  1..4095
- dynamic-map: `set/security-association/dummy/pps` 0..25;
  `set/security-association/dummy/seconds` 1..3600;
  `set/security-association/lifetime/days` 1..30
- ssl: `ssl-authorization/policy/dpd-interval/server` 5..3600;
  `ssl-authorization/policy/ipv6/prefix` 1..128;
  `ssl-authorization/policy/rekey/time` 240..43200;
  `ssl-authorization/policy/timeout/idle` 60..86400;
  `ssl-profile/virtual-template` 1..200
- pki: `server/lifetime/hours` 0..23;
  `server/lifetime/minutes` 0..59;
  `server/auto-rollover/days` 0..1825;
  `crl/download/schedule/retries/interval` 15..600;
  `crl/download/schedule/retries/number` 1..15;
  `trustpoint/enrollment/retry/period` 1..60;
  `trustpoint/enrollment/http-proxy/port` 1..10000;
  `trustpoint/crl/cache/extend` 1..1440
- gdoi: `group/client/status/active-sa/track` 1..1000;
  `group/server/local/identifier/range/lowest` 0..127;
  `group/server/local/identifier/range/highest` 0..127;
  `group/server/local/rekey/lifetime/days` 1..30;
  `group/server/local/sa/ipsec/replay/time/window-size` 1..100

Six headroom range classes are NOT used as rule targets in v40
(they keep their v39 IV/SR/TE depth; RS over them stays available
to a later tranche): ipsec profile `dummy/pps`, ssl-authorization
`timeout/disconnect`, pki server `auto-rollover/hours`, pki
trustpoint `crl/cache/delete-after`, gdoi `identifier/value`,
gdoi `rekey/retransmit/seconds`. The 14
v39 enum/pattern special classes are likewise not RS targets
(numeric predicates only, the v38 convention).

Predicate vocabulary (v38 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below Y",
both values in the question; pair nouns carry no digits). Every
tested value lies inside the leaf's base schema range — the
profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P87–P92 v38 train,
P93/P94 v38 holdout). v40 train = **P95–P100**; v40 holdout =
**P101/P102** (reserved — never in any train/dev record; the
generator asserts this). Train profiles (4 rules × 15 = 60 each,
360 total):

- **P95 crypto headroom ipsec standard**: (1) ipsec dummy pps
  cap 10; (2) ipsec dummy seconds floor 60; (3) ipsec profile
  idle-time floor 3600; (4) ipsec profile lifetime seconds cap
  86400.
- **P96 crypto headroom isakmp standard**: (1) isakmp keepalive
  retry cap 10; (2) isakmp nat keepalive floor 60; (3) isakmp
  xauth timeout exactly 30; (4) isakmp group max-logins cap 5.
- **P97 crypto headroom isakmp profile standard**: (1) isakmp
  group route-metric cap 100; (2) isakmp group version floor
  1000; (3) isakmp profile keepalive number cap 600; (4) isakmp
  profile virtual-template number cap 1000.
- **P98 crypto headroom dynamic-map ssl standard**: (1)
  dynamic-map lifetime days cap 7; (2) ssl-authorization dpd
  server floor 60; (3) ssl-authorization ipv6 prefix exactly 64;
  (4) ssl-authorization rekey time cap 7200.
- **P99 crypto headroom ssl pki standard**: (1)
  ssl-authorization idle timeout floor 3600; (2) ssl-profile
  virtual-template cap 50; (3) pki server lifetime hours cap 12;
  (4) pki crl retries number multiple of 3.
- **P100 crypto headroom relation standard**: (1) pair — gdoi
  identifier lowest below gdoi identifier highest; (2) gdoi
  track cap 500; (3) gdoi rekey days floor 7; (4) pki trustpoint
  retry period cap 30.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P101 crypto headroom reserved standard**: (1) dynamic-map
  dummy pps cap 20; (2) ipsec profile dummy seconds cap 600;
  (3) pki server rollover days cap 365; (4) pki trustpoint crl
  extend cap 720.
- **P102 crypto headroom holdout relation standard**: (1) pair —
  pki server lifetime minutes below pki crl retries interval;
  (2) pki trustpoint enrollment proxy port exactly 8080;
  (3) gdoi replay window-size multiple of 10; (4) dynamic-map
  dummy seconds floor 300.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v40** — RS P101/P102 only, split `held_out_v40`,
   zero prompt overlap against every v1–v39 file, gated
   in-generator.
2. **RS crypto headroom** — P95–P100, prompt-deduped against ALL
   prior files + holdout-v40, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v40_addendum with
   strict coverage before/after, BUILD_V40_LOG completion, git
   freeze check on v1–v39 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V40_LOG.md entry → commit,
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

## 5. After v40

With v40 the crypto headroom classes have RS depth over 34 of 40
range leaves (the remaining six range leaves and the 14
enum/pattern specials keep IV/SR/TE only). Remaining frontiers:
the SNMP rest-of-tree named in v30 §1, cross-family compositions,
second-pass depth in other families, or new arbitrable ground.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).
