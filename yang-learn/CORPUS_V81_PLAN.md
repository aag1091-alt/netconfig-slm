# Corpus v81 plan — DEPTH tranche 79 (RS, radius-server + ldap + access-session profiles)

Status: written 2026-12-05 BEFORE any v81 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v80 supplied IV/SR/TE depth over
the 33 yangson-arbitrable radius-server / ldap / access-session
classes and explicitly deferred RS to this tranche (the v78→v79
pattern). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one (or two) v80-ground radius-server/ldap/
access-session leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value(s)
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/
v66/v68/v70/v73/v75/v77/v79 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts`, and
every rule's source path is a real constrained fact in that supply
(re-verified 2026-12-05, §1 — all 24 chosen paths present, ranges
identical to the v80 §1 yangson-probed values, every class
must/when-free).
Supply note: the v80 GO set carries **24 range classes** (the other
9 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v77/v79 convention). 24 distinct
leaves exactly fill the 24 train rule slots of the standard
6-profile × 4-rule train shape, so the six train profiles are
globally leaf-disjoint and cover every range leaf exactly once.
That leaves no unused leaf for the holdout profiles: the two
holdout profiles therefore reuse 9 train leaves with DIFFERENT
predicates, thresholds and question values (the v23 holdout
precedent, where holdout profiles P37/P38 likewise re-predicated
train leaves), disclosed here rather than silently dropped.
Holdout disjointness rests on the distinct profile text, distinct
predicates/thresholds and the zero-prompt-overlap gate (any holdout
prompt colliding with a prior file aborts the build; independently
verified). Every profile targets at least four DISTINCT leaves and
no profile reuses the same leaf in two of its rules (the v23 guard,
held in full). RS rules predicate over the leaf value in the prompt
only, so the key-target chain shape that made the ldap attr-type
class IV-only for SR/TE in v80 does not arise here (that class is an
enumeration and is not an RS target anyway). No Codex gate. Corpus
v1–v80 files are FROZEN. All v81 work lands as new files:
`gen_corpus_v81.py`, `corpus/parts_v81/`,
`corpus/train_v81_additions.jsonl`, `corpus/dev_v81_additions.jsonl`,
`corpus/holdout_v81.jsonl`, `corpus/BUILD_V81_LOG.md`,
`corpus/manifest_v81_addendum.json`, `verify_v81_rs.py`,
`verify_v81_holdout.py`, `verify_v81_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**109,648 train**, dev (incl. base) 5,106, holdouts total 12,339.
Coverage after v80 (strict, v3_coverage.py): **75,096 raw /
39,760 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,096 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v80, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 24 v80 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present (transparent form), type/range identical to the v80 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Radius-server (10 range classes, all under `/native/radius-server`):

- `/native/radius-server/cache/expiry-time/expiry` uint32 0..2147483647
- `/native/radius-server/dead-criteria/time` uint8 1..120
- `/native/radius-server/dead-criteria/tries` uint8 1..100
- `/native/radius-server/dscp/acct` uint32 1..63
- `/native/radius-server/dscp/auth` uint32 1..63
- `/native/radius-server/host/acct-port` uint16 0..65535
- `/native/radius-server/host/auth-port` uint16 0..65535
- `/native/radius-server/host/retransmit` uint8 1..100
- `/native/radius-server/host/timeout` uint16 1..1000
- `/native/radius-server/load-balance/method/least-outstanding/batch-size` uint32 1..2147483647

LDAP (6 range classes):

- `/native/ldap/server-ordered/server/deadtime` uint32 1..1440
- `/native/ldap/server-ordered/server/timeout/retransmit` uint16 1..65535
- `/native/ldap/server-ordered/server/transport/port` uint16 1..65535
- `/native/ldap/server/deadtime` uint32 1..1440
- `/native/ldap/server/timeout/retransmit` uint16 1..65535
- `/native/ldap/server/transport/port` uint16 1..65535

Access-session (8 range classes, all under `/native/access-session`):

- `/native/access-session/acl/ack-timer` uint16 20..300
- `/native/access-session/cache/limit` uint16 0..24000
- `/native/access-session/event-logging/enable/session-limit/event-limit` uint8 1..200
- `/native/access-session/event-logging/enable/session-limit/value` uint16 1..4000
- `/native/access-session/interface-template/sticky/timer` uint16 1..65535
- `/native/access-session/limit/profiles/profile/data-limit/value` uint16 0..65535
- `/native/access-session/limit/profiles/profile/max-limit/value` uint16 1..65535
- `/native/access-session/limit/profiles/profile/voice-limit/value` uint16 0..65535

