# Corpus v75 plan — DEPTH tranche 73 (RS, radius + tacacs profiles)

Status: written 2026-12-04 BEFORE any v75 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v74 supplied IV/SR/TE depth over
the 32 yangson-arbitrable radius + tacacs classes and explicitly
deferred RS to this tranche (the v72→v73 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one (or two)
v74-ground radius/tacacs leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-04, §1 — all
22 chosen paths present, ranges identical to the v74 §1
yangson-probed values, every class must/when-free).
Supply note: the v74 GO set carries **22 range classes** (the other
10 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v73 convention). 22 distinct leaves
cannot fill the 32 rule slots of the standard 8-profile × 4-rule
shape with globally leaf-disjoint profiles, so this tranche uses
the strongest available leaf-disjoint selection and discloses the
shortfall here rather than padding: every profile targets at
least four DISTINCT leaves and no profile reuses the same leaf in
two of its rules (the v23 guard, held in full); all 22 range
leaves are covered at least once in train; the 10 remaining
leaf-slots are cross-profile reuses, each with a DIFFERENT
predicate (and different thresholds / question values) from every
other rule touching the same leaf — the v44 cross-profile-reuse
pattern. Holdout profiles likewise touch train leaves only with
different predicates, thresholds and question values, so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. Design guard from v23: no profile reuses
the same leaf in two of its rules; every profile targets at least
four DISTINCT leaves (a pair rule targets two distinct leaves and
counts both). No Codex gate. Corpus v1–v74 files are FROZEN. All
v75 work lands as new files: `gen_corpus_v75.py`,
`corpus/parts_v75/`, `corpus/train_v75_additions.jsonl`,
`corpus/dev_v75_additions.jsonl`, `corpus/holdout_v75.jsonl`,
`corpus/BUILD_V75_LOG.md`, `corpus/manifest_v75_addendum.json`,
`verify_v75_rs.py`, `verify_v75_holdout.py`,
`verify_v75_common.py`.

Baseline (verified 2026-12-04 by line count): corpus total
**107,117 train**, dev (incl. base) 4,862, holdouts total 11,505.
Coverage after v74 (strict, v3_coverage.py): **75,081 raw /
39,745 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,081 = 97.4% of the goal). This is a DEPTH tranche over
leaves already evidenced in v74, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-04)

All 22 v74 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present (transparent form), type/range identical to the v74 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Radius (14 range classes, all under `/native/radius`):

- `/native/radius/server/address/acct-port` uint16 0..65534
- `/native/radius/server/address/auth-port` uint16 0..65534
- `/native/radius/server/automate-tester/idle-time-config` uint16 1..35791
- `/native/radius/server/backoff/exponential/backoff-retry` uint8 1..50
- `/native/radius/server/backoff/exponential/max-delay` uint8 1..120
- `/native/radius/server/dscp/acct` uint32 1..63
- `/native/radius/server/dscp/auth` uint32 1..63
- `/native/radius/server/retransmit` uint8 0..100
- `/native/radius/server/timeout` uint16 1..1000
- `/native/radius/server/tls-dtls-type/dtls/idletimeout` uint32 60..86400
- `/native/radius/server/tls-dtls-type/dtls/port` uint16 1..65535
- `/native/radius/server/tls-dtls-type/tls/idletimeout` uint32 60..86400
- `/native/radius/server/tls-dtls-type/tls/port` uint16 1..65535
- `/native/radius/server/tls/port` uint16 1..65535

Tacacs (8 range classes, all under `/native/tacacs`):

- `/native/tacacs/server-ordered/server/port` uint16 1..65535
- `/native/tacacs/server-ordered/server/security-protocol/tls/connection-timeout` uint16 1..65535
- `/native/tacacs/server-ordered/server/security-protocol/tls/idle-timeout` uint16 60..600
- `/native/tacacs/server-ordered/server/security-protocol/tls/port` uint16 1..65535
- `/native/tacacs/server-ordered/server/security-protocol/tls/retries` uint16 1..65535
- `/native/tacacs/server-ordered/server/timeout` uint16 1..1000
- `/native/tacacs/server/port` uint16 1..65535
- `/native/tacacs/server/timeout` uint16 1..1000

