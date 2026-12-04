# Corpus v59 plan — DEPTH tranche 57 (IV + SR/TE, flow rest-of-tree)

Status: written 2026-12-04 BEFORE any v59 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes new
arbitrable ground: the `/native/flow` rest-of-tree (flow exporter /
record / monitor / file-export), which has PM breadth only (v5/v6)
and never IV/SR/TE/RS depth. RS profiles over this ground are
deferred to v60 (the v55→v56 / v57→v58 pattern). No Codex gate.
Corpus v1–v58 files are FROZEN. All v59 work lands as new files:
`gen_corpus_v59.py`, `corpus/parts_v59/`, `corpus/instances_v59/`,
`corpus/train_v59_additions.jsonl`,
`corpus/dev_v59_additions.jsonl`, `corpus/holdout_v59.jsonl`,
`corpus/BUILD_V59_LOG.md`, `corpus/manifest_v59_addendum.json`,
`verify_v59_holdout.py`, `verify_v59_iv.py`, `verify_v59_srte.py`
(+ `verify_v59_common.py`).

Method is v57's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). The Cisco-IOS-XE-flow
module IS in the scoped library, so arbitration is possible in
principle. States are built by a generic chain-driven builder
(the v49/v53/v57 pattern: each class carries its pyang schema
chain — containers/lists/keys, choice and case nodes elided in
instance JSON exactly as yangson expects — and states are built
by walking the chain, qualifying each node's JSON key iff its
defining module differs from its parent's). Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v59_*.py`). PV is skipped (NO_RENDERER).

Subtree choice: `/native/flow` rest-of-tree — exporter (86
candidates), record (55), monitor (9), file-export (8); the
sampler subtree contributes no range/enumeration candidates under
the §1 filter. The flow lists (exporter / record / monitor) are
name-keyed, so context dummies are names via the generic
`_dummy_for`/`_key_dummies` logic.

Baseline (verified 2026-12-04 by line count): corpus total
**96,022 train**, dev (incl. base) 4,212, holdouts total 8,209.
Coverage after v58 (strict, v3_coverage.py): **75,047 raw /
39,711 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,047 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the flow tree was PM-covered in
v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/flow/`
(transparent form) with a range or enumeration type, no
must/when, no union — the v53/v55/v57 §1 filter: **158
candidates** measured. Probed with `gen_corpus.run_validator`
(yangson, scoped library, unmodified), 619 instances (per class:
both range-boundary bads or the enumeration bad, plus two valid
values), states built by the chain-driven builder with
train-context key dummies (list name EXP59A). **All 158 classes
arbitrated exactly as intended** (every bad rejected with an
error citing the target leaf node, every good accepted); **0
NO-GO** — the NO_GO set in `gen_corpus_v59.py` is empty. No class
was relabelled and no state was enriched to rescue a class — the
v53/v55/v57 discipline (here, no rescue was needed).

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 0 classes; a choice/case node appears in the chain of 7
classes — those **7 classes are IV-only** here, disclosed, not
padded. The remaining **151 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible.

GO classes (all under `/native/flow`; type from pyang wide facts,
leaf must/when-free in every case; "plain" = IV + SR/TE eligible):

- `/native/flow/exporter/dscp` — uint8 range 0..63 — range, bads [-1, 64], valids [0, 63, 31, 1, 62] — plain (IV + SR/TE)
- `/native/flow/exporter/export-protocol` — enumeration {ipfix, netflow-v5, netflow-v9} — enumeration, bad ['bogus-value'], valids ['ipfix', 'netflow-v5', 'netflow-v9'] — plain (IV + SR/TE)
- `/native/flow/exporter/match/counter/packets/long/gt` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — choice/case in chain (IV-only)
- `/native/flow/exporter/mtu` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/flow/exporter/option/application-attributes/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/application-attributes/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/application-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/application-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/bfd-metrics-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/bfd-metrics-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/c3pl-class-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/c3pl-class-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/c3pl-policy-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/c3pl-policy-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/cts-sgt-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/cts-sgt-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/drop-cause-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/drop-cause-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/eve-policy-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/eve-policy-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/eve-process-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/eve-process-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/exporter-stats/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/exporter-stats/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-action-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-action-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-drop-reason-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-drop-reason-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-end-flow-reason-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-end-flow-reason-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-proto-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-proto-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-zone-pair-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-zone-pair-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-zone-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/fw-zone-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/interface-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/interface-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/metadata-version-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/metadata-version-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/multi-tenant-vpn-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/multi-tenant-vpn-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sampler-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sampler-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sdvt-drop-reason-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sdvt-drop-reason-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/ssid-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/ssid-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sub-application-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/sub-application-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/tunnel-tloc-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/tunnel-tloc-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-action-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-action-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-amp-action-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-amp-action-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-category-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-category-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-disposition-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-disposition-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-drop-reason-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-drop-reason-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-file-type-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-file-type-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-filename-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-filename-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-ips-action-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-ips-action-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-malware-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-malware-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-policy-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-policy-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-url-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-url-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-urlf-action-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-urlf-action-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-urlf-reason-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/utd-urlf-reason-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/vrf-attributes/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/vrf-attributes/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/vrf-table/export-spread` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/option/vrf-table/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/exporter/source/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/flow/exporter/source/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/flow/exporter/source/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/flow/exporter/template/data/timeout` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/file-export/default/destination-cfg/dest-port` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/flow/file-export/default/destination-cfg/transport` — enumeration {http, https} — enumeration, bad ['bogus-value'], valids ['http', 'https'] — plain (IV + SR/TE)
- `/native/flow/file-export/default/file/max-count` — uint8 range 1..10 — range, bads [0, 11], valids [1, 10, 5, 2, 9] — plain (IV + SR/TE)
- `/native/flow/file-export/default/file/max-create-interval` — uint8 range 1..60 — range, bads [0, 61], valids [1, 60, 30, 2, 59] — plain (IV + SR/TE)
- `/native/flow/file-export/default/file/max-size` — uint8 range 1..50 — range, bads [0, 51], valids [1, 50, 25, 2, 49] — plain (IV + SR/TE)
- `/native/flow/file-export/default/source/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/flow/file-export/default/source/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/flow/file-export/default/source/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/flow/monitor/cache/entries` — uint32 range 16..2000000 — range, bads [15, 2000001], valids [16, 2000000, 1000008, 17, 1999999] — plain (IV + SR/TE)
- `/native/flow/monitor/cache/timeout/active` — uint32 range 1..604800 — range, bads [0, 604801], valids [1, 604800, 302400, 2, 604799] — plain (IV + SR/TE)
- `/native/flow/monitor/cache/timeout/inactive` — uint32 range 1..604800 — range, bads [0, 604801], valids [1, 604800, 302400, 2, 604799] — plain (IV + SR/TE)
- `/native/flow/monitor/cache/timeout/synchronized` — uint32 range 1..86400 — range, bads [0, 86401], valids [1, 86400, 43200, 2, 86399] — plain (IV + SR/TE)
- `/native/flow/monitor/cache/timeout/update` — uint32 range 1..604800 — range, bads [0, 604801], valids [1, 604800, 302400, 2, 604799] — plain (IV + SR/TE)
- `/native/flow/monitor/cache/type` — enumeration {immediate, normal, permanent, synchronized} — enumeration, bad ['bogus-value'], valids ['immediate', 'normal', 'permanent', 'synchronized'] — plain (IV + SR/TE)
- `/native/flow/monitor/history/size` — uint8 range 0..60 — range, bads [-1, 61], valids [0, 60, 30, 1, 59] — plain (IV + SR/TE)
- `/native/flow/monitor/history/timeout` — uint8 range 1..30 — range, bads [0, 31], valids [1, 30, 15, 2, 29] — plain (IV + SR/TE)
- `/native/flow/monitor/type` — enumeration {performance-monitor} — enumeration, bad ['bogus-value'], valids ['performance-monitor'] — plain (IV + SR/TE)
- `/native/flow/record/collect/connection/delay/response/to-server/histogram` — enumeration {all, bucket1, bucket2, bucket3, bucket4, bucket5, bucket6, bucket7, late} — enumeration, bad ['bogus-value'], valids ['all', 'bucket1', 'bucket2', 'bucket3', 'bucket4', 'bucket5', 'bucket6', 'bucket7', 'late'] — plain (IV + SR/TE)
- `/native/flow/record/collect/datalink/vlan` — enumeration {input, output} — enumeration, bad ['bogus-value'], valids ['input', 'output'] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/destination/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/source/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv4/source/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/destination/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/source/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/collect/ipv6/source/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/connection/delay/response/to-server/histogram` — enumeration {all, bucket1, bucket2, bucket3, bucket4, bucket5, bucket6, bucket7, late} — enumeration, bad ['bogus-value'], valids ['all', 'bucket1', 'bucket2', 'bucket3', 'bucket4', 'bucket5', 'bucket6', 'bucket7', 'late'] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/datalink/vlan` — enumeration {input, output} — enumeration, bad ['bogus-value'], valids ['input', 'output'] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/destination/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/source/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv4/source/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/destination/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/source/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/collect/ipv6/source/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/match/datalink/vlan` — enumeration {input, output} — enumeration, bad ['bogus-value'], valids ['input', 'output'] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/destination/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/source/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv4/source/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/destination/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/source/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/default/match/ipv6/source/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/match/datalink/vlan` — enumeration {input, output} — enumeration, bad ['bogus-value'], valids ['input', 'output'] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/destination/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/destination/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/source/mask/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv4/source/prefix/minimum-mask` — uint8 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/destination/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/destination/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/section/header/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/section/payload/size` — uint16 range 1..1200 — range, bads [0, 1201], valids [1, 1200, 600, 2, 1199] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/source/mask/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/match/ipv6/source/prefix/minimum-mask` — uint8 range 1..128 — range, bads [0, 129], valids [1, 128, 64, 2, 127] — plain (IV + SR/TE)
- `/native/flow/record/type` — enumeration {performance-monitor} — enumeration, bad ['bogus-value'], valids ['performance-monitor'] — plain (IV + SR/TE)

## 2. Reservations (fixed BEFORE any train generation)

- **Names / key dummies**: train states use key-dummy context
  list names EXP59A (round A) / EXP59B (round B), SR/TE variant
  names EXP59A/EXP59B/EXP59A/EXP59C (train material). Holdout
  states use a NEW, disjoint context: list name HOLD59EXP — the
  string "HOLD59" never appears in any train/dev record (the
  generator asserts this on every train batch).
- **The eight no-list classes**: the file-export/default classes
  (§1: destination-cfg/dest-port, destination-cfg/transport,
  file/max-count, file/max-create-interval, file/max-size,
  source/CEM-ACR, source/Loopback, source/MFR) have NO list
  ancestor in their chain, so their states carry no context dummy
  at all — train and holdout states for them differ only through
  the disjoint value pools below, and the zero-prompt-overlap gate
  is the enforcement. The holdout verifier's reservation check is
  waived for exactly these eight paths, disclosed there.
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v59.py`:
  range holdout bad = lower bound − 2, enumeration holdout bad =
  "not-a-real-value"; holdout valids are picked from in-range
  values outside the train valid set where the range admits one).
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v59 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v59`, verified zero prompt overlap
  against every v1–v58 train/dev file, holdout-v3–v58, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v59** — IV (1 bad + 1 valid per class, all 158
   classes) + SR/TE (1 scenario per eligible class) from
   reserved material (§2).
2. **IV flow rest-of-tree** — the §1 classes, each with matched
   valid controls over the train domains, two rounds (round A
   list name EXP59A; round B the same bads + remaining valids at
   EXP59B, so prompts stay distinct).
3. **SR/TE flow rest-of-tree** — paired state_reconstruction /
   typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset scenarios
   over the 151 §1 plain classes (op rotation by class index, 4
   variants per class, the v53/v55/v57 pattern); the 7
   choice/case classes are IV-only here.
4. **Finalize** — additions assembly, manifest_v59_addendum with
   strict coverage before/after, BUILD_V59_LOG completion, git
   freeze check on v1–v58 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V59_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. The same absence holds for
  Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp and Cisco-IOS-XE-ip
  (v55 §1) → EIGRP / NHRP / ip-arp / ip-sla stay PM-only for
  instance depth. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v59

RS profiles over the v59 range classes (v60, the v57→v58
pattern), then cross-family compositions or new arbitrable
ground. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it); $0 spend.