NOT RS targets (enumerations, IV/SR/TE depth only, per the
numeric-predicates-only convention): radius-server cache rules-value,
radius-server cache time-value, radius-server host test username key
encryption, radius-server key encryption, ldap attribute-map
attr-type, ldap server-ordered bind-pass pass-type, ldap server bind
pass-type, access-session pqc-type, access-session tls-version.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77/v79
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P245/P246 v79 holdout;
v80 authored no RS profiles). v81 train = **P247–P252**; v81
holdout = **P253/P254** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P247 radius-server standard**: (1) radius-server cache
  expiry-time expiry cap 86400; (2) radius-server dead-criteria
  time floor 30; (3) radius-server dead-criteria tries multiple
  of 5; (4) radius-server dscp acct exactly 46.
- **P248 radius-server host standard**: (1) radius-server host
  acct-port cap 50000; (2) radius-server host auth-port floor
  1024; (3) radius-server host retransmit multiple of 5;
  (4) radius-server host timeout exactly 500.
- **P249 radius-server load and ldap ordered standard**:
  (1) radius-server dscp auth cap 32; (2) radius-server
  load-balance batch-size floor 100; (3) ldap server-ordered
  deadtime multiple of 60; (4) ldap server-ordered timeout
  retransmit exactly 1000.
- **P250 ldap standard**: (1) ldap server-ordered transport port
  cap 50000; (2) ldap server deadtime floor 60; (3) ldap server
  timeout retransmit multiple of 10; (4) ldap server transport
  port exactly 636.
- **P251 access-session standard**: (1) access-session acl
  ack-timer cap 200; (2) access-session cache limit floor 1000;
  (3) access-session event-logging session-limit event-limit
  multiple of 10; (4) access-session session-limit value
  exactly 1000.
- **P252 access-session limits standard**: (1) access-session
  interface-template sticky timer cap 3600; (2) access-session
  data-limit value floor 1000; (3) access-session max-limit
  value multiple of 100; (4) access-session voice-limit value
  exactly 10000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent, §1 supply note):

- **P253 radius-server holdout standard**: (1) radius-server
  cache expiry-time expiry floor 3600; (2) radius-server host
  timeout cap 250; (3) radius-server host retransmit multiple
  of 10; (4) pair — radius-server host acct-port must be below
  radius-server host auth-port.
- **P254 ldap and access-session holdout standard**: (1) ldap
  server-ordered transport port floor 1024; (2) access-session
  cache limit cap 12000; (3) access-session interface-template
  sticky timer multiple of 100; (4) ldap server transport port
  exactly 389.

Leaf accounting: train rules touch 24 leaf-slots over 24 distinct
range leaves (globally leaf-disjoint across all six train
profiles — every v80 range leaf covered exactly once); holdout
rules touch 9 further leaf-slots over 9 of those leaves, each with
a different predicate and threshold from its train rule.
Within-profile leaf-disjointness holds for all eight profiles
(P247 4 distinct, P248 4, P249 4, P250 4, P251 4, P252 4, P253 5
counting the pair's two leaves, P254 4).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v81** — RS P253/P254 only, split `held_out_v81`,
   zero prompt overlap against every v1–v80 file, gated
   in-generator.
2. **RS radius-server+ldap+access-session** — P247–P252,
   prompt-deduped against ALL prior files + holdout-v81, splits
   by the v4 group-ordered quota (quota 24: 360 records → train
   335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v81_addendum with
   strict coverage before/after, BUILD_V81_LOG completion, git
   freeze check on v1–v80 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V81_LOG.md entry → commit,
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
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for Cisco-IOS-XE-track
  (v78 §1), and for the three direct radius-server leaves
  (deadtime / retransmit / timeout — v80 §1 member-level case).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v81

With v81 the radius-server, ldap and access-session trees have
full IV/SR/TE/RS depth on the v80 probe map (RS over all 24 range
classes; the 9 enumeration classes keep IV/SR/TE depth only).
Next frontiers: cross-family compositions, or further new
arbitrable ground (the probed-but-unbuilt clock tree — 14 GO,
probed in the v80 session — and the remaining v78 §1 inventory
supply, ~187 further GO classes). Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed and
left untouched by this job; this tranche does no training,
$0 spend.)
