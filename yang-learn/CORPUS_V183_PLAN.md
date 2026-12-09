# Corpus v183 plan — DEPTH tranche 180 (RS, ip-under-Dialer profiles)

Status: written 2026-12-09 BEFORE any v183 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v182 supplied IV/SR/TE depth over
the 17 ip-under-Dialer GO classes of the v178 probe and explicitly
deferred RS to this tranche (the v180→v181 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one v182-ground
range leaf, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value back out of the prompt.
RS records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/
v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/
v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/
v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/
v167/v169/v171/v173/v175/v177/v179/v181 precedent); the base schema
facts (ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v182 generator's `classes()` table, and every rule's source path
is a real constrained fact in that supply (re-verified 2026-12-09,
§1 — the v182 derivation re-run this run: exactly 17 classes, 17
range / 0 enumeration; all 17 paths present in the v182 train/dev/
holdout records — the ttl-security/hops leaf under its full
choice-expanded source path — ranges identical to the v182 §1
values, every class must/when-free by the v182 class filter;
derive_v183.py + derive_out.txt in hidden_files/v183probe/).
Supply note: the v182 GO set carries **17 range classes** (0
enumerations), all under `ip/router-ospf/ospf`. With only 17 range
leaves in scope, the standard 6-profile × 4-rule train shape
necessarily reuses leaves ACROSS profiles — the v179 precedent,
whose 6 train profiles were authored over 6 leaves with every leaf
re-touched across profiles, each time with a DIFFERENT predicate
(different predicate kind, or the same kind at a different
threshold). That rule is held in full here: all 17 leaves are used
at least once; train rules touch 25 leaf-slots over the 17 distinct
range leaves (the one pair rule counts two slots); no leaf is
reused within a profile, and no two rules touching the same leaf
share a predicate+threshold. Holdout profiles re-predicate train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate. No
Codex gate.
Corpus v1–v182 files are FROZEN. All v183 work lands as new
files: `gen_corpus_v183.py`, `corpus/parts_v183/`,
`corpus/train_v183_additions.jsonl`,
`corpus/dev_v183_additions.jsonl`, `corpus/holdout_v183.jsonl`,
`corpus/BUILD_V183_LOG.md`, `corpus/manifest_v183_addendum.json`,
`verify_v183_rs.py`, `verify_v183_holdout.py`,
`verify_v183_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **161,980 train**, dev 9,020, holdouts
total 27,805. Coverage after v182 (strict, v3_coverage.py):
**75,154 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,154 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v182,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 17 range classes of the v182 `classes()` table (derived
2026-12-09 with the repo venv python by running the v182
generator's `classes()` derivation: exactly 17 classes, 17
range / 0 enumeration — matching the v182 plan §1 counts; every
path present in the v182 records, type/range identical to the
v182 §1 values, `must=[]` / `when=[]` on every leaf by the v182
class filter). All paths under
`/native/interface/Dialer/ip/router-ospf/ospf/`:

- `authentication-key/auth-type` — uint8 0..7
- `cost` — uint16 1..65535
- `dead-interval` — uint16 1..65535
- `delay/normalize/interval` — uint32 1..16777215
- `delay/normalize/offset` — uint32 0..16777215
- `hello-interval` — uint32 1..65535
- `message-digest-key/id` — uint8 1..255
- `message-digest-key/md5/auth-type` — uint8 0..7
- `multi-area/multi-area-id-cost/cost` — uint32 1..65535
- `multi-area/multi-area-id-delay/delay/normalize/interval` — uint32 1..16777215
- `multi-area/multi-area-id-delay/delay/normalize/offset` — uint32 0..16777215
- `packet-size` — uint32 576..10000
- `priority` — uint8 0..255
- `resync-timeout` — uint32 1..65535
- `retransmit-interval` — uint32 1..65535
- `transmit-delay` — uint32 1..65535
- `ttl-security/hops` — uint8 1..254

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163/v177/v179 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below
Y", both values in the question; pair nouns carry no standalone
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint. The
ospf rule predicates, thresholds and question values for the 12
leaves shared with v171's P602–P604 ospf profiles are carried
from v171 unchanged (the ranges are identical); only the
interface list type in the paths (AppGigabitEthernet → Dialer,
plus the `ip/router-ospf` scope) and the profile ids change, so
no prompt can collide with a v171 record (gated by the dedupe
check against every earlier file, as always). The five leaves
v171 left unprofiled (message-digest-key id and md5 auth-type,
multi-area cost, multi-area delay interval and offset) get
newly authored rules in the same vocabulary, with question
values inside their ranges.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P645/P646 v181
holdout; v182 authored no RS profiles). v183 train =
**P647–P652**; v183 holdout = **P653/P654** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P647 ospf basic standard**: (1) authentication type cap 5;
  (2) cost floor 100; (3) dead-interval multiple of 10;
  (4) hello-interval exactly 1000.
- **P648 ospf timers and priority standard**: (1) priority
  cap 200; (2) retransmit-interval floor 100; (3) transmit-delay
  multiple of 5; (4) resync-timeout exactly 5000.
- **P649 ospf delay and packet standard**: (1) delay-normalize
  interval cap 10000000; (2) delay-normalize offset floor 1000;
  (3) packet-size multiple of 8; (4) ttl-security hops exactly
  100.
- **P650 ospf digest standard**: (1) message-digest-key id
  cap 200; (2) message-digest-key md5 authentication type
  floor 2; (3) multi-area cost multiple of 10; (4) multi-area
  delay-normalize interval exactly 1000000.
- **P651 ospf multi-area standard**: (1) multi-area
  delay-normalize offset cap 10000000; (2) cost cap 10000;
  (3) priority multiple of 5; (4) delay-normalize interval
  floor 1000.
- **P652 ospf relation standard**: (1) pair — dead-interval
  must be below hello-interval; (2) packet-size floor 1000;
  (3) message-digest-key id multiple of 10; (4) authentication
  type exactly 3.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P653 ospf holdout standard**: (1) cost multiple of 1000;
  (2) priority floor 50; (3) delay-normalize interval multiple
  of 1000; (4) ttl-security hops cap 200.
- **P654 ospf holdout relation standard**: (1) pair —
  retransmit-interval must be below transmit-delay;
  (2) packet-size exactly 1500; (3) hello-interval cap 10000;
  (4) message-digest-key md5 authentication type exactly 5.

Leaf accounting: train rules touch 25 leaf-slots over the 17
distinct range leaves (the P652 pair counts two slots); cost,
priority, delay-normalize interval, packet-size,
message-digest-key id and authentication type appear twice each
across train, dead-interval and hello-interval twice each
counting the P652 pair, every time with a different
predicate+threshold. Holdout rules touch 9 further leaf-slots
over 8 leaves (the P654 pair counts two slots), each with a
different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P647–P651 4 distinct each, P652 5 counting the pair's two
leaves, P653 4, P654 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v183** — RS from P653/P654 only, split
   `held_out_v183`, zero prompt overlap against every v1–v182
   file, gated in-generator.
2. **RS ip-Dialer** — profiles P647–P652 (part `rs_dialerip`).
3. **Finalize** — additions assembly, manifest_v183_addendum
   with strict coverage before/after, BUILD_V183_LOG
   completion, git freeze check on v1–v182 files.

Split quota: RS tranches v23–v181 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V183_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104/
  v174/v176/v178 and the 20 NO-GO Dialer classes of the v178 plan §1,
  and the four ospfv3 multi-area-id-cost classes' leaf-omitted
  SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166/v180).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v183

With v183 the ip-under-Dialer subtree has full IV/SR/TE/RS
depth over the v178 probe map (RS over all 17 range classes).
What remains: the last deferred Dialer protocol subtree (ipv6
— 11 GO classes, IV/SR/TE then RS), the other non-reserved
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Training stays held until
Avinash says run it in chat; v183 records land in later
snapshots.
