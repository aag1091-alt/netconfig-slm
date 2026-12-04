# Corpus v65 plan — DEPTH tranche 63 (IV + SR/TE, mpls tree)

Status: written 2026-12-04 BEFORE any v65 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the
`/native/mpls/` tree (Cisco-IOS-XE-mpls: LDP, MLDP, traffic-eng,
label ranges, cos-map), which has PM breadth only (v5/v6) and never
IV/SR/TE/RS depth. It is the largest remaining future frontier named
in the v61 plan §1 probe and the v64 plan §5 (106 GO of 114 probed
there; reproduced exactly by the fresh probe in §1 below). RS
profiles over this ground are deferred to v66 (the v61→v62 /
v63→v64 pattern). No Codex gate. Corpus v1–v64 files are FROZEN.
All v65 work lands as new files: `gen_corpus_v65.py`,
`corpus/parts_v65/`, `corpus/instances_v65/`,
`corpus/train_v65_additions.jsonl`, `corpus/dev_v65_additions.jsonl`,
`corpus/holdout_v65.jsonl`, `corpus/BUILD_V65_LOG.md`,
`corpus/manifest_v65_addendum.json`, `verify_v65_holdout.py`,
`verify_v65_iv.py`, `verify_v65_srte.py` (+ `verify_v65_common.py`).

