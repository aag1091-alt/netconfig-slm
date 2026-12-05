# Corpus v80 plan — DEPTH tranche 78 (IV + SR/TE, radius-server + ldap + access-session trees)

Status: written 2026-12-05 BEFORE any v80 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v79 closed the domain /
hw-module / redundancy trees (full IV/SR/TE/RS depth over the v78
probe map) and named the next frontier as further new arbitrable
ground from the v78 §1 inventory: 234 further GO classes in smaller
subtrees. This tranche takes the next three trees in the standing
priority order — `/native/radius-server/`, `/native/ldap/` and
`/native/access-session/` — with a FRESH inventory + probe session
(2026-12-05, this plan §1): **36 candidates, 33 GO / 3 NO-GO**.
`/native/clock/` was probed in the same session (14 candidates,
14 GO) but is NOT in this tranche: the first three trees already
yield 33 GO classes, above the ~30-GO threshold for adding clock,
so clock stays unbuilt supply for a later tranche (disclosed in
§1, not silently dropped). All three chosen trees have PM breadth
only (v5/v6) and never IV/SR/TE/RS depth. RS profiles over this
ground are deferred to v81 (the v78→v79 pattern). No Codex gate.
Corpus v1–v79 files are FROZEN. All v80 work lands as new files:
`gen_corpus_v80.py`, `corpus/parts_v80/`, `corpus/instances_v80/`,
`corpus/train_v80_additions.jsonl`, `corpus/dev_v80_additions.jsonl`,
`corpus/holdout_v80.jsonl`, `corpus/BUILD_V80_LOG.md`,
`corpus/manifest_v80_addendum.json`, `verify_v80_holdout.py`,
`verify_v80_iv.py`, `verify_v80_srte.py` (+ `verify_v80_common.py`).

Method is v78's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78 pattern: each
class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v80_*.py`). PV is skipped
(NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**109,218 train**, dev (incl. base) 5,053, holdouts total 12,209.
Coverage after v79 (strict, v3_coverage.py): **75,092 raw /
39,756 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,092 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, under the three priority prefixes
`/native/radius-server/`, `/native/ldap/` and
`/native/access-session/` — 36 candidates (radius-server 17,
ldap 9, access-session 10), matching the v78 §1 inventory counts
for these trees exactly. Every candidate was probed FRESH in this
session with yangson against the scoped library (via
`validate_instances.py`; states built by the v78 chain-driven
builder with a probe context): per class one valid value (first
train valid) and one bad value (first train bad), 72 instances.
**33 classes arbitrated exactly as intended** (valid accepted;
bad rejected with an error citing the target leaf); **3 NO-GO**,
all in radius-server, excluded at plan time (the NO_GO set in
`gen_corpus_v80.py`):

- `/native/radius-server/deadtime` (uint32 range 1..1440),
  `/native/radius-server/retransmit` (uint8 range 0..100) and
  `/native/radius-server/timeout` (uint16 range 1..1000) — the
  chain-built state fails with RawMemberError on the leaf member
  itself (`/Cisco-IOS-XE-native:native/radius-server/<leaf>`):
  these three direct children of the `radius-server` container do
  not resolve as plain members of that container in the scoped
  library, so even the valid instance is rejected before the
  target leaf's own constraint is reached.

No class was relabelled and no state was enriched to rescue a
class — the v53/v55/v61/v76/v78 discipline. No multi-part-range
pre-exclusions occurred in these trees (every candidate's value
pool derives cleanly with the established `_values_for`).

`/native/clock/` (probed in the same session, NOT built here):
14 candidates, **14 GO / 0 NO-GO** — 12 carry a choice/case node
in their chain (the summer-time date/recurring classes, IV-only)
and 2 are plain (timezone hours/minutes). Per the standing
threshold rule (add clock only if the first three trees yield
fewer than ~30 GO classes; they yield 33), clock is deferred
whole to a later tranche; none of its classes appear in v80.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in exactly 1 GO class (ldap attribute-map attr-type) and no
GO class carries a choice/case node in its chain — that **1 class
is IV-only**, disclosed, not padded. The remaining **32 plain
classes** (no key target, no choice/case in chain) are IV + SR/TE
eligible. All 33 GO classes are plain `leaf` kind — there is no
leaf-list class in this tranche, so the v78 group/vpn citation /
applier drop shape is not expected here (any drop that does occur
is reported per batch, never padded around). No GO class is a
single-member enumeration.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Radius-server (14 GO, all under `/native/radius-server`):

- `/native/radius-server/cache/expiry-time/expiry` — uint32 range 0..2147483647 — plain (IV + SR/TE)
- `/native/radius-server/cache/expiry-time/options-value/rules-value` — enumeration {enforce, failover} — plain (IV + SR/TE)
- `/native/radius-server/cache/expiry-time/options-value/time-value` — enumeration {hours, minutes} — plain (IV + SR/TE)
- `/native/radius-server/dead-criteria/time` — uint8 range 1..120 — plain (IV + SR/TE)
- `/native/radius-server/dead-criteria/tries` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/radius-server/dscp/acct` — uint32 range 1..63 — plain (IV + SR/TE)
- `/native/radius-server/dscp/auth` — uint32 range 1..63 — plain (IV + SR/TE)
- `/native/radius-server/host/acct-port` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/radius-server/host/auth-port` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/radius-server/host/retransmit` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/radius-server/host/test/username/key/encryption` — enumeration {0, 7} — plain (IV + SR/TE)
- `/native/radius-server/host/timeout` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/radius-server/key/encryption` — enumeration {0, 6, 7} — plain (IV + SR/TE)
- `/native/radius-server/load-balance/method/least-outstanding/batch-size` — uint32 range 1..2147483647 — plain (IV + SR/TE)