NOT RS targets (enumerations, IV/SR/TE depth only, per the
numeric-predicates-only convention): radius filter/match, radius
server key/encryption, radius pac key/encryption, radius dtls
cipher, radius dtls version, radius tls cipher, radius tls
version, tacacs ordered server key/encryption, tacacs tls
match-server-identity id-type, tacacs server key/encryption.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73 style): cap,
floor, multiple, exactly, and one pair comparison per profile at
most ("X must be below Y", both values in the question; pair
nouns carry no standalone digits). Every tested value lies inside
the leaf's base schema range — the profile is always the stricter
constraint. Holdout profiles use different predicates, thresholds
and question values from every train profile touching the same
leaf, so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P221/P222 v73 holdout;
v74 authored no RS profiles). v75 train = **P223–P228**; v75
holdout = **P229/P230** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules × 15
= 60 each, 360 total):

- **P223 radius server standard**: (1) radius server address
  acct-port cap 1813; (2) radius server address auth-port floor
  1645; (3) radius server retransmit multiple of 5; (4) radius
  server timeout exactly 5.
- **P224 radius backoff and dscp standard**: (1) radius server
  backoff retry count cap 10; (2) radius server backoff max-delay
  floor 30; (3) radius server dscp acct multiple of 8; (4) radius
  server dscp auth exactly 46.
- **P225 radius tls standard**: (1) radius server dtls idle
  timeout cap 3600; (2) radius server dtls port floor 2083; (3)
  radius server tls idle timeout multiple of 60; (4) radius
  server tls-dtls tls port exactly 2083.
- **P226 tacacs server standard**: (1) tacacs server port cap
  49; (2) tacacs server timeout floor 5; (3) tacacs ordered
  server port multiple of 7; (4) tacacs ordered server timeout
  exactly 10.
- **P227 tacacs tls standard**: (1) tacacs tls connection-timeout
  cap 30; (2) tacacs tls idle-timeout floor 120; (3) tacacs tls
  port multiple of 100; (4) tacacs tls retries exactly 3.
- **P228 radius and tacacs relation standard**: (1) pair — radius
  server address acct-port must be below radius server address
  auth-port (cross-profile reuse of the P223 leaves, pair
  predicate); (2) radius server idle-time-config cap 10000; (3)
  radius server tls port floor 443; (4) tacacs tls retries
  multiple of 5 (cross-profile reuse of the P227 leaf, different
  predicate).

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST):

- **P229 radius holdout standard**: (1) radius server backoff
  retry count floor 5 (train: cap 10); (2) radius server
  retransmit cap 20 (train: multiple of 5); (3) radius server
  dtls idle timeout multiple of 300 (train: cap 3600); (4) tacacs
  server port exactly 49 (train: cap 49).
- **P230 tacacs holdout standard**: (1) pair — tacacs ordered
  server timeout must be below tacacs server timeout (train:
  exactly 10 / floor 5 singly); (2) radius server tls idle
  timeout floor 600 (train: multiple of 60); (3) tacacs tls
  connection-timeout multiple of 10 (train: cap 30); (4) radius
  server dtls port cap 10000 (train: floor 2083).

Leaf accounting: train rules touch 25 leaf-slots over the 22
distinct range leaves (the P228 pair counts two slots); every
range leaf appears in train at least once; within-profile
leaf-disjointness holds for all eight profiles (P223 4 distinct,
P224 4, P225 4, P226 4, P227 4, P228 5, P229 4, P230 5 counting
the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v75** — RS P229/P230 only, split `held_out_v75`,
   zero prompt overlap against every v1–v74 file, gated
   in-generator.
2. **RS radius+tacacs** — P223–P228, prompt-deduped against ALL
   prior files + holdout-v75, splits by the v4 group-ordered quota
   (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v75_addendum with
   strict coverage before/after, BUILD_V75_LOG completion, git
   freeze check on v1–v74 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V75_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), and — per
  the v72 plan inventory — for the defining modules of most other
  never-probed subtrees (template, voice, line, controller,
  alarm-profile, diagnostic, bridge-domain, ethernet CFM/OAM,
  logging, route-map). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v75

With v75 the radius and tacacs trees have full IV/SR/TE/RS depth
on the v74 probe map (RS over all 22 range classes; the 10
enumeration classes keep IV/SR/TE depth only). Next frontiers:
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as
he stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed running
and left untouched by this job; this tranche does no training,
$0 spend.)
