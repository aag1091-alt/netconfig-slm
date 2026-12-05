# Corpus v85 plan — DEPTH tranche 83 (RS, snmp + login + identity + user-name profiles)

Status: written 2026-12-05 BEFORE any v85 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v84 supplied IV/SR/TE depth over
the 46 yangson-arbitrable snmp/login/identity/user-name classes and
explicitly deferred RS to this tranche (the v82→v83 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) v84-ground range leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-05, §1 — all
chosen paths present, ranges identical to the v84 §1 yangson-probed
values, every class must/when-free). Supply note: the v84 GO set
carries **37 range classes** (the other 9 GO classes are
enumerations, which are NOT RS targets — numeric predicates only,
the v38/v40/v75/v81 convention), so the standard 6-profile × 4-rule
train shape is filled with **24 leaf-disjoint train rules** (25
leaf-slots, the one pair rule counting two) — every profile
targets at least four DISTINCT leaves and no leaf is reused
anywhere in train (stronger than the v23 guard). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate. Corpus v1–v84 files are FROZEN.
All v85 work lands as new files: `gen_corpus_v85.py`,
`corpus/parts_v85/`, `corpus/train_v85_additions.jsonl`,
`corpus/dev_v85_additions.jsonl`, `corpus/holdout_v85.jsonl`,
`corpus/BUILD_V85_LOG.md`, `corpus/manifest_v85_addendum.json`,
`verify_v85_rs.py`, `verify_v85_holdout.py`, `verify_v85_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**111,003 train**, dev (incl. base) 5,232, holdouts total 12,777.
Coverage after v84 (strict, v3_coverage.py): **75,098 raw /
39,762 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,098 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v84, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 25 train rule leaf paths (the P268 pair rule's two leaves
included) were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`): every path present
(transparent form), type/range identical to the v84 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

SNMP (6 range classes used, all under `/native/snmp` — NOT
snmp-server):

- `/native/snmp/mib/event/sample/minimum` — uint32 1..2147483647
- `/native/snmp/mib/flash/cache/interval` — uint8 1..60
- `/native/snmp/mib/flowmon/alarmhistorysize` — uint32 1..1000000
- `/native/snmp/mib/notification-log/globalageout` — uint32 1..4294967295
- `/native/snmp/mib/notification-log/globalsize` — uint16 1..15000
- `/native/snmp/monitor/response` — uint16 1000..10000

Login (10 range classes used, all under `/native/login`):

- `/native/login/block-config/attempts` — uint16 1..65535
- `/native/login/block-config/block-for` — uint16 1..65535
- `/native/login/delay` — uint8 1..10
- `/native/login/on-failure/log/every` — uint16 1..65535
- `/native/login/on-success/log/every` — uint16 1..65535
- `/native/login/password-reuse-interval` — uint16 1..365
- `/native/login/password-warning-interval/days` — uint8 0..30
- `/native/login/password-warning-interval/hours` — uint8 0..23
- `/native/login/password-warning-interval/minutes` — uint8 0..59
- `/native/login/password-warning-interval/months` — uint8 0..11

Identity (5 range classes used, all under `/native/identity`):

- `/native/identity/policy/absolute-timer` — uint16 1..65535
- `/native/identity/policy/inactivity-timer` — uint16 0..65535
- `/native/identity/policy/no/vlan` — uint16 1..4094
- `/native/identity/policy/sgt` — uint16 2..65519
- `/native/identity/policy/vlan` — uint16 1..4094

User-name (3 range classes used, all under `/native/user-name`):

- `/native/user-name/privilege` — uint8 0..15
- `/native/user-name/type/network-user/guest-user/lifetime/day` — uint8 0..30
- `/native/user-name/type/network-user/guest-user/lifetime/hour` — uint8 0..23
- `/native/user-name/type/network-user/guest-user/max-login-limit` — uint8 0..64

(Distinct-leaf count for train: snmp 6, login 10, identity 5,
user-name 4 = 25 distinct leaves over 25 leaf-slots, the P268
pair counting two slots. See §2 leaf accounting.)

