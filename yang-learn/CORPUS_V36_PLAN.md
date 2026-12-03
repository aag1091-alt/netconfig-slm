# Corpus v36 plan — DEPTH tranche 34 (RS, AAA second-subtree profiles)

Status: written 2026-12-03 BEFORE any v36 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v22–v35 completed the first full IV/SR/TE/RS depth pass over
the standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA),
the second-pass AAA headroom classes (v34) and the AAA second
subtree IV/SR/TE (v35). This tranche supplies the RS profiles v35
explicitly deferred ("RS is NOT in this tranche (IV/SR/TE only, the
v32/v34 pattern)", CORPUS_V35_PLAN §0 / BUILD_V35_LOG drops
summary), following the v23/v25/v27/v29/v31/v33 RS method exactly.
No Codex gate (the board does not block generation). Corpus
v1–v35 files are FROZEN: no earlier corpus file, part, manifest,
holdout or combined train file is modified. All v36 work lands as
new files: `gen_corpus_v36.py`, `corpus/parts_v36/`,
`corpus/train_v36_additions.jsonl`,
`corpus/dev_v36_additions.jsonl`, `corpus/holdout_v36.jsonl`,
`corpus/BUILD_V36_LOG.md`, `corpus/manifest_v36_addendum.json`,
`verify_v36_rs.py`, `verify_v36_holdout.py`,
`verify_v36_common.py`.

Why RS, why the AAA second subtree: PM train breadth is EXHAUSTED
(v21 finalize: 0 train-eligible facts outside the reserved
slices). v35 added IV + SR/TE depth for the AAA subtrees v32 left
un-probed (radius server / proxy / group server-private / cache /
attribute-list) and deferred RS. This tranche supplies that design:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) AAA
second-subtree leaves, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v3–v5, v23, v25, v27, v29, v31, v33 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-probed 2026-12-03, §1 — all 20
v35 range classes present, ranges identical to the v35 §1
yangson-probed values, every class must/when-free). Design guard
from the v23 build, applied in v25/v27/v29/v31/v33 and here: no
profile reuses the same leaf in two of its rules (the v23 P32
rules (1)/(4) collision); every v36 profile targets at least four
DISTINCT leaves (a pair rule targets two distinct leaves and
counts both).

Baseline (re-verified 2026-12-03 by line count): corpus total
**81,433 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310 + v31 335 + v32 330 + v33 335 + v34 114 + v35
318), dev (incl. base) 3,550, holdouts total 3,660 (holdout-v*
3,410 + held_out_v3 250). Coverage after v35 (strict,
v3_coverage.py): **74,956 raw / 39,620 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 74,956 = 97.3% of the
goal). This is a DEPTH tranche over leaves already
PM/IV/SR/TE-evidenced in v5/v6/v35, so raw/normalized coverage is
expected to stay flat — the gain is RS depth on the AAA second
subtree, reported as such.

## 1. Source paths (pyang facts, re-probed 2026-12-03)

All twenty rule-target leaves are constrained facts in the wide
pyang supply (ranges below are the v35 §1 yangson-probed values,
re-confirmed against `wide_facts` 2026-12-03 — every path
present, every range identical, every fact must/when-free):

Radius group entries (`/native/aaa/group/server/radius`):

- `dscp/auth` — uint32 1..63
- `cache/expiry-time/expiry` — uint32 0..2147483647
- `server-private/acct-port` — uint16 0..65534
- `server-private/auth-port` — uint16 0..65534
- `server-private/retransmit` — uint8 0..100
- `server-private/timeout` — uint16 1..1000

Tacacsplus group entries (`/native/aaa/group/server/tacacsplus`):

- `cache/expiry` — uint32 0..2147483647
- `server-private/port` — uint16 1..65535
- `server-private/timeout` — uint16 1..1000

Radius server subtree (`/native/aaa/server/radius`):

- `dynamic-author/tls/port` — uint16 0..65535
- `proxy/timer/disconnect/acct-stop` — uint16 0..43200
- `proxy/timer/disconnect/reauth-fail` — uint16 0..43200
- `proxy/timer/ip-address` — uint16 0..43200
- `proxy/timer/reconnect` — uint16 0..43200
- `proxy/timer/request` — uint16 0..43200
- `proxy/timer/roaming` — uint16 0..43200
- `proxy/session-identifier/attribute` — uint8 1..255
- `proxy/session-identifier/vsa/type` — uint8 1..255
- `proxy/session-identifier/vsa/vendor` — uint16 1..65535

Attribute lists (`/native/aaa/attribute/list`):

- `attribute/type/tag` — uint8 1..31

