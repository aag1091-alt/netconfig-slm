# Corpus v69 plan — DEPTH tranche 67 (IV + SR/TE, cts tree)

Status: written 2026-12-04 BEFORE any v69 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the
`/native/cts/` tree (Cisco-IOS-XE-cts: TrustSec cache / credentials /
policy-server / role-based / server / sxp), which has PM breadth only
(v5/v6) and never IV/SR/TE/RS depth. It is one of the two remaining
frontiers named in the v61 plan §1 probe and the v68 plan §5. RS
profiles over this ground are deferred to v70 (the v67→v68 pattern).
No Codex gate. Corpus v1–v68 files are FROZEN. All v69 work lands as
new files: `gen_corpus_v69.py`, `corpus/parts_v69/`,
`corpus/instances_v69/`, `corpus/train_v69_additions.jsonl`,
`corpus/dev_v69_additions.jsonl`, `corpus/holdout_v69.jsonl`,
`corpus/BUILD_V69_LOG.md`, `corpus/manifest_v69_addendum.json`,
`verify_v69_holdout.py`, `verify_v69_iv.py`, `verify_v69_srte.py`
(+ `verify_v69_common.py`).

Method is v67's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). The Cisco-IOS-XE-cts module IS
in the scoped library, so arbitration is possible in principle.
States are built by a generic chain-driven builder (the
v49/v53/v57/v59/v61/v63/v65/v67 pattern: each class carries its
pyang schema chain — containers/lists/keys, choice and case nodes
elided in instance JSON exactly as yangson expects — and states are
built by walking the chain, qualifying each node's JSON key iff its
defining module differs from its parent's). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v69_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**104,323 train**, dev (incl. base) 4,618, holdouts total 10,665.
Coverage after v68 (strict, v3_coverage.py): **75,073 raw /
39,737 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,073 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the cts tree was PM-covered in v5/v6),
so coverage is expected to stay ~flat — the gain is instance-family
depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/cts/`
(transparent form) with a range or enumeration type, no must/when,
no union — the v53/v55/v57/v59/v61/v63/v65/v67 §1 filter: **42
candidates** measured, none pre-excluded. All 42 were probed with
`gen_corpus_v4.validate4` (yangson, scoped library, unmodified):
235 instances in total (per class: both range-boundary bads or the
enumeration bad, plus valid values, across the train context),
states built by the chain-driven builder with train-context key
dummies (list name EXP69A). **31 classes arbitrated exactly as
intended** (every bad rejected with an error citing the target leaf
node, every good accepted); **11 NO-GO**, excluded at plan time
(the NO_GO set in `gen_corpus_v69.py`):

- `/native/cts/dot1x-server-timeout`
- `/native/cts/dot1x-supp-timeout`
- `/native/cts/logging`
- `/native/cts/role-based/enforcement/vlan-lists`
- `/native/cts/sgt`
- `/native/cts/sxp/connection/peer/ipv4-with-vrf/mode`
- `/native/cts/sxp/connection/peer/ipv4-with-vrf/option`
- `/native/cts/sxp/connection/peer/ipv4-with-vrf/password`
- `/native/cts/sxp/connection/peer/ipv6-with-vrf/mode`
- `/native/cts/sxp/connection/peer/ipv6-with-vrf/option`
- `/native/cts/sxp/connection/peer/ipv6-with-vrf/password`

The NO-GO shapes are the familiar ones: the two top-level dot1x
timeouts and `/native/cts/sgt` (valid states rejected by the minimal
chain state), `logging` (single-member enumeration whose only valid
value is rejected), `role-based/enforcement/vlan-lists` (only 2 of
7 probe cases kept — leaf-list form), and the six
`sxp/connection/peer/ipv4-with-vrf|ipv6-with-vrf/*` classes
(with-vrf peer forms rejected while the no-vrf forms arbitrate
cleanly). No class was relabelled and no state was enriched to
rescue a class — the v53/v55/v61/v63/v65/v67 discipline. Note: the
v61 plan §1 summary counted cts as 32 GO / 10 NO-GO; the fresh
probe here counts 31 GO / 11 NO-GO — the differing class is
`role-based/enforcement/vlan-lists`. The fresh probe governs.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 3 classes — those **3 classes are IV-only** here, disclosed,
not padded. No GO class has a choice/case node in its chain. The
remaining **28 plain classes** (no key target, no choice/case in
chain) are IV + SR/TE eligible.

GO classes (all under `/native/cts`; type from pyang wide facts,
leaf must/when-free in every case; "plain" = IV + SR/TE eligible):

- `/native/cts/cache/nv-storage/nv-storage` — enumeration {bootflash:, crashinfo:, kinfo:, slot0:, usb0:} — enum, bads ['bogus-value'], valids ['bootflash:', 'crashinfo:', 'kinfo:', 'slot0:', 'usb0:'] — plain (IV + SR/TE)
- `/native/cts/credentials/type` — enumeration {0, 6, 7} — enum, bads ['bogus-value'], valids ['0', '6', '7'] — plain (IV + SR/TE)
- `/native/cts/critical-authentication/default/peer-sgt/range/range` — uint16 range 2..65519 — range, bads [1, 65520], valids [2, 65519, 32760, 3, 65518] — KEY-TARGET (IV-only)
- `/native/cts/critical-authentication/default/pmk/type` — enumeration {0, 6} — enum, bads ['bogus-value'], valids ['0', '6'] — plain (IV + SR/TE)
- `/native/cts/policy-server/name/port` — uint16 range 1025..65535 — range, bads [1024, 65536], valids [1025, 65535, 33280, 1026, 65534] — plain (IV + SR/TE)
- `/native/cts/policy-server/name/retransmit` — uint8 range 0..5 — range, bads [-1, 6], valids [0, 5, 2, 1, 4] — plain (IV + SR/TE)
- `/native/cts/policy-server/name/timeout` — uint8 range 1..60 — range, bads [0, 61], valids [1, 60, 30, 2, 59] — plain (IV + SR/TE)
- `/native/cts/policy-server/server-credential/encryption` — enumeration {0, 6, 7} — enum, bads ['bogus-value'], valids ['0', '6', '7'] — plain (IV + SR/TE)
- `/native/cts/role-based/enforcement/logging-interval` — uint32 range 5..86400 — range, bads [4, 86401], valids [5, 86400, 43202, 6, 86399] — plain (IV + SR/TE)
- `/native/cts/role-based/permissions/from/range/range` — uint16 range 0..65519 — range, bads [-1, 65520], valids [0, 65519, 32759, 1, 65518] — KEY-TARGET (IV-only)
- `/native/cts/role-based/permissions/from/range/to/range/range` — uint16 range 0..65519 — range, bads [-1, 65520], valids [0, 65519, 32759, 1, 65518] — KEY-TARGET (IV-only)
- `/native/cts/role-based/sgt-map-list/sgt` — uint16 range 2..65519 — range, bads [1, 65520], valids [2, 65519, 32760, 3, 65518] — plain (IV + SR/TE)
- `/native/cts/role-based/sgt-map-vlan-list/sgt-map/sgt` — uint16 range 2..65521 — range, bads [1, 65522], valids [2, 65521, 32761, 3, 65520] — plain (IV + SR/TE)
- `/native/cts/server/deadtime` — uint32 range 0..864000 — range, bads [-1, 864001], valids [0, 864000, 432000, 1, 863999] — plain (IV + SR/TE)
- `/native/cts/server/load-balance/method/least-outstanding/batch-size` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/cts/server/test/all/deadtime` — uint32 range 0..864000 — range, bads [-1, 864001], valids [0, 864000, 432000, 1, 863999] — plain (IV + SR/TE)
- `/native/cts/server/test/all/idle-time` — uint32 range 0..14400 — range, bads [-1, 14401], valids [0, 14400, 7200, 1, 14399] — plain (IV + SR/TE)
- `/native/cts/server/test/server/deadtime` — uint32 range 0..864000 — range, bads [-1, 864001], valids [0, 864000, 432000, 1, 863999] — plain (IV + SR/TE)
- `/native/cts/server/test/server/idle-time` — uint32 range 0..14400 — range, bads [-1, 14401], valids [0, 14400, 7200, 1, 14399] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv4-no-vrf/mode` — enumeration {local, peer} — enum, bads ['bogus-value'], valids ['local', 'peer'] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv4-no-vrf/option` — enumeration {both, listener, speaker} — enum, bads ['bogus-value'], valids ['both', 'listener', 'speaker'] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv4-no-vrf/password` — enumeration {default, none, key-chain} — enum, bads ['bogus-value'], valids ['default', 'none', 'key-chain'] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv6-no-vrf/mode` — enumeration {local, peer} — enum, bads ['bogus-value'], valids ['local', 'peer'] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv6-no-vrf/option` — enumeration {both, listener, speaker} — enum, bads ['bogus-value'], valids ['both', 'listener', 'speaker'] — plain (IV + SR/TE)
- `/native/cts/sxp/connection/peer/ipv6-no-vrf/password` — enumeration {default, none, key-chain} — enum, bads ['bogus-value'], valids ['default', 'none', 'key-chain'] — plain (IV + SR/TE)
- `/native/cts/sxp/default/password/type` — enumeration {0, 6, 7} — enum, bads ['bogus-value'], valids ['0', '6', '7'] — plain (IV + SR/TE)
- `/native/cts/sxp/listener/delete-hold-down` — uint16 range 120..65535 — range, bads [119, 65536], valids [120, 65535, 32827, 121, 65534] — plain (IV + SR/TE)
- `/native/cts/sxp/listener/hold-time/min-time` — uint16 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — plain (IV + SR/TE)
- `/native/cts/sxp/reconciliation/period` — uint32 range 0..64000 — range, bads [-1, 64001], valids [0, 64000, 32000, 1, 63999] — plain (IV + SR/TE)
- `/native/cts/sxp/retry/period` — uint32 range 0..64000 — range, bads [-1, 64001], valids [0, 64000, 32000, 1, 63999] — plain (IV + SR/TE)
- `/native/cts/sxp/speaker/hold-time` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP69A / EXP69B / EXP69C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v69 is generated BEFORE any train part, from
NEW reservation material only: name HOLD69CT, pid 6900, ip
10.99.0.1, plus the disjoint holdout value pools of the v61
`_values_for` pattern (range classes: bad a−2, valids drawn from
the reserved interior points; enumeration classes: bad
"not-a-real-value", first member as valid). For the 23 GO classes
whose chain-built state is identical under the train and holdout
contexts (no list ancestor, or list keys with context-invariant
dummies — computed and listed in verify_v69_holdout.py),
disjointness rests on the disjoint value pools plus the
zero-prompt-overlap gate (gated in-generator: any holdout prompt
colliding with a prior file aborts the build; independently
verified). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v69 reservations are fresh v69 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v69** — IV + SR/TE from the §2 reservations only,
   split `held_out_v69`, zero prompt overlap against every
   v1–v68 file, gated in-generator.
2. **IV cts** — the §1 classes, each with matched train-context
   cases (range: both boundary bads + valids split across two
   contexts; enumeration: bad + all members).
3. **SR/TE cts** — paired state_reconstruction / typed_edit over
   the 28 eligible classes, op rotation set/add/unset by class
   index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v69_addendum with
   strict coverage before/after, BUILD_V69_LOG completion, git
   freeze check on v1–v68 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V69_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v69

With v69 the cts tree has IV/SR/TE depth over all 31
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v69 range classes (v70, the v67→v68 pattern), then the last
probed subtree (object-group 43 GO, almost all enumerations),
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as
he stated it).