Method is v63's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). The Cisco-IOS-XE-mpls
module IS in the scoped library, so arbitration is possible in
principle. States are built by a generic chain-driven builder
(the v49/v53/v57/v59/v61/v63 pattern: each class carries its pyang
schema chain — containers/lists/keys, choice and case nodes elided
in instance JSON exactly as yangson expects — and states are built
by walking the chain, qualifying each node's JSON key iff its
defining module differs from its parent's). Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v65_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**101,784 train**, dev (incl. base) 4,458, holdouts total 9,867.
Coverage after v64 (strict, v3_coverage.py): **75,067 raw /
39,731 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,067 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the mpls tree was PM-covered in
v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/mpls/`
(transparent form) with a range or enumeration type, no must/when,
no union — the v53/v55/v57/v59/v61/v63 §1 filter: **116 candidates**
measured (93+13 range/enumeration among the GO set below).
Two candidates were excluded BEFORE probing:
`/native/mpls/ldp/enable2/neighbor/neighbor-content/password/enctype`
and `/native/mpls/ldp/enable2/neighbor/vrf/vrf/neighbor-content/password/enctype`
(uint8 range `0..None | 6..None | 7..None` — multi-interval ranges
whose value derivation is undefined in the established method;
disclosed, not padded). The remaining **114 candidates** were
probed with `gen_corpus_v4.validate4` (yangson, scoped library,
unmodified): 959 instances in total (per class: both
range-boundary bads or the enumeration bad, plus valid values,
across the two train contexts), states built by the chain-driven
builder with train-context key dummies (list name EXP65A).
**106 classes arbitrated exactly as intended** (every bad
rejected with an error citing the target leaf node, every good
accepted); **8 NO-GO**, excluded at plan time (the NO_GO set in
`gen_corpus_v65.py`). All 8 NO-GO classes kept 0 of their probe
cases — their VALID states were rejected by the minimal chain
state (the mldp subtree classes — fec/fecid, filter/fecid, limit,
make-before-break/delay, static p2mp/mp2mp lsp_instances — plus
`/native/mpls/cos-map`, whose chain state cites a sibling `nat`
member error, and one traffic-eng hold-priority leaf; the
v55/v61/v63 NO-GO pattern). No class was relabelled and no state
was enriched to rescue a class — the v53/v55/v61/v63 discipline.
The counts reproduce the v61 plan §1 mpls probe (106 GO / 8 NO-GO
of 114) exactly.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 6 classes; a choice/case node appears in the chain of 26
further classes — those **32 classes are IV-only** here, disclosed,
not padded. The remaining **74 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible.

GO classes (all under `/native/mpls`; type from pyang wide
facts, leaf must/when-free in every case; "plain" = IV + SR/TE
eligible):

- `/native/mpls/discovery/vpn/interval` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/mpls/export/interval` — uint16 range 0..10080 — range, bads [-1, 10081], valids [0, 10080, 5040, 1, 10079] — plain (IV + SR/TE)
- `/native/mpls/ip/ttl-expiration/pop` — uint8 range 1..6 — range, bads [0, 7], valids [1, 6, 3, 2, 5] — plain (IV + SR/TE)
- `/native/mpls/label/protocol` — enumeration {ldp, tdp} — enum, bads ['bogus-value'], valids ['ldp', 'tdp'] — plain (IV + SR/TE)
- `/native/mpls/label/range/min` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/mpls/label/range/static/min` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/advertise-labels/vrf/vrf/interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/atm/control-mode` — enumeration {independent, ordered} — enum, bads ['bogus-value'], valids ['independent', 'ordered'] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/backoff/initial` — uint32 range 5..2147483 — range, bads [4, 2147484], valids [5, 2147483, 1073744, 6, 2147482] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/discovery/hello/holdtime` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/discovery/hello/interval` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/discovery/targeted-hello/holdtime` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/discovery/targeted-hello/interval` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/graceful-restart/timers/forwarding-holding` — uint16 range 30..600 — range, bads [29, 601], valids [30, 600, 315, 31, 599] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/graceful-restart/timers/max-recovery` — uint16 range 15..600 — range, bads [14, 601], valids [15, 600, 307, 16, 599] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/graceful-restart/timers/neighbor-liveness` — uint16 range 5..600 — range, bads [4, 601], valids [5, 600, 302, 6, 599] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/holdtime` — uint32 range 15..2147483 — range, bads [14, 2147484], valids [15, 2147483, 1073749, 16, 2147482] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/igp/sync/holddown` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/logging/password/configuration/rate-limit` — uint8 range 1..60 — range, bads [0, 61], valids [1, 60, 30, 2, 59] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/logging/password/rollover/rate-limit` — uint8 range 1..60 — range, bads [0, 61], valids [1, 60, 30, 2, 59] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/maxhops` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/neighbor/neighbor-content/targeted/protocol` — enumeration {ldp, tdp} — enum, bads ['bogus-value'], valids ['ldp', 'tdp'] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/neighbor/vrf/vrf/neighbor-content/targeted/protocol` — enumeration {ldp, tdp} — enum, bads ['bogus-value'], valids ['ldp', 'tdp'] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/password/fallback/encryption-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/password/option/seq-num/for/LINE/encryption-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/password/option/seq-num/seq-num` — uint16 range 1..32767 — range, bads [0, 32768], valids [1, 32767, 16384, 2, 32766] — KEY-TARGET (IV-only)
- `/native/mpls/ldp/enable2/password/rollover/duration` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/router-id/interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/router-id/interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/router-id/interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/router-id/vrf/interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/router-id/vrf/interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/router-id/vrf/interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/ldp/enable2/vrf/vrf/password/fallback/encryption-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/vrf/vrf/password/option/seq-num/for/LINE/encryption-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/ldp/enable2/vrf/vrf/password/option/seq-num/seq-num` — uint16 range 1..32767 — range, bads [0, 32768], valids [1, 32767, 16384, 2, 32766] — KEY-TARGET (IV-only)
- `/native/mpls/ldp/enable2/vrf/vrf/password/rollover/duration` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/ldp/session/protection/duration/holdup-time` — uint32 range 30..2147483 — range, bads [29, 2147484], valids [30, 2147483, 1073756, 31, 2147482] — choice/case in chain (IV-only)
- `/native/mpls/ldp/session/protection/for/duration/holdup-time` — uint32 range 30..2147483 — range, bads [29, 2147484], valids [30, 2147483, 1073756, 31, 2147482] — choice/case in chain (IV-only)
- `/native/mpls/ldp/session/protection/vrf/vrf/duration/holdup-time` — uint32 range 30..2147483 — range, bads [29, 2147484], valids [30, 2147483, 1073756, 31, 2147482] — choice/case in chain (IV-only)
- `/native/mpls/ldp/session/protection/vrf/vrf/for/duration/holdup-time` — uint32 range 30..2147483 — range, bads [29, 2147484], valids [30, 2147483, 1073756, 31, 2147482] — choice/case in chain (IV-only)
- `/native/mpls/oam/echo/jitter` — uint32 range 1..2147483647 — range, bads [0, 2147483648], valids [1, 2147483647, 1073741824, 2, 2147483646] — plain (IV + SR/TE)
- `/native/mpls/oam/echo/revision` — enumeration {3, 4} — enum, bads ['bogus-value'], valids ['3', '4'] — plain (IV + SR/TE)
- `/native/mpls/prefix-map/access-list` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/mpls/prefix-map/cos-map` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/mpls/prefix-map/nr` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-bw/timers/frequency` — uint32 range 1..604800 — range, bads [0, 604801], valids [1, 604800, 302400, 2, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/backup/config/unnumbered-interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/backup/srlg/exclude` — enumeration {force, preferred} — enum, bads ['bogus-value'], valids ['force', 'preferred'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/duration` — uint32 range 0..604800 — range, bads [-1, 604801], valids [0, 604800, 302400, 1, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/backup/timers/removal/unused/interval` — uint32 range 0..604800 — range, bads [-1, 604801], valids [0, 604800, 302400, 1, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/backup/tunnel-num/min-max/min` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/mesh/tunnel-num/min-max/min` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/p2p/config/unnumbered-interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/p2p/tunnel-num/min-max/min` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/primary/config/unnumbered-interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/auto-tunnel/primary/timers/removal/rerouted` — uint32 range 30..604800 — range, bads [29, 604801], valids [30, 604800, 302415, 31, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/auto-tunnel/primary/tunnel-num/min-max/min` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/ds-te/bc-model` — enumeration {mam} — enum, bads ['bogus-value'], valids ['mam'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/ds-te/mode` — enumeration {ietf, migration} — enum, bads ['bogus-value'], valids ['ietf', 'migration'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/priority` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/ds-te/te-classes/te-class/class-type/type` — uint8 range 0..1 — range, bads [-1, 2], valids [0, 1] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/ds-te/te-classes/te-class/te-idx` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — KEY-TARGET (IV-only)
- `/native/mpls/traffic-eng/fast-reroute/timers/promotion` — uint32 range 0..604800 — range, bads [-1, 604801], valids [0, 604800, 302400, 1, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/link-management/timers/bandwidth-hold` — uint16 range 1..300 — range, bads [0, 301], valids [1, 300, 150, 2, 299] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/link-management/timers/periodic-flooding` — uint16 range 0..3600 — range, bads [-1, 3601], valids [0, 3600, 1800, 1, 3599] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/adjustment-threshold` — uint8 range 1..99 — range, bads [0, 100], valids [1, 99, 50, 2, 98] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/frequency` — uint32 range 300..604800 — range, bads [299, 604801], valids [300, 604800, 302550, 301, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/max-bw` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/min-bw` — uint32 range 0..4294967294 — range, bads [-1, 4294967295], valids [0, 4294967294, 2147483647, 1, 4294967293] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/limit` — uint8 range 1..10 — range, bads [0, 11], valids [1, 10, 5, 2, 9] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/auto-bw/overflow-limit/overflow-threshold` — uint8 range 1..99 — range, bads [0, 100], valids [1, 99, 50, 2, 98] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bandwidth/bw` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bandwidth/sub-pool` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/bfd-reverse-path/binding-label` — uint32 range 16..1048575 — range, bads [15, 1048576], valids [16, 1048575, 524295, 17, 1048574] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/path-selection/invalidation/value` — int32 range 0..60000 — range, bads [-1, 60001], valids [0, 60000, 30000, 1, 59999] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/path-selection/metric` — enumeration {igp, te} — enum, bads ['bogus-value'], valids ['igp', 'te'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/path-selection/segment-routing/adjacency` — enumeration {protected, unprotected} — enum, bads ['bogus-value'], valids ['protected', 'unprotected'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/pce/disjoint-path/group-id` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/pce/disjoint-path/type` — enumeration {link, node, srlg} — enum, bads ['bogus-value'], valids ['link', 'node', 'srlg'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/lsp/attributes/mpls-te-mode-config-lsp-attr/priority/setup-priority` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/path-option/list/identifier/path-option/explicit/identifier/pnum` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/path-option/list/identifier/path-option/po-num` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/mpls/traffic-eng/path-option/list/identifier/pol-num` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/mpls/traffic-eng/path-option/list/name/path-option/explicit/identifier/pnum` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/path-option/list/name/path-option/po-num` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/mpls/traffic-eng/path-selection/invalidation/value` — int32 range 0..60000 — range, bads [-1, 60001], valids [0, 60000, 30000, 1, 59999] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/path-selection/metric` — enumeration {igp, te} — enum, bads ['bogus-value'], valids ['igp', 'te'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/path-selection/tiebreaker` — enumeration {max-fill, min-fill, random} -> enumeration {max-fill, min-fill, random} — enum, bads ['bogus-value'], valids ['max-fill', 'min-fill', 'random'] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/pcc/peer/ipv4/precedence` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/reoptimize/timers/delay/after-frr` — uint8 range 0..120 — range, bads [-1, 121], valids [0, 120, 60, 1, 119] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/reoptimize/timers/delay/cleanup` — uint8 range 0..60 — range, bads [-1, 61], valids [0, 60, 30, 1, 59] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/reoptimize/timers/delay/installation` — uint16 range 0..3600 — range, bads [-1, 3601], valids [0, 3600, 1800, 1, 3599] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/reoptimize/timers/frequency` — uint32 range 0..604800 — range, bads [-1, 604801], valids [0, 604800, 302400, 1, 604799] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/topology/holddown/sigerr` — uint16 range 0..300 — range, bads [-1, 301], valids [0, 300, 150, 1, 299] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/trace/buffer-size/error` — uint16 range 1..500 — range, bads [0, 501], valids [1, 500, 250, 2, 499] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/trace/buffer-size/event` — uint16 range 1..2500 — range, bads [0, 2501], valids [1, 2500, 1250, 2, 2499] — plain (IV + SR/TE)
- `/native/mpls/traffic-eng/trace/buffer-size/warning` — uint8 range 1..250 — range, bads [0, 251], valids [1, 250, 125, 2, 249] — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP65A / EXP65B / EXP65C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v65 is generated BEFORE any train part, from
NEW reservation material only: name HOLD65VPN, pid 6500, ip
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
holdout-v65 reservations are fresh v65 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v65** — IV + SR/TE from the §2 reservations only,
   split `held_out_v65`, zero prompt overlap against every
   v1–v64 file, gated in-generator.
2. **IV mpls** — the §1 classes, each with matched train-context
   cases (range: both boundary bads + valids split across two
   contexts; enumeration: bad + all members).
3. **SR/TE mpls** — paired state_reconstruction / typed_edit over
   the 74 eligible classes, op rotation set/add/unset by class
   index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v65_addendum with
   strict coverage before/after, BUILD_V65_LOG completion, git
   freeze check on v1–v64 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V65_LOG.md entry →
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

## 5. After v65

With v65 the mpls tree has IV/SR/TE depth over all 106
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v65 range classes (v66, the v63→v64 pattern), then the other
probed subtrees (§1 of v61: segment-routing 76 GO, cts 32 GO,
object-group 43 GO), cross-family compositions, or new arbitrable
ground. Training stays held until Avinash says run it; the future
run's base model is NOT Qwen (US model, "Thinking Systems
Inkling 2 Mini", name as he stated it).