Excluded at plan time (never relabeled): the four v35
duplicate-key classes (RS predicates are over scalar leaves, not
list identity), the proxy client-list repetitions of the same
leaves (v35 §1 disclosed them as not generated; the plain proxy
forms carry the same leaves here), and the v32/v35 NO-GO classes
(unqualified members, union-typed leaves as arbitrated values,
all must/when facts) — all stay excluded.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23/v25/v27/v29/v31/v33 verifier style): cap
("must not exceed N"), floor ("must be at least N"), multiple
("must be a multiple of N"), exactly ("must be exactly N"), and
one pair comparison per profile at most ("X must be below Y",
both values in the question). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Pair-rule question nouns carry no digits (the
verifier extracts both values from the question text), so pair
nouns are the short forms ("aaa radius server-private timeout",
"aaa tacacsplus server-private timeout", "aaa radius proxy timer
acct-stop", "aaa radius proxy timer roaming").

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout, P39–P44 v25 train, P45/P46 v25
holdout, P47–P52 v27 train, P53/P54 v27 holdout, P55–P60 v29
train, P61/P62 v29 holdout, P63–P68 v31 train, P69/P70 v31
holdout, P71–P76 v33 train, P77/P78 v33 holdout. v36 train =
**P79–P84**; v36 holdout = **P85/P86** (reserved — never in any
train/dev record; the generator asserts no train/dev prompt
contains "profile P85" or "profile P86"). Holdout profiles,
thresholds and question values are disjoint from train by
construction, and the zero-prompt-overlap gate (batch order §3)
enforces it mechanically. The v35 IV/SR/TE reservations
(GRP-HOLDOUT / ATTR-HOLDOUT names, holdout value pools) are
untouched — RS records embed no instance states, so no AAA
names appear in them at all.

Train profiles (4 rules × 15 questions = 60 records each, 360
total; at least four distinct leaves per profile):

- **P79 aaa radius proxy standard**: (1) proxy timer acct-stop
  cap 3600; (2) session-identifier attribute floor 16;
  (3) dynamic-author tls port exactly 2083; (4) radius cache
  expiry cap 86400.
- **P80 aaa server-private discipline**: (1) radius
  server-private acct-port cap 2000; (2) radius server-private
  timeout floor 5; (3) radius server-private retransmit
  multiple of 5; (4) attribute type tag cap 20.
- **P81 aaa tacacsplus second-subtree standard**:
  (1) tacacsplus cache expiry floor 3600; (2) tacacsplus
  server-private port exactly 49; (3) tacacsplus server-private
  timeout cap 30; (4) radius dscp auth cap 46.
- **P82 aaa proxy timer conservative**: (1) proxy timer
  reauth-fail cap 7200; (2) proxy timer ip-address floor 300;
  (3) proxy timer reconnect multiple of 60; (4) session-
  identifier vsa type exactly 26.
- **P83 aaa second-subtree relation standard**: (1) pair —
  radius server-private timeout below tacacsplus server-private
  timeout; (2) proxy timer roaming cap 1800; (3) radius
  server-private auth-port cap 1812; (4) proxy timer request
  floor 120.
- **P84 aaa strict second subtree**: (1) session-identifier vsa
  vendor cap 1000; (2) attribute type tag multiple of 5;
  (3) radius dscp auth floor 8; (4) proxy timer reconnect cap
  14400.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P85 aaa second-subtree reserved standard**: (1) proxy timer
  acct-stop floor 600; (2) radius server-private acct-port
  exactly 1813; (3) tacacsplus cache expiry cap 604800;
  (4) session-identifier vsa type cap 100.
- **P86 aaa holdout timer relation standard**: (1) pair —
  proxy timer acct-stop below proxy timer roaming;
  (2) radius server-private timeout multiple of 10;
  (3) attribute type tag exactly 5; (4) dynamic-author tls
  port cap 10000.

Question values are fixed per rule in `gen_corpus_v36.py`
(boundary-hugging mixes in the v23/v25/v27/v29/v31/v33 style:
values on both sides of every threshold, the threshold itself
repeated, scenario numbers in the question text so repeated
values still yield distinct prompts). Profile rule texts are
authored, never templated from schema text (SCALE_DESIGN
discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v36** — RS P85/P86 only, split `held_out_v36`,
   zero prompt overlap against every v1–v35 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS AAA second subtree** — P79–P84, prompt-deduped against
   ALL prior files + holdout-v36, splits by the v4 group-ordered
   quota (quota 24, v23/v25/v27/v29/v31/v33 RS precedent: 360
   records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v36_addendum with
   strict coverage before/after (same file-set convention as
   v35 finalize — v35 set + v36 train/dev additions),
   BUILD_V36_LOG completion, git freeze check on v1–v35 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V36_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: VRF definitions required by cross-tree must
  expressions stay out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V36_LOG.md and are skipped, never stalled on.

## 5. After v36

With v36, the AAA second subtree has full IV/SR/TE/RS depth and
the AAA tree is mined out on the current probe map (v35 §5).
Remaining frontiers need a fresh methodology call: second-pass
depth in earlier families (e.g. the crypto rest-of-tree named in
v28 §1 — ipsec/isakmp profiles, pki, gdoi, ssl, dynamic-map,
map — and the SNMP rest-of-tree named in v30 §1), cross-family
compositions, or new arbitrable ground in other families'
un-probed subtrees. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
