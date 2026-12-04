# Corpus v49 plan — DEPTH tranche 47 (IV + SR/TE, policy new ground)

Status: written 2026-12-03 BEFORE any v49 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v26 gave IV/SR/TE depth to 39
classes of `/native/policy`, v27 policy RS, v47 the policy
rest-of-tree second pass (43 classes) and v48 its RS profiles. This
tranche opens the NEW arbitrable ground v47 §1 left unprobed: the
~272 unprobed `/native/policy` candidates (deep application/*
vendor-conf enumerations, match/not/* mirrors, police/* action
subtrees, and every other range/enumeration/length/pattern
candidate v26 and v47 did NOT use). RS profiles over this ground
are deferred to v50 (the v47→v48 pattern). No Codex gate. Corpus
v1–v48 files are FROZEN. All v49 work lands as new files:
`gen_corpus_v49.py`, `corpus/parts_v49/`,
`corpus/instances_v49/`, `corpus/train_v49_additions.jsonl`,
`corpus/dev_v49_additions.jsonl`, `corpus/holdout_v49.jsonl`,
`corpus/BUILD_V49_LOG.md`, `corpus/manifest_v49_addendum.json`,
`verify_v49_holdout.py`, `verify_v49_iv.py`, `verify_v49_srte.py`
(+ `verify_v49_common.py`).

Method is v26/v47's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v49_*.py`). PV is skipped (NO_RENDERER for policy).

Baseline (verified 2026-12-03 by line count): corpus total
**86,344 train**, dev (incl. base) 3,874, holdouts total 5,285.
Coverage after v48 (strict, v3_coverage.py): **74,982 raw /
39,646 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,982 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Candidate supply: the wide pyang facts under `/native/policy`
(transparent paths) with a range, enumeration, length or pattern
type and no must/when complication on the leaf itself, excluding
every class v26 §1 / v47 §1 used — **250 candidates** (the v47
plan's "~272" was its count before the v47 classes themselves
were removed). Probed with a generic chain-driven instance
builder (schema chains from pyang; class-map entries carry
name + prematch, policy-map event entries carry their keyed
ancestors, as in v26/v47) through `gen_corpus.run_validator`
(yangson, scoped library, unmodified): 500 instances, one bad +
one good per candidate. **241 classes arbitrated exactly as
intended** (bad value rejected at the leaf node, good value
accepted); **9 classes NO-GO** (§1, end). Generation covers 97
of the 241 GO classes (all 49 non-application classes + 48
application classes from four representative families — sip,
h323, cisco-phone, rtsp — on both the match and match/not
sides); the remaining 144 application classes are probed-GO
headroom for a later tranche, disclosed here, not padded into
this one. List-key classes (application vendor-conf keys,
join-time-of-day, rtp, packet-tag, pppoe service name) and the
choice-form access-group index classes are IV-only — their
SR/TE shapes need keyed-entry edits (the v47 §3 precedent).


GO classes — class-map no-match (`/native/policy/class-map/no-match`, entry carries name + prematch; the v47 match classes mirrored under no-match):

- `class-map/no-match/authorization-failure` leaf-list enumeration {domain-change-failed, linksec-failed, tunnel-return}: bad "bogus-value-xyz" → rejected at `/authorization-failure[`; good "domain-change-failed" accepted.
- `class-map/no-match/authorizing-method-priority/equal` leaf-list uint8 range 1..254: bad 255 → rejected at `/equal[`; good 1 accepted.
- `class-map/no-match/authorizing-method-priority/greater-than` leaf-list uint8 range 1..254: bad 255 → rejected at `/greater-than[`; good 1 accepted.
- `class-map/no-match/authorizing-method-priority/less-than` leaf-list uint8 range 1..254: bad 255 → rejected at `/less-than[`; good 1 accepted.
- `class-map/no-match/client-type-list` leaf-list enumeration {data, switch, video, voice}: bad "bogus-value-xyz" → rejected at `/client-type-list[`; good "data" accepted.
- `class-map/no-match/current-method-priority/eq` leaf-list uint8 range 1..254: bad 255 → rejected at `/eq[`; good 1 accepted.
- `class-map/no-match/current-method-priority/gt` leaf-list uint8 range 1..254: bad 255 → rejected at `/gt[`; good 1 accepted.
- `class-map/no-match/current-method-priority/lt` leaf-list uint8 range 1..254: bad 255 → rejected at `/lt[`; good 1 accepted.
- `class-map/no-match/day` leaf-list enumeration {Daily, Fri, Mon, Sat, Sun, Thurs, Tue, Wed, Weekdays, Weekends}: bad "bogus-value-xyz" → rejected at `/day[`; good "Daily" accepted.
- `class-map/no-match/ip-address-list` leaf-list inet:ipv4-address pattern -> string pattern: bad "not-an-ip" → rejected at `/ip-address-list[`; good "10.0.0.1" accepted.
- `class-map/no-match/ipv6-address-list` leaf-list inet:ipv6-address pattern -> string pattern: bad "not-an-ipv6" → rejected at `/ipv6-address-list[`; good "2001:db8::1" accepted.
- `class-map/no-match/join-time-of-day/end-time` leaf ios-types:hhmm-type pattern -> string pattern: bad "25:00" → rejected at `/end-time}`; good "12:30" accepted.
- `class-map/no-match/join-time-of-day/start-time` leaf ios-types:hhmm-type pattern -> string pattern: bad "25:00" → rejected at `/start-time}`; good "12:30" accepted.
- `class-map/no-match/mac-address-list` leaf-list ios-types:cisco-mac-address-type pattern -> string pattern: bad "not-a-mac" → rejected at `/mac-address-list[`; good "0011.2233.4455" accepted.
- `class-map/no-match/oui-list` leaf-list ios-types:cisco-mac-address-type pattern -> string pattern: bad "not-a-mac" → rejected at `/oui-list[`; good "0011.2233.4455" accepted.
- `class-map/no-match/port-type-list` leaf-list enumeration {dot11-port, l2-port, l3-port}: bad "bogus-value-xyz" → rejected at `/port-type-list[`; good "dot11-port" accepted.

GO classes — class-map match/not (`/native/policy/class-map/match/not`, the v47 match classes mirrored under the not container):

- `class-map/match/not/access-group/index` leaf union {uint16 range 1..199, uint16 range 1300..2699} -> union {uint16 range 1..199, uint16 range 1300..2699}: bad 200 → rejected at `/index}`; good 1 accepted.
- `class-map/match/not/access-group/index_list` leaf-list union {uint16 range 1..199, uint16 range 1300..2699} -> union {uint16 range 1..199, uint16 range 1300..2699}: bad 200 → rejected at `/index_list`; good 1 accepted.
- `class-map/match/not/access-group/input/input-choice/index/index` leaf uint32 range 1..2799: bad 2800 → rejected at `/index}`; good 1 accepted.
- `class-map/match/not/access-group/output/input-choice/index/index` leaf uint32 range 1..2799: bad 2800 → rejected at `/index}`; good 1 accepted.
- `class-map/match/not/cos` leaf-list uint8 range 0..7: bad 8 → rejected at `/cos[`; good 0 accepted.
- `class-map/match/not/current-method-priority/equal` leaf-list uint8 range 1..254: bad 255 → rejected at `/equal[`; good 1 accepted.
- `class-map/match/not/current-method-priority/greater-than` leaf-list uint8 range 1..254: bad 255 → rejected at `/greater-than[`; good 1 accepted.
- `class-map/match/not/current-method-priority/less-than` leaf-list uint8 range 1..254: bad 255 → rejected at `/less-than[`; good 1 accepted.
- `class-map/match/not/destination-address/mac` leaf-list yang:mac-address pattern -> string pattern: bad "not-a-mac" → rejected at `/mac[`; good "00:11:22:33:44:55" accepted.
- `class-map/match/not/discard-class` leaf-list uint8 range 0..7: bad 8 → rejected at `/discard-class[`; good 0 accepted.
- `class-map/match/not/dscp` leaf-list union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2,: bad "bogus-value-xyz" → rejected at `/dscp`; good "af11" accepted.
- `class-map/match/not/fr-dlci` leaf-list uint16 range 16..1007: bad 1008 → rejected at `/fr-dlci[`; good 16 accepted.
- `class-map/match/not/identity/source/user` leaf-list string length 1..255: bad "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" → rejected at `/user[`; good "alice" accepted.
- `class-map/match/not/identity/source/user-group` leaf-list string length 1..255: bad "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" → rejected at `/user-group[`; good "alice" accepted.
- `class-map/match/not/ip/dscp` leaf-list union {uint8 range 0..63, enumeration {af11, af12, af13, af21, af22, af23, af31, af32, af33, af41, af42, af43, cs1, cs2,: bad "bogus-value-xyz" → rejected at `/dscp`; good "af11" accepted.
- `class-map/match/not/ip/precedence` leaf-list union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}}: bad "bogus-value-xyz" → rejected at `/precedence`; good "critical" accepted.
- `class-map/match/not/ip/rtp/port1` leaf uint16 range 2000..65535: bad 65536 → rejected at `/port1}`; good 2000 accepted.
- `class-map/match/not/ip/rtp/port2` leaf uint16 range 0..16383: bad 16384 → rejected at `/port2}`; good 0 accepted.
- `class-map/match/not/mpls/experimental/topmost` leaf-list uint8 range 0..7: bad 8 → rejected at `/topmost[`; good 0 accepted.
- `class-map/match/not/packet-tag/packet-tag/pak-mask` leaf uint32 range 0..65535: bad 65536 → rejected at `/pak-mask}`; good 0 accepted.
- `class-map/match/not/packet-tag/packet-tag/pak-type` leaf uint8 range 1..8: bad 9 → rejected at `/pak-type}`; good 1 accepted.
- `class-map/match/not/packet-tag/packet-tag/pak-value` leaf uint32 range 0..65535: bad 65536 → rejected at `/pak-value}`; good 0 accepted.
- `class-map/match/not/packet/length/max` leaf uint16 range 1..2000: bad 2001 → rejected at `/max}`; good 1 accepted.
- `class-map/match/not/packet/length/min` leaf uint16 range 1..2000: bad 2001 → rejected at `/min}`; good 1 accepted.
- `class-map/match/not/precedence` leaf-list union {uint8 range 0..7, enumeration {critical, flash, flash-override, immediate, internet, network, priority, routine}}: bad "bogus-value-xyz" → rejected at `/precedence`; good "critical" accepted.
- `class-map/match/not/qos-group` leaf-list uint16 range 0..99: bad 100 → rejected at `/qos-group[`; good 0 accepted.
- `class-map/match/not/service/efp` leaf uint16 range 1..4000: bad 4001 → rejected at `/efp}`; good 1 accepted.
- `class-map/match/not/source-address/mac` leaf-list yang:mac-address pattern -> string pattern: bad "not-a-mac" → rejected at `/mac[`; good "00:11:22:33:44:55" accepted.
- `class-map/match/not/traffic-class` leaf-list uint8 range 1..7: bad 8 → rejected at `/traffic-class[`; good 1 accepted.
- `class-map/match/not/vlan/inner` leaf-list union {uint16 range 1..4094, string}: bad 4095 → rejected at `/inner`; good 1 accepted.
- `class-map/match/not/vlan/value` leaf-list union {uint16 range 1..4094, string}: bad 4095 → rejected at `/value`; good 1 accepted.

GO classes — policy-map leftovers:

- `policy-map/event/class-number/action-number/activate/service-template-config/precedence` leaf uint8 range 1..254: bad 255 → rejected at `/precedence}`; good 1 accepted.
- `policy-map/pppoe/service/name` leaf string pattern: bad "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" → rejected at `/name}`; good "svc1" accepted.

GO classes — class-map match + match/not application vendor-conf (generated families sip, h323, cisco-phone, rtsp; every leaf is a key of its vendor/version list — IV-only):

- `class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/application/h323-conf/h323/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/application/sip-conf/sip/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/not/application/cisco-phone-conf/cisco-phone/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/h323-conf/h323/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/not/application/h323-conf/h323/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/not/application/rtsp-conf/rtsp/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-source-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-list/vendor-str-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-str-name}`; good "Axis" accepted.
- `class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.
- `class-map/match/not/application/sip-conf/sip/vendor-conf/vendor/vendor-name-version-source-list/vendor-name` leaf enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVideo} -> enumeration {Axis, Cisco, Panasonic, Robert-Bosch, ViaVi: bad "bogus-value-xyz" → rejected at `/vendor-name`; good "Axis" accepted.
- `class-map/match/not/application/sip-conf/sip/version-conf/version/version-name-source-list/source` leaf enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac} -> enumeration {cli, cube, msp, nbar, rfmd, rsvp, cac}: bad "bogus-value-xyz" → rejected at `/source}`; good "cli" accepted.

GO classes — probed-GO headroom (NOT generated in v49; the other 12 application families × both sides, identical shapes to the generated families, each probed with the same bad/good pair and arbitrated at its leaf node):

- `vendor-name-source-list/source` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).
- `vendor-name-source-list/vendor-str-name` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).
- `vendor-name-version-list/vendor-str-name` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).
- `vendor-name-version-source-list/source` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).
- `vendor-name-version-source-list/vendor-name` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).
- `version-name-source-list/source` shape: 24 classes GO (families: citrix, ip-camera, jabber, rtp, surveillance-distribution, telepresence-control, telepresence-data, telepresence-media, vmware-view, webex-meeting, wyze-zero-client, xmpp-client; match + match/not sides).

NO-GO classes (probed, excluded — never relabeled):

- All 9 `policy-map/isg-class/control-class/*` candidates
  (action/action-number; action-param authorize identifier ×2,
  collect identifier, post-account-logon-delay timer,
  service-policy type, set-timer timer-value; control-class
  event; control-class type): the good value is rejected with
  RawMemberError at `/isg-class` — `isg-class` is defined in
  Cisco-IOS-XE-isg and augmented into policy-map, and
  Cisco-IOS-XE-isg is ABSENT from the scoped yangson library
  (the B1 class of blocker). No constructible form arbitrates;
  the library stays unmodified, so these stay unprobed ground
  until a library decision is made.
- `police/*` action subtrees (1,016 wide facts under
  policy-map/class police forms): every candidate leaf carries
  a must and/or when ON THE LEAF ITSELF, so none survived the
  candidate filter — NO-GO at plan time by construction, never
  probed, never padded.
- Carried from v26 §1, still NO-GO: the bare queue-limit
  action and the container form of match/service.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v49 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train class-maps CM-CORE / CM-EDGE, policy-maps
  PM-CORE / PM-EDGE (the v26/v47 TRAIN names — train material,
  reused as state companions only). Holdout names are NEW,
  disjoint from all prior reservations AND from train:
  CM-HOLDOUT49 / PM-HOLDOUT49 — the string "HOLDOUT49" never
  appears in any train/dev record (the generator asserts this
  on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v49.py`: e.g. holdout no-match mpls-style ranges
  use bad = bound+2 and a mid value outside the train valid
  set; holdout enumeration bads are "not-a-real-value" with a
  third enum value as the valid). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v49 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v49`, verified zero prompt overlap
  against every v1–v48 train/dev file, holdout-v3–v48, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v49** — IV + SR/TE from reserved material (§2).
2. **IV policy new ground** — the 97 §1 generation classes,
   each with matched valid controls over the train name/value
   domains (round-B bads carry a description companion so
   prompts stay distinct, the v47 pattern; application classes
   get one bad + one valid per class per name domain).
3. **SR/TE policy new ground** — paired state_reconstruction /
   typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset
   scenarios over the plain (non-key, non-choice) §1 classes —
   38 eligible; the list-keyed classes, the choice-form
   access-group index classes and the event activate
   precedence class (three keyed list levels) are IV-only
   here, disclosed, not padded.
4. **Finalize** — additions assembly, manifest_v49_addendum
   with strict coverage before/after, BUILD_V49_LOG completion,
   git freeze check on v1–v48 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V49_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified. The
  isg-class NO-GO above is the same class of blocker
  (Cisco-IOS-XE-isg absent).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v49

RS profiles over the v49 classes (v50, the v47→v48 pattern),
then the 144 probed-GO application headroom classes, cross-family
compositions, or new arbitrable ground. Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it).