NOT RS targets (enumerations, IV depth only in v84, per the
numeric-predicates-only convention): snmp community-map encryption,
snmp expression owner type, snmp persist-enum, identity linksec
policy (both forms), identity service-policy direction (both
forms), user-name password encryption, user-name secret encryption.
The remaining 12 range classes not used in train (snmp
event/sample/instance/maximum, snmp expression/delta/wildcard/
maximum, login block-config/within, login password-warning
seconds/years, identity inactivity/no forms and sgt/no form,
user-name guest lifetime minute/month/second/year) keep their
v84 IV/SR/TE depth only — disclosed headroom, not padded.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77/v79/v81/
v83 style): cap, floor, multiple, exactly, and one pair comparison
per profile at most ("X must be below Y", both values in the
question; pair nouns carry no standalone digits). Every tested
value lies inside the leaf's base schema range — the profile is
always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P261/P262 v83 holdout;
v84 authored no RS profiles). v85 train = **P263–P268**; v85
holdout = **P269/P270** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P263 snmp standard**: (1) snmp flash cache interval cap 30;
  (2) snmp notification-log globalsize floor 5000; (3) snmp
  monitor response multiple of 500; (4) snmp event sample
  minimum exactly 1000000.
- **P264 login block standard**: (1) login block-config
  block-for cap 300; (2) login delay multiple of 2; (3) login
  password-reuse-interval floor 30; (4) login on-success log
  every exactly 10.
- **P265 login warning standard**: (1) login password-warning
  days cap 14; (2) login password-warning hours floor 12;
  (3) login password-warning minutes multiple of 15; (4) login
  password-warning months exactly 6.
- **P266 identity standard**: (1) identity policy
  absolute-timer cap 3600; (2) identity policy inactivity-timer
  floor 600; (3) identity policy sgt multiple of 10; (4)
  identity policy vlan cap 2000.
- **P267 user-name standard**: (1) user-name privilege cap 10;
  (2) guest-user lifetime day floor 7; (3) guest-user lifetime
  hour multiple of 4; (4) guest-user max-login-limit cap 32.
- **P268 mixed relation standard**: (1) pair — login
  block-config attempts must be below login on-failure log
  every; (2) snmp flowmon alarmhistorysize floor 10000;
  (3) snmp notification-log globalageout multiple of 1000;
  (4) identity policy no vlan exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P269 holdout standard**: (1) snmp flash cache interval
  floor 10; (2) login delay cap 5; (3) identity policy vlan
  floor 100; (4) user-name privilege multiple of 5.
- **P270 holdout relation standard**: (1) pair — login
  password-warning hours must be below login password-warning
  minutes; (2) login password-reuse-interval multiple of 30;
  (3) snmp monitor response floor 2000; (4) identity policy
  absolute-timer exactly 1800.

Leaf accounting: train rules touch 25 leaf-slots (the P268 pair
counts two) over 25 distinct range leaves — no leaf is reused
anywhere in train, and within-profile leaf-disjointness holds
for all six train profiles. Holdout rules touch 9 leaf-slots
over 8 distinct leaves, each re-predicated with a different
predicate and threshold from its train rule.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v85** — RS P269/P270 only, split `held_out_v85`,
   zero prompt overlap against every v1–v84 file, gated
   in-generator.
2. **RS snmp+login+identity+user-name** — P263–P268,
   prompt-deduped against ALL prior files + holdout-v85, splits
   by the v4 group-ordered quota (quota 24: 360 records → train
   335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v85_addendum with
   strict coverage before/after, BUILD_V85_LOG completion, git
   freeze check on v1–v84 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V85_LOG.md entry → commit,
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
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for
  Cisco-IOS-XE-track (v78 §1), for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case), and for the five snmp pimstdmib
  notification-period period leaves (RawMemberError on the
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v85

With v85 the snmp, login, identity and user-name trees have full
IV/SR/TE/RS depth on the v84 probe map (RS over 25 of the 37
range leaves; the remaining 12 range leaves and the 9 enumeration
classes keep their v84 depth only). Next frontiers: cross-family
compositions, or further new arbitrable ground (the rest of the
v78 §1 inventory supply). Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it). (The
full-corpus Tinker run launched 2026-12-04 at Avinash's direct
word in chat is separate work, observed and left untouched by
this job; this tranche does no training, $0 spend.)
