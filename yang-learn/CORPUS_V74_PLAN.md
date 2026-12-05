# Corpus v74 plan — DEPTH tranche 72 (IV + SR/TE, radius + tacacs trees)

Status: written 2026-12-04 BEFORE any v74 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the two
subtrees inventoried in the v72 plan §1 probe session and deferred
there and in v73 §5: `/native/radius/` and `/native/tacacs/` (both
defined by Cisco-IOS-XE-aaa, fully in the scoped library). Both
trees have PM breadth only (v5/v6) and never IV/SR/TE/RS depth.
RS profiles over this ground are deferred to v75 (the v72→v73
pattern). No Codex gate. Corpus v1–v73 files are FROZEN. All v74
work lands as new files: `gen_corpus_v74.py`,
`corpus/parts_v74/`, `corpus/instances_v74/`,
`corpus/train_v74_additions.jsonl`,
`corpus/dev_v74_additions.jsonl`, `corpus/holdout_v74.jsonl`,
`corpus/BUILD_V74_LOG.md`, `corpus/manifest_v74_addendum.json`,
`verify_v74_holdout.py`, `verify_v74_iv.py`,
`verify_v74_srte.py` (+ `verify_v74_common.py`).

Method is v72's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v59/v61/v63/v65/v67/v69/v72
pattern: each class carries its pyang schema chain —
containers/lists/keys, choice and case nodes elided in instance
JSON exactly as yangson expects — and states are built by walking
the chain, qualifying each node's JSON key iff its defining module
differs from its parent's). Intended labels yangson disagrees with
are DROPPED and reported, never relabeled. Every batch is verified
by fresh independent checker code (`verify_v74_*.py`). PV is
skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**106,789 train**, dev (incl. base) 4,808, holdouts total 11,405.
Coverage after v73 (strict, v3_coverage.py): **75,081 raw /
39,745 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,081 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the radius/tacacs trees were
PM-covered in v5/v6), so coverage is expected to stay ~flat — the
gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/radius/`
and `/native/tacacs/` (transparent form) with a range or
enumeration type, no must/when, no union — the established §1
filter: **33 candidates** measured (radius 22, tacacs 11), none
pre-excluded. All 33 were probed FRESH in this session with
yangson against the scoped library (via `validate_instances.py`,
the standalone validator; states built by the chain-driven builder
with a probe context): per class one valid value (first train
valid) and one bad value (first train bad), 66 instances. **32
classes arbitrated exactly as intended** (valid accepted; bad
rejected with an error citing the target leaf — 32/32 bad
citations name the target leaf); **1 NO-GO**, excluded at plan
time (the NO_GO set in `gen_corpus_v74.py`):

- `/native/radius/server/attribute/policy-name/req-type`

The NO-GO shape: the target is a key of the `policy-name` list,
and yangson rejects even the valid state with SchemaError
"missing-data: expected 'name'" on the `policy-name` entry — the
list entry requires the sibling leaf `name`, which the generic
chain builder (key dummies + target only) does not supply. This
reproduces the v72 plan §1 inventory exactly (radius 21 GO /
1 NO-GO of 22; tacacs 11 GO / 0 NO-GO of 11). No class was
relabelled and no state was enriched to rescue the class — the
v53/v55/v61 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 1 GO class, and 13 further GO classes carry a choice/case
node in their chain — those **14 classes are IV-only** here,
disclosed, not padded (radius automate-tester idle-time-config
and the 8 radius tls-dtls-type classes via the `tls-dtls-set`
choice; the 5 tacacs security-protocol tls classes via the
`protocol` choice; the tacacs match-server-identity id-type class
is both key-target and choice-bearing). The remaining **18 plain
classes** (no key target, no choice/case in chain) are IV + SR/TE
eligible.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Radius (21 GO, all under `/native/radius`):

- `/native/radius/filter/match` — enumeration {match-all, match-any} — plain (IV + SR/TE)
- `/native/radius/server/address/acct-port` — uint16 range 0..65534 — plain (IV + SR/TE)
- `/native/radius/server/address/auth-port` — uint16 range 0..65534 — plain (IV + SR/TE)
- `/native/radius/server/automate-tester/idle-time-config` — uint16 range 1..35791 — IV-only (choice in chain)
- `/native/radius/server/backoff/exponential/backoff-retry` — uint8 range 1..50 — plain (IV + SR/TE)
- `/native/radius/server/backoff/exponential/max-delay` — uint8 range 1..120 — plain (IV + SR/TE)
- `/native/radius/server/dscp/acct` — uint32 range 1..63 — plain (IV + SR/TE)
- `/native/radius/server/dscp/auth` — uint32 range 1..63 — plain (IV + SR/TE)
- `/native/radius/server/key/encryption` — enumeration {0, 5, 6, 7} — plain (IV + SR/TE)
- `/native/radius/server/pac/key/encryption` — enumeration {0, 6, 7} — plain (IV + SR/TE)
- `/native/radius/server/retransmit` — uint8 range 0..100 — plain (IV + SR/TE)
- `/native/radius/server/timeout` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/radius/server/tls-dtls-type/dtls/cipher` — enumeration {tls13-aes256-gcm-sha384} — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/dtls/idletimeout` — uint32 range 60..86400 — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/dtls/port` — uint16 range 1..65535 — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/dtls/version` — enumeration {TLSv1.3} — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/tls/cipher` — enumeration {tls13-aes256-gcm-sha384} — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/tls/idletimeout` — uint32 range 60..86400 — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/tls/port` — uint16 range 1..65535 — IV-only (choice in chain)
- `/native/radius/server/tls-dtls-type/tls/version` — enumeration {TLSv1.3} — IV-only (choice in chain)
- `/native/radius/server/tls/port` — uint16 range 1..65535 — plain (IV + SR/TE)

