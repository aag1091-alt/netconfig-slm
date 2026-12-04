# Corpus v61 plan — DEPTH tranche 59 (IV + SR/TE, parameter-map tree)

Status: written 2026-12-04 BEFORE any v61 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes new
arbitrable ground: the `/native/parameter-map` tree (Cisco-IOS-XE-
policy parameter maps: inspect / inspect-global / inspect-vrf /
inspect-zone / webauth / cws-tunnel / subscriber / umbrella), which
has PM breadth only (v5/v6) and never IV/SR/TE/RS depth. RS profiles
over this ground are deferred to v62 (the v59→v60 pattern). No
Codex gate. Corpus v1–v60 files are FROZEN. All v61 work lands as
new files: `gen_corpus_v61.py`, `corpus/parts_v61/`,
`corpus/instances_v61/`, `corpus/train_v61_additions.jsonl`,
`corpus/dev_v61_additions.jsonl`, `corpus/holdout_v61.jsonl`,
`corpus/BUILD_V61_LOG.md`, `corpus/manifest_v61_addendum.json`,
`verify_v61_holdout.py`, `verify_v61_iv.py`, `verify_v61_srte.py`
(+ `verify_v61_common.py`).

Method is v59's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). The Cisco-IOS-XE-policy
module (which defines the parameter-map tree) IS in the scoped
library, so arbitration is possible in principle. States are built
by a generic chain-driven builder (the v49/v53/v57/v59 pattern:
each class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v61_*.py`). PV is skipped
(NO_RENDERER).

Subtree choice: `/native/parameter-map` — 101 candidates under the
§1 filter, 88 GO (76 SR/TE-eligible), the highest plain-class yield
of the six subtrees probed pre-generation (§1). Alternatives probed
in the same session and left as named future frontiers (GO counts
of candidates): `/native/l2vpn/` 120/136, `/native/mpls/` 106/114,
`/native/segment-routing/` 76/77 (only 25 plain), `/native/cts/`
32/42, `/native/object-group/` 43/43 (only 1 plain — 42 of its 43
GO classes are enumerations, so it offers almost no SR/TE or RS
ground). The parameter-map lists (inspect / inspect-vrf /
inspect-zone / webauth, and subscriber's attribute-to-service) are
name-keyed, so context dummies are names via the generic
`_dummy_for`/`_key_dummies` logic; 35 of the 88 GO classes have no
list ancestor at all, so their states carry no context dummy —
holdout disjointness for them rests on the disjoint value pools
plus the zero-prompt-overlap gate (§2, the v59 file-export
precedent).

Baseline (verified 2026-12-04 by line count): corpus total
**98,860 train**, dev (incl. base) 4,290, holdouts total 8,947.
Coverage after v60 (strict, v3_coverage.py): **75,056 raw /
39,720 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,056 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the parameter-map tree was PM-covered
in v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under
`/native/parameter-map/` (transparent form) with a range or
enumeration type, no must/when, no union — the v53/v55/v57/v59 §1
filter: **101 candidates** measured. Probed with
`gen_corpus.run_validator` (yangson, scoped library, unmodified)
as part of a 1,894-instance probe over 513 candidates in six
subtrees (per class: both range-boundary bads or the enumeration
bad, plus two valid values), states built
by the chain-driven builder with train-context key dummies (list
name EXP61A). **88 classes arbitrated exactly as intended** (every
bad rejected with an error citing the target leaf node, every good
accepted); **13 NO-GO**, excluded at plan time (the NO_GO set in
`gen_corpus_v61.py`): the ten inspect-global /
inspect-global-deprecate `aggressive-aging/high|low` leaves (valid
states rejected — sibling must/when cross-constraints the minimal
chain state does not satisfy, the v55 NO-GO pattern) and the three
`/native/parameter-map/type/umbrella/global/*` leaves (orgid,
secret/encryption, udp-timeout — valid states rejected with
RawMemberError: Cisco-IOS-XE-umbrella is absent from the scoped
library, the B1 situation). No class was relabelled and no state
was enriched to rescue a class — the v53/v55 discipline.

The same probe session also arbitrated five further subtrees
(1,894 instances over 513 candidates in total): l2vpn 120 GO /
16 NO-GO, mpls 106/8, segment-routing 76/1, object-group 43/0,
cts 32/10 — all left unbuilt as future frontiers (§5).

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 2 classes; a choice/case node appears in the chain of 10
further classes — those **12 classes are IV-only** here, disclosed,
not padded. The remaining **76 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible.

GO classes (all under `/native/parameter-map`; type from pyang
wide facts, leaf must/when-free in every case; "plain" = IV +
SR/TE eligible):

- `/native/parameter-map/type/cws-tunnel/global/whitelist/download/interval` — uint16 range 5..10080 — range, bads [4, 10081], valids [5, 10080, 5042, 6, 10079] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/log/flow-export/template/timeout-rate` — uint32 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/icmp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/tcp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/udp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/high-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/low-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/icmp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/tcp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/udp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/tcp/syn-flood/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/packet` — uint8 range 25..100 — range, bads [24, 101], valids [25, 100, 62, 26, 99] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/session/total` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/tcp/syn-flood/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global/aggressive-aging/high-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global/aggressive-aging/low-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — choice/case in chain (IV-only)
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global/max-incomplete/icmp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global/max-incomplete/tcp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global/max-incomplete/udp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-global/tcp/syn-flood/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/max-incomplete/icmp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/max-incomplete/tcp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/max-incomplete/udp` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/session/total` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-vrf/tcp/syn-flood/limit` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/max-destination` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/tcp/syn-flood/rate/per-destination` — uint32 range 1..1000000000 — range, bads [0, 1000000001], valids [1, 1000000000, 500000000, 2, 999999999] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/average-threshold` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/average-time-frame` — uint16 range 600..3600 — range, bads [599, 3601], valids [600, 3600, 2100, 601, 3599] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/burst-threshold` — uint32 range 1..1000000000 — range, bads [0, 1000000001], valids [1, 1000000000, 500000000, 2, 999999999] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/average-threshold` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/average-time-frame` — uint16 range 600..3600 — range, bads [599, 3601], valids [600, 3600, 2100, 601, 3599] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/burst-threshold` — uint32 range 1..1000000000 — range, bads [0, 1000000001], valids [1, 1000000000, 500000000, 2, 999999999] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/average-threshold` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/average-time-frame` — uint16 range 600..3600 — range, bads [599, 3601], valids [600, 3600, 2100, 601, 3599] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/burst-threshold` — uint32 range 1..1000000000 — range, bads [0, 1000000001], valids [1, 1000000000, 500000000, 2, 999999999] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/dns-timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/icmp/idle-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/icmp/idle-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/max-incomplete/high` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/max-incomplete/low` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/one-minute/high` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/one-minute/low` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/maximum` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/packet` — uint8 range 25..100 — range, bads [24, 101], valids [25, 100, 62, 26, 99] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/rate/high/time` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/rate/high/value` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/rate/low/time` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/sessions/rate/low/value` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/finwait-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/finwait-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/idle-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/idle-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/max-incomplete/host/block-time` — uint16 range 0..35791 — range, bads [-1, 35792], valids [0, 35791, 17895, 1, 35790] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/max-incomplete/host/value` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/synwait-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/tcp/synwait-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/udp/half-open/idle-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/udp/half-open/idle-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/udp/idle-time/ageout-time` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/inspect/udp/idle-time/timeout` — uint32 range 1..2147483 — range, bads [0, 2147484], valids [1, 2147483, 1073742, 2, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/apply-template/num` — uint8 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — KEY-TARGET (IV-only)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/map/device-type/filter-type` — enumeration {eq, not-eq, regex} — enum, bads ['bogus-value'], valids ['eq', 'not-eq', 'regex'] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/map/mac-address/filter-type` — enumeration {eq, not-eq} — enum, bads ['bogus-value'], valids ['eq', 'not-eq'] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/map/oui/filter-type` — enumeration {eq, not-eq} — enum, bads ['bogus-value'], valids ['eq', 'not-eq'] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/map/user-role/filter-type` — enumeration {regex, eq, not-eq} — enum, bads ['bogus-value'], valids ['regex', 'eq', 'not-eq'] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/map/username/filter-type` — enumeration {regex, eq, not-eq} — enum, bads ['bogus-value'], valids ['regex', 'eq', 'not-eq'] — plain (IV + SR/TE)
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/number` — uint8 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — KEY-TARGET (IV-only)
- `/native/parameter-map/type/webauth-global/webauth/global/http/port` — uint16 range 81..65535 — range, bads [80, 65536], valids [81, 65535, 32808, 82, 65534] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth-global/webauth/global/max-http-conns` — uint8 range 1..200 — range, bads [0, 201], valids [1, 200, 100, 2, 199] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth-global/webauth/global/sleeping-client/timeout` — uint32 range 10..43200 — range, bads [9, 43201], valids [10, 43200, 21605, 11, 43199] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth-global/webauth/global/timeout/fin-wait/msec` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth-global/webauth/global/timeout/init-state/sec` — uint32 range 60..3932100 — range, bads [59, 3932101], valids [60, 3932100, 1966080, 61, 3932099] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth-global/webauth/global/watch-list/dynamic-expiry-timeout` — uint32 range 0..2147483 — range, bads [-1, 2147484], valids [0, 2147483, 1073741, 1, 2147482] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth/max-http-conns` — uint8 range 1..200 — range, bads [0, 201], valids [1, 200, 100, 2, 199] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth/sleeping-client/timeout` — uint16 range 10..43200 — range, bads [9, 43201], valids [10, 43200, 21605, 11, 43199] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth/timeout/fin-wait/msec` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/parameter-map/type/webauth/timeout/init-state/sec` — uint32 range 60..3932100 — range, bads [59, 3932101], valids [60, 3932100, 1966080, 61, 3932099] — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts are NAMES (the parameter-map lists are
name-keyed): train names EXP61A / EXP61B / EXP61C, process-id
dummy 1–3, ip 10.2.2.2 / 10.2.2.3. Holdout-v61 is generated BEFORE
any train part, from NEW reservation material only: name
HOLD61MAP, pid 6100, ip 10.98.0.1, plus the disjoint holdout value
pools of the v59 `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). The 53
GO classes whose chain contains a list all contain a name-keyed
list (inspect / inspect-vrf / inspect-zone / webauth /
attribute-to-service), so every such holdout state carries the
HOLD61MAP name. The 35 GO classes with no list ancestor carry no
context dummy in either split — for those, and only those,
disjointness rests on the disjoint value pools plus the
zero-prompt-overlap gate (gated in-generator: any holdout prompt
colliding with a prior file aborts the build; independently
verified). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v61 reservations are fresh v61 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v61** — IV + SR/TE from the §2 reservations only,
   split `held_out_v61`, zero prompt overlap against every
   v1–v60 file, gated in-generator.
2. **IV parameter-map** — the §1 classes, each with matched
   train-context cases (range: both boundary bads + valids split
   across two contexts; enumeration: bad + all members).
3. **SR/TE parameter-map** — paired state_reconstruction /
   typed_edit over the 76 eligible classes, op rotation
   set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v61_addendum with
   strict coverage before/after, BUILD_V61_LOG completion, git
   freeze check on v1–v60 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V61_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and (newly probed here) Cisco-IOS-XE-umbrella.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v61

With v61 the parameter-map tree has IV/SR/TE depth over all 88
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v61 range classes (v62, the v59→v60 pattern), then the other
probed subtrees (§1: l2vpn, mpls, segment-routing, cts,
object-group) or cross-family compositions. Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it).