LDAP (9 GO, all under `/native/ldap`):

- `/native/ldap/attribute-map/map/type/attr-type` — enumeration {aggregation-aaa, bsn-acl-name, bw-area-code, bw-city-name, bw-class, bw-e164-country-code, bw-iso-country-code, bw-operator-name, bw-state-name, bw-user-group, bw-venue-description, bw-venue-id, bw-venue-nam, bw-venue-tz, password, sub-qos-policy-in, sub-qos-policy-out, svr-device-model-number, svr-device-type, svr-lat-long, svr-network-type, svr-venue-category, svr-zip-code, timeout, tunnel-id, tunnel-medium-type, tunnel-private-group-id, tunnel-type} — key-target (IV-only)
- `/native/ldap/server-ordered/server/bind/bind-pass/pass-type` — enumeration {0, 6, 7} — plain (IV + SR/TE)
- `/native/ldap/server-ordered/server/deadtime` — uint32 range 1..1440 — plain (IV + SR/TE)
- `/native/ldap/server-ordered/server/timeout/retransmit` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/ldap/server-ordered/server/transport/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/ldap/server/bind/pass-type` — enumeration {0, 6, 7} — plain (IV + SR/TE)
- `/native/ldap/server/deadtime` — uint32 range 1..1440 — plain (IV + SR/TE)
- `/native/ldap/server/timeout/retransmit` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/ldap/server/transport/port` — uint16 range 1..65535 — plain (IV + SR/TE)

Access-session (10 GO, all under `/native/access-session`):

- `/native/access-session/acl/ack-timer` — uint16 range 20..300 — plain (IV + SR/TE)
- `/native/access-session/cache/limit` — uint16 range 0..24000 — plain (IV + SR/TE)
- `/native/access-session/event-logging/enable/session-limit/event-limit` — uint8 range 1..200 — plain (IV + SR/TE)
- `/native/access-session/event-logging/enable/session-limit/value` — uint16 range 1..4000 — plain (IV + SR/TE)
- `/native/access-session/interface-template/sticky/timer` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/access-session/limit/profiles/profile/data-limit/value` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/access-session/limit/profiles/profile/max-limit/value` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/access-session/limit/profiles/profile/voice-limit/value` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/access-session/pqc-type` — enumeration {pqc, non-pqc, hybrid, all} — plain (IV + SR/TE)
- `/native/access-session/tls-version` — enumeration {1.0, 1.2, all, 1.3} — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP80A / EXP80B / EXP80C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v80 is generated BEFORE any train part, from
NEW reservation material only: name HOLD80RS, pid 8000, ip
10.98.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies), disjointness rests on the disjoint
value pools plus the zero-prompt-overlap gate (any holdout prompt
colliding with a prior file aborts the build; independently
verified); those classes are enumerated in
`verify_v80_holdout.py` as CTX_INVARIANT_PATHS (the v72/v78
pattern). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v80 reservations are fresh v80 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v80** — IV + SR/TE from the §2 reservations only,
   split `held_out_v80`, zero prompt overlap against every
   v1–v79 file, gated in-generator.
2. **IV radius-server+ldap+access-session** — the §1 classes,
   each with matched train-context cases (range: both boundary
   bads + valids split across two contexts; enumeration: bad +
   all members).
3. **SR/TE radius-server+ldap+access-session** — paired
   state_reconstruction / typed_edit over the 32 eligible
   classes, op rotation set/add/unset by class index, 4 variants
   each.
4. **Finalize** — additions assembly, manifest_v80_addendum with
   strict coverage before/after, BUILD_V80_LOG completion, git
   freeze check on v1–v79 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V80_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  for Cisco-IOS-XE-mdns-gateway (v76 §1), and for
  Cisco-IOS-XE-track (v78 §1). This plan §1 adds a narrower
  member-level case: the three direct radius-server leaves
  (deadtime / retransmit / timeout) fail RawMemberError as plain
  members of their own container in the scoped library.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v80

With v80 the radius-server, ldap and access-session trees have
IV/SR/TE depth over all 33 yangson-arbitrable classes probed in
§1. Next: RS profiles over the v80 range classes (v81, the
v78→v79 pattern), cross-family compositions, or further new
arbitrable ground (the probed-but-unbuilt clock tree — 14 GO —
and the remaining v78 §1 inventory supply: snmp 17, login 13,
identity 12, user-name 10 and dozens of smaller subtrees, ~187
further GO classes). Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it). (The full-corpus
Tinker run launched 2026-12-04 at Avinash's direct word in chat is
separate work, observed running and left untouched by this job;
this tranche does no training, $0 spend.)
