# Corpus v67 plan — DEPTH tranche 65 (IV + SR/TE, segment-routing tree)

Status: written 2026-12-04 BEFORE any v67 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the
`/native/segment-routing/` tree (Cisco-IOS-XE-segment-routing:
global/traffic-eng/on-demand segments), which has PM breadth only
(v5/v6) and never IV/SR/TE/RS depth. It is one of the remaining
frontiers named in the v61 plan §1 probe and the v65 plan §5
(76 GO of 77 probed there; reproduced exactly by the fresh probe in
§1 below). RS profiles over this ground are deferred to v68 (the
v61→v62 / v63→v64 / v65→v66 pattern). No Codex gate. Corpus
v1–v66 files are FROZEN. All v67 work lands as new files:
`gen_corpus_v67.py`, `corpus/parts_v67/`, `corpus/instances_v67/`,
`corpus/train_v67_additions.jsonl`, `corpus/dev_v67_additions.jsonl`,
`corpus/holdout_v67.jsonl`, `corpus/BUILD_V67_LOG.md`,
`corpus/manifest_v67_addendum.json`, `verify_v67_holdout.py`,
`verify_v67_iv.py`, `verify_v67_srte.py` (+ `verify_v67_common.py`).

Method is v65's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). The
Cisco-IOS-XE-segment-routing module IS in the scoped library, so
arbitration is possible in principle. States are built by a generic
chain-driven builder (the v49/v53/v57/v59/v61/v63/v65 pattern: each
class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v67_*.py`). PV is skipped
(NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**103,330 train**, dev (incl. base) 4,537, holdouts total 10,345
(holdout_v* sum 10,095 + held_out_v3 250). Coverage after v66
(strict, v3_coverage.py): **75,072 raw / 39,736 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,072 = 97.4%
of the goal). This is a DEPTH tranche over leaves already
PM-evidenced (the segment-routing tree was PM-covered in v5/v6),
so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under
`/native/segment-routing/` (transparent form) with a range or
enumeration type, no must/when, no union — the
v53/v55/v57/v59/v61/v63/v65 §1 filter: **77 candidates** measured.
No candidate was excluded before probing (no multi-interval /
undefined range was present in this tree). All **77 candidates**
were probed with `gen_corpus_v4.validate4` (yangson, scoped
library, unmodified): 505 instances in total (per class: both
range-boundary bads or the enumeration bad, plus valid values,
across the train context), states built by the chain-driven
builder with train-context key dummies (list name EXP67A).
**76 classes arbitrated exactly as intended** (every bad rejected
with an error citing the target leaf node, every good accepted);
**1 NO-GO**, excluded at plan time (the NO_GO set in
`gen_corpus_v67.py`): `/native/segment-routing/traffic-eng/interface/metric`
(0 of its 7 probe cases kept — its valid states were rejected by
the minimal chain state; the v55/v61/v63/v65 NO-GO pattern). No
class was relabelled and no state was enriched to rescue a class —
the v53/v55/v61/v63/v65 discipline. The counts reproduce the v61
plan §1 segment-routing probe (76 GO / 1 NO-GO of 77, 25 plain)
exactly.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in some classes; a choice/case node appears in the chain of
further classes — those **51 classes are IV-only** here, disclosed,
not padded. The remaining **25 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible.

GO classes (all under `/native/segment-routing`; type from pyang
wide facts, leaf must/when-free in every case; "plain" = IV +
SR/TE eligible):

- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — KEY-TARGET (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/global-block/range-start` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/mpls/local-block/range-start` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/flex-algo-number` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — KEY-TARGET (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range` — uint32 range 1..1048575 — range, bads [0, 1048576], valids [1, 1048575, 524288, 2, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range-start` — uint32 range 0..1048575 — range, bads [-1, 1048576], valids [0, 1048575, 524287, 1, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/srv6/encapsulation/hop-limit/count` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/segment-routing/srv6/encapsulation/mtu/value` — uint32 range 1280..9960 — range, bads [1279, 9961], valids [1280, 9960, 5620, 1281, 9959] — plain (IV + SR/TE)
- `/native/segment-routing/srv6/explicit-sids/sid/behavior/behavior-type` — enumeration {end-dt4, end-dt46, end-dt6, end-x-usid-psp-usd} — enum, bads ['bogus-value'], valids ['end-dt4', 'end-dt46', 'end-dt6', 'end-x-usid-psp-usd'] — plain (IV + SR/TE)
- `/native/segment-routing/srv6/locators/locator/algorithm` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — plain (IV + SR/TE)
- `/native/segment-routing/srv6/sid/holdtime` — uint32 range 0..60 — range, bads [-1, 61], valids [0, 60, 30, 1, 59] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/affinity-map/name/bit-position` — uint8 range 0..31 — range, bads [-1, 32], valids [0, 31, 15, 1, 30] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/disjointness/type` — enumeration {link, node, srlg} — enum, bads ['bogus-value'], valids ['link', 'node', 'srlg'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/association-group/identifier` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/bandwidth` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/algorithm` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/dataplane` — enumeration {mpls, srv6} — enum, bads ['bogus-value'], valids ['mpls', 'srv6'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/constraints/segments/type` — enumeration {protected, unprotected} — enum, bads ['bogus-value'], valids ['protected', 'unprotected'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/absolute` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/relative` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/sid-limit` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/type` — enumeration {igp, te, delay} — enum, bads ['bogus-value'], valids ['igp', 'te', 'delay'] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/explicit/segment-list/weight` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/forward-class-value` — uint32 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/color-option` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/preference` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/color` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/on-demand/performance-measurement/delay-measurement-config/reverse-path/label` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/pcc/pce/pce-ipv4-list/preference` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/pcc/pce/pce-ipv6-list/preference` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/pcc/profile/id` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/pcc/profile/performance-measurement/delay-measurement/reverse-path/label` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/autoroute/metric/constant` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/autoroute/metric/relative` — int32 range -10..10 — range, bads [-11, 11], valids [-10, 10, 0, -9, 9] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/binding-sid/mpls` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/association-group/disjointness/type` — enumeration {link, node, srlg} — enum, bads ['bogus-value'], valids ['link', 'node', 'srlg'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/association-group/identifier` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/bandwidth` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/segments/algorithm` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/segments/dataplane` — enumeration {mpls, srv6} — enum, bads ['bogus-value'], valids ['mpls', 'srv6'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/constraints/segments/type` — enumeration {protected, unprotected} — enum, bads ['bogus-value'], valids ['protected', 'unprotected'] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/margin/absolute` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/margin/relative` — uint8 range 0..100 — range, bads [-1, 101], valids [0, 100, 50, 1, 99] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/sid-limit` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/type` — enumeration {igp, te, delay} — enum, bads ['bogus-value'], valids ['igp', 'te', 'delay'] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/explicit/segment-list/weight` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/per-flow/forward-class/value/forward-class-value` — uint32 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/per-flow/forward-class/value/color-option` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/preference` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/policy/color-endpoint/color` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/policy/performance-measurement/delay-measurement-config/reverse-path/label` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/segment-routing/traffic-eng/segment-list/index/index` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — KEY-TARGET (IV-only)
- `/native/segment-routing/traffic-eng/segment-list/index/mpls/label` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — choice/case in chain (IV-only)
- `/native/segment-routing/traffic-eng/segment-list/index/mpls/prefix/algorithm` — enumeration {0, 1} — enum, bads ['bogus-value'], valids ['0', '1'] — choice/case in chain (IV-only)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP67A / EXP67B / EXP67C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v67 is generated BEFORE any train part, from
NEW reservation material only: name HOLD67SR, pid 6700, ip
10.99.0.1, plus the disjoint holdout value pools of the v61
`_values_for` pattern (range classes: bad a−2, valids drawn from
the reserved interior points; enumeration classes: bad
"not-a-real-value", first member as valid). For the GO classes
whose states carry no distinguishing context dummy (no list
ancestor, or list keys with context-invariant dummies),
disjointness rests on the disjoint value pools plus the
zero-prompt-overlap gate (gated in-generator: any holdout prompt
colliding with a prior file aborts the build; independently
verified). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v67 reservations are fresh v67 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v67** — IV + SR/TE from the §2 reservations only,
   split `held_out_v67`, zero prompt overlap against every
   v1–v66 file, gated in-generator.
2. **IV segment-routing** — the §1 classes, each with matched
   train-context cases (range: both boundary bads + valids split
   across two contexts; enumeration: bad + all members).
3. **SR/TE segment-routing** — paired state_reconstruction /
   typed_edit over the 25 eligible classes, op rotation
   set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v67_addendum with
   strict coverage before/after, BUILD_V67_LOG completion, git
   freeze check on v1–v66 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V67_LOG.md entry →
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

## 5. After v67

With v67 the segment-routing tree has IV/SR/TE depth over all 76
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v67 range classes (v68, the v65→v66 pattern), then the other
probed subtrees (§1 of v61: cts 32 GO, object-group 43 GO),
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as
he stated it).