Tacacs (11 GO, all under `/native/tacacs`):

- `/native/tacacs/server-ordered/server/key/encryption` — enumeration {0, 7, 6} — plain (IV + SR/TE)
- `/native/tacacs/server-ordered/server/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/tacacs/server-ordered/server/security-protocol/tls/connection-timeout` — uint16 range 1..65535 — IV-only (choice in chain)
- `/native/tacacs/server-ordered/server/security-protocol/tls/idle-timeout` — uint16 range 60..600 — IV-only (choice in chain)
- `/native/tacacs/server-ordered/server/security-protocol/tls/match-server-identity/id-type` — enumeration {dns-id, srv-id, ip-address} — IV-only (key target + choice in chain)
- `/native/tacacs/server-ordered/server/security-protocol/tls/port` — port-number range 1..65535 (uint16 1..65535) — IV-only (choice in chain)
- `/native/tacacs/server-ordered/server/security-protocol/tls/retries` — uint16 range 1..65535 — IV-only (choice in chain)
- `/native/tacacs/server-ordered/server/timeout` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/tacacs/server/key/encryption` — enumeration {0, 7, 6} — plain (IV + SR/TE)
- `/native/tacacs/server/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/tacacs/server/timeout` — uint16 range 1..1000 — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP74A / EXP74B / EXP74C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type — radius `server`/`filter` key `id` and tacacs
`server` key `name` both draw the context name). Holdout-v74 is
generated BEFORE any train part, from NEW reservation material
only: name HOLD74RT, pid 7400, ip 10.98.0.1, plus the disjoint
holdout value pools of the established `_values_for` pattern
(range classes: bad a−2, valids drawn from the reserved interior
points; enumeration classes: bad "not-a-real-value", first member
as valid). Every GO class's chain passes through a list whose key
dummy is the context name, so no GO class is context-invariant:
train and holdout states differ by construction on every class,
and disjointness is additionally gated by the zero-prompt-overlap
gate (any holdout prompt colliding with a prior file aborts the
build; independently verified). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — holdout-v74 reservations are fresh v74
material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v74** — IV + SR/TE from the §2 reservations only,
   split `held_out_v74`, zero prompt overlap against every
   v1–v73 file, gated in-generator.
2. **IV radius+tacacs** — the §1 classes, each with matched
   train-context cases (range: both boundary bads + valids split
   across two contexts; enumeration: bad + all members).
3. **SR/TE radius+tacacs** — paired state_reconstruction /
   typed_edit over the 18 eligible classes, op rotation
   set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v74_addendum with
   strict coverage before/after, BUILD_V74_LOG completion, git
   freeze check on v1–v73 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V74_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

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

## 5. After v74

With v74 the radius and tacacs trees have IV/SR/TE depth over all
32 yangson-arbitrable classes probed in §1. Next: RS profiles over
the v74 range classes (v75, the v72→v73 pattern), cross-family
compositions, or new arbitrable ground. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen (US
model, "Thinking Systems Inkling 2 Mini", name as he stated it).
(The full-corpus Tinker run launched 2026-12-04 at Avinash's
direct word in chat is separate work, observed running and left
untouched by this job; this tranche does no training, $0 spend.)
