# Corpus v53 plan — DEPTH tranche 51 (IV + SR/TE, LISP unprobed ground)

Status: written 2026-12-03 BEFORE any v53 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v24 gave IV/SR/TE depth to ~21
classes of `/native/router/lisp`, v45/v46 completed the LISP
rest-of-tree second pass over 27 further classes. This tranche takes
the frontier the v45 plan §1 and BUILD_V45_LOG named next: the ~179
unprobed candidates disclosed there — deeper list-nested and
route-import subtrees under `/native/router/lisp` that v24/v45 did
not probe. RS profiles over this ground are deferred to v54 (the
v45→v46 pattern). No Codex gate. Corpus v1–v52 files are FROZEN.
All v53 work lands as new files: `gen_corpus_v53.py`,
`corpus/parts_v53/`, `corpus/instances_v53/`,
`corpus/train_v53_additions.jsonl`,
`corpus/dev_v53_additions.jsonl`, `corpus/holdout_v53.jsonl`,
`corpus/BUILD_V53_LOG.md`, `corpus/manifest_v53_addendum.json`,
`verify_v53_holdout.py`, `verify_v53_iv.py`, `verify_v53_srte.py`
(+ `verify_v53_common.py`).

Method is v45/v49's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). States are built by a
generic chain-driven builder (the v49 pattern): each class carries
its pyang schema chain (containers/lists/keys, choice and case
nodes elided in instance JSON exactly as yangson expects), and
states are built by walking the chain. Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v53_*.py`). PV is skipped (NO_RENDERER for LISP).

Baseline (verified 2026-12-03 by line count): corpus total
**87,571 train**, dev (incl. base) 3,967, holdouts total 5,881.
Coverage after v52 (strict, v3_coverage.py): **75,013 raw /
39,677 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,013 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Candidate supply: the wide pyang facts under
`/native/router/lisp/` (container form) with a range or
enumeration type, no must/when, no union — the v45 §1 filter —
excluding every class v24 or v45 used: **181 candidates**
measured (the v45 plan's "~179 unprobed" estimate for this same
set; the measured count is reported, not the estimate). Probed
with `gen_corpus.run_validator` (yangson, scoped library,
unmodified), 700 instances (per class: both range-boundary bads
or the enumeration bad, plus two valid values), states built by
the chain-driven builder with train-context key dummies
(name S-CORE, address 10.2.2.2, instance-id 100). **ALL 181
classes arbitrated exactly as intended** (every bad rejected
with a YangTypeError citing the target leaf node, every good
accepted); **0 NO-GO**. Two probe-harness bugs were caught and
fixed before this result (a state-nesting error and a
detail-truncation error in the probe script itself; no class was
relabelled — the corrected probe is the one reported here).

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 33 classes (KEY-TARGET) and a choice/case node appears in
the chain of 71 further classes — those **104 classes are
IV-only** here, disclosed, not padded. The remaining **77 plain
classes** (no key target, no choice/case in chain) are IV +
SR/TE eligible.

GO classes (all under `/native/router/lisp`, presence container
`Cisco-IOS-XE-lisp:lisp`; type from pyang wide facts, leaf
must/when-free in every case; "plain" = IV + SR/TE eligible):

- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/site/allow-locator-default-etr/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/default/site/default/allow-locator-default-etr/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/extranet/eid-record-provider/distance/extranet-policy` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/extranet/eid-record-subscriber/service-insertion/service-id` — uint16 range 1..8 — range, bads [0, 9], valids [1, 8, 4, 2, 7] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/eid-notify/gateway-key/key/key-0/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/eid-notify/gateway-key/key/key-6/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/eid-notify/gateway-key/key/key-pwd/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-0/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-0/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-6/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-6/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-7/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-7/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-pwd/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/map-server/rloc/members/modify-discovered/operator` — enumeration {add, override} — enumeration, bad ['bogus-value'], valids ['add', 'override'] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/map-server/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/other-xtr-probe/period` — uint16 range 5..900 — range, bads [4, 901], valids [5, 900, 452, 6, 899] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/eid-table/vlan` — uint16 range 1..4094 — range, bads [0, 4095], valids [1, 4094, 2047, 2, 4093] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/eid-table/vlan` — uint16 range 1..4094 — range, bads [0, 4095], valids [1, 4094, 2047, 2, 4093] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ethernet/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/alt/summary-route/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/alt/summary-route/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv4/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/alt/summary-route/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/alt/summary-route/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/prefix-list-proto/protocol` — enumeration {application, bgp, connected, eigrp, isis, maximum-prefix, nd, ospf, static, rip} — enumeration, bad ['bogus-value'], valids ['application', 'bgp', 'connected', 'eigrp', 'isis', 'maximum-prefix', 'nd', 'ospf', 'static', 'rip'] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/prefix-list-proto/protocol` — enumeration {application, bgp, connected, eigrp, isis, maximum-prefix, nd, ospf, static, rip} — enumeration, bad ['bogus-value'], valids ['application', 'bgp', 'connected', 'eigrp', 'isis', 'maximum-prefix', 'nd', 'ospf', 'static', 'rip'] — KEY-TARGET (IV-only)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/instance-container/instance-list/service/ipv6/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/ipv4/source-locator/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/ipv4/source-locator/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/ipv4/source-locator/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/ipv6/source-locator/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/ipv6/source-locator/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/ipv6/source-locator/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv4-interface-new/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv4-interface-new/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv4-interface-new/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv6-interface-new/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv6-interface-new/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-down/IPv6-interface-new/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/router/lisp/locator-set/IPv4-interface/priority-and-weight/weight` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — plain (IV + SR/TE)
- `/native/router/lisp/locator-set/IPv6-interface/priority-and-weight/weight` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — plain (IV + SR/TE)
- `/native/router/lisp/map-server/rloc/members/modify-discovered/operator` — enumeration {add, override} — enumeration, bad ['bogus-value'], valids ['add', 'override'] — plain (IV + SR/TE)
- `/native/router/lisp/remote-locator-set/ipv4-address/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/lisp/remote-locator-set/ipv6-address/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/lisp/remote-locator-set/ipv6-address/weight` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/database-mapping/limit/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-0/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-6/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-7/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-pwd/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ethernet/itr/nmr-ttl` — uint16 range 1..900 — range, bads [0, 901], valids [1, 900, 450, 2, 899] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/map-cache-limit/warning-threshold` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/solicit-map-request/max-per-entry` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ethernet/solicit-map-request/suppression-time` — uint16 range 1..600 — range, bads [0, 601], valids [1, 600, 300, 2, 599] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/database-mapping/limit/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/distance/away` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/distance/destinations-summary` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/distance/dyn-eid` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/distance/publications` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/distance/site-registrations` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-0/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-6/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-7/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-pwd/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/use-petr-config/use-petr/priority/priority-value` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv4/use-petr-config/use-petr/priority/weight` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/database-mapping/limit/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/alt` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/away` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/destinations-summary` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/dyn-eid` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/publications` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/distance/site-registrations` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-0/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-6/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-7/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038 — range, bads [0, 4294967039], valids [1, 4294967038, 2147483519, 2, 4294967037] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-pwd/hash-function` — enumeration {sha1, sha2} — enumeration, bad ['bogus-value'], valids ['sha1', 'sha2'] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/map-cache-limit/max-map-cache-entries` — uint32 range 0..100000 — range, bads [-1, 100001], valids [0, 100000, 50000, 1, 99999] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/map-cache-limit/warning-threshold` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/map-cache-persistent/interval` — uint16 range 1..1440 — range, bads [0, 1441], valids [1, 1440, 720, 2, 1439] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/registration-history/limit` — uint32 range 0..1000000 — range, bads [-1, 1000001], valids [0, 1000000, 500000, 1, 999999] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/site-registration/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/site-registration/warning-threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/solicit-map-request/max-per-entry` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/solicit-map-request/suppression-time` — uint16 range 1..600 — range, bads [0, 601], valids [1, 600, 300, 2, 599] — plain (IV + SR/TE)
- `/native/router/lisp/service/ipv6/use-petr-config/use-petr/priority/priority-value` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/router/lisp/service/ipv6/use-petr-config/use-petr/priority/weight` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — choice/case in chain (IV-only)
- `/native/router/lisp/site/allow-locator-default-etr/address-family` — enumeration {ipv4, ipv6} — enumeration, bad ['bogus-value'], valids ['ipv4', 'ipv6'] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/allow-locator-default-etr/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/allow-locator-service-etr/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/default/allow-locator-default-etr/instance-id` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/eid-prefix/inst-id-any-mac/instance-id-cfg/id` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/eid-prefix/instance-id-cfg/id` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/eid-prefix/instance-id-cfg/route-tag-options/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/site/eid-prefix/prefixes/route-tag-options/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/site/eid-record/inst-id-any-mac/instance-id-cfg/id` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/eid-record/instance-id-cfg/id` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — KEY-TARGET (IV-only)
- `/native/router/lisp/site/eid-record/instance-id-cfg/route-tag-options/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/lisp/site/eid-record/prefixes/route-tag-options/route-tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
NO-GO classes: none — every probed class arbitrated as intended.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v53 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names / key dummies**: train states use key-dummy context
  name S-CORE, RLOC address 10.2.2.2, instance-list key
  instance-id 100 (train material, in the v24/v45 train spirit).
  Holdout states use NEW, disjoint context: name S-RES53,
  address 10.97.0.2, instance-id 5300 — the strings "RES53" and
  "10.97." never appear in any train/dev record (the generator
  asserts this on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v53.py`: range holdout bad = lower bound − 2,
  enumeration holdout bad = "not-a-real-value"; holdout valids
  are picked from in-range values outside the train valid set
  where the range admits one). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v53 = IV + SR/TE on the reserved names/ids/values
  only, split field `held_out_v53`, verified zero prompt
  overlap against every v1–v52 train/dev file, holdout-v3–v52,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v53** — IV (1 bad + 1 valid per class, all 181
   classes) + SR/TE (1 scenario per eligible class) from
   reserved material (§2).
2. **IV LISP unprobed** — the §1 classes, each with matched
   valid controls over the train domains, two rounds (round B
   bads carry a top-level domain-id companion so prompts stay
   distinct, the v45 pattern).
3. **SR/TE LISP unprobed** — paired state_reconstruction /
   typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset
   scenarios over the 77 §1 plain classes (op rotation by class
   index, 4 variants per class, the v52 pattern); the 104
   key-target / choice-case classes are IV-only here.
4. **Finalize** — additions assembly, manifest_v53_addendum
   with strict coverage before/after, BUILD_V53_LOG completion,
   git freeze check on v1–v52 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V53_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v53

RS profiles over the v53 range classes (v54, the v45→v46
pattern), then cross-family compositions or new arbitrable
ground. Training stays held until Avinash says run it; $0 spend.
