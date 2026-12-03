# Corpus v39 plan — DEPTH tranche 37 (IV + SR/TE, crypto headroom)

Status: written 2026-12-03 BEFORE any v39 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v37/v38 gave IV/SR/TE and RS depth to the crypto
rest-of-tree rotation classes; this tranche takes the probed-GO
HEADROOM classes the v37 plan (§1, end) arbitrated but deliberately
left out of the v37 rotation — the v34 (AAA headroom) precedent,
applied to crypto. RS is deferred to v40 (the v37→v38 pattern).
No Codex gate (the board does not block generation). Corpus
v1–v38 files are FROZEN: no earlier corpus file, part, manifest,
holdout or combined train file is modified. All v39 work lands as
new files: `gen_corpus_v39.py`, `corpus/parts_v39/`,
`corpus/instances_v39/`, `corpus/train_v39_additions.jsonl`,
`corpus/dev_v39_additions.jsonl`, `corpus/holdout_v39.jsonl`,
`corpus/BUILD_V39_LOG.md`, `corpus/manifest_v39_addendum.json`,
`verify_v39_holdout.py`, `verify_v39_iv.py`, `verify_v39_srte.py`
(+ `verify_v39_common.py`).

Why this ground: PM train breadth is EXHAUSTED (v21 finalize).
The v37 plan §1 probed 277 crypto rest-of-tree instances and
disclosed a probed-GO headroom list "available to later tranches";
v39 re-probes EVERY headroom candidate fresh (§1) and generates
IV/SR/TE over the full list. The scoped library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands (BGP/RIP PM-only).

Encoding is v37's, unchanged: `/native/crypto` children are
QUALIFIED `Cisco-IOS-XE-crypto:` members, descendants unqualified;
uint64 leaves in RFC 7951 JSON STRING form. One new list enters
the builder map: `gdoi/group/server/local/sa/ipsec` (key
`sequence`, ctx field `gdseq`) — the gdoi replay-time leaf lives
inside that list entry. All other lists are v37's.

Method is v34/v37's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts
ONLY from yangson against the scoped library. Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v39_*.py`), not the generator's own logic. PV is skipped
(NO_RENDERER for crypto, unchanged). RS is NOT in this tranche
(deferred to v40).

Baseline (verified 2026-12-03 by line count): corpus total
**82,625 train** (v38 finalize), dev (incl. base) 3,622, holdouts
total 4,064. Coverage after v38 (strict, v3_coverage.py):
**74,965 raw / 39,629 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 74,965 = 97.3% of the goal). This is a
DEPTH tranche over leaves already PM-evidenced in v5/v6 and
RS-evidenced in v38 for some, so coverage is expected to stay
~flat — the gain is IV/SR/TE depth on the headroom classes,
reported as such.

## 1. Yangson arbitration probes (re-run pre-generation, 2026-12-03)

Re-probed fresh for this tranche with `validate_instances.py`
(yangson, scoped library, unmodified), **218 instances, 0
failures**: every bad value below rejected with a YangTypeError
at the shown node ("not in range" / "expected enumeration" /
pattern) and every valid value accepted. All candidate leaves
were first confirmed must/when-free with a simple range /
enumeration / pattern type in the pyang wide facts.

GO range classes IN THE ROTATION (40):

ipsec top level:
- `security-association/dummy/pps` uint8 0..25: 26 → `/pps}`;
  0 / 25 / 10 valid.
- `security-association/dummy/seconds` uint16 1..3600: 0 / 3601
  → `/seconds}`; 1 / 3600 / 60 valid.

ipsec profile (list key `name`):
- `set/security-association/idle-time-container/idle-time`
  uint32 60..86400: 59 / 86401 → `/idle-time}`; 60 / 86400 valid.
- `set/security-association/lifetime/seconds` uint64
  120..2592000 (string form): "119" / "2592001" → `/seconds}`;
  "120" / "2592000" valid.
- `set/security-association/dummy/pps` uint8 0..25: 26 →
  `/pps}`; 0 / 25 valid.
- `set/security-association/dummy/seconds` uint16 1..3600:
  0 / 3601 → `/seconds}`; 1 / 3600 valid.

isakmp top level:
- `keepalive/retry-number` uint8 2..60: 1 / 61 →
  `/retry-number}`; 2 / 60 valid.
- `nat/keepalive` uint16 5..3600: 4 / 3601 → `/keepalive}`;
  5 / 3600 valid.
- `xauth/timeout` uint8 5..90: 4 / 91 → `/timeout}`; 5 / 90 valid.

isakmp client configuration group (list key `name`):
- `max-logins` uint8 1..10: 0 / 11 → `/max-logins}`; 1 / 10 valid.
- `route-metric` uint8 1..255: 0 / 256 → `/route-metric}`;
  1 / 255 valid.
- `configuration/version` uint32 1..32767: 0 / 32768 →
  `/version}`; 1 / 32767 valid.

isakmp profile (list key `name`):
- `keepalive/number` uint16 10..3600: 9 / 3601 → `/number}`;
  10 / 3600 valid.
- `virtual-template-option/virtual-template-number` uint16
  1..4095: 0 / 4096 → `/virtual-template-number}`; 1 / 4095 valid.

dynamic-map (keys `name` + `sequence`):
- `set/security-association/dummy/pps` uint8 0..25: 26 →
  `/pps}`; 0 / 25 valid.
- `set/security-association/dummy/seconds` uint16 1..3600:
  0 / 3601 → `/seconds}`; 1 / 3600 valid.
- `set/security-association/lifetime/days` uint8 1..30: 0 / 31
  → `/days}`; 1 / 30 valid.

ssl authorization policy (list key `name`):
- `dpd-interval/server` uint16 5..3600: 4 / 3601 → `/server}`;
  5 / 3600 valid.
- `ipv6/prefix` uint8 1..128: 0 / 129 → `/prefix}`; 1 / 128 valid.
- `rekey/time` uint16 240..43200: 239 / 43201 → `/time}`;
  240 / 43200 valid.
- `timeout/idle` uint32 60..86400: 59 / 86401 → `/idle}`;
  60 / 86400 valid.
- `timeout/disconnect` int32 60..86400: 59 / 86401 →
  `/disconnect}`; 60 / 86400 valid.

ssl profile (list key `name`):
- `virtual-template` uint8 1..200: 0 / 201 →
  `/virtual-template}`; 1 / 200 valid.

pki server (list key `name`):
- `lifetime/hours` uint8 0..23: 24 → `/hours}`; 0 / 23 valid.
- `lifetime/minutes` uint16 0..59: 60 → `/minutes}`; 0 / 59 valid.
- `auto-rollover/days` uint16 0..1825: 1826 → `/days}`;
  0 / 1825 valid.
- `auto-rollover/hours` uint8 0..23: 24 → `/hours}`; 0 / 23 valid.

pki crl:
- `crl/download/schedule/retries/interval` uint16 15..600:
  14 / 601 → `/interval}`; 15 / 600 valid.
- `crl/download/schedule/retries/number` uint8 1..15: 0 / 16 →
  `/number}`; 1 / 15 valid.

pki trustpoint (list key `id`):
- `enrollment/retry/period` uint8 1..60: 0 / 61 → `/period}`;
  1 / 60 valid.
- `enrollment/http-proxy/port` uint16 1..10000: 0 / 10001 →
  `/port}`; 1 / 10000 valid. (Distinct from v37's
  `http-proxy/port` class.)
- `crl/cache/delete-after` uint16 1..43200: 0 / 43201 →
  `/delete-after}`; 1 / 43200 valid.
- `crl/cache/extend` uint16 1..1440: 0 / 1441 → `/extend}`;
  1 / 1440 valid.

gdoi group (list key `name`):
- `client/status/active-sa/track` uint16 1..1000: 0 / 1001 →
  `/track}`; 1 / 1000 valid.
- `server/local/identifier/value` uint8 0..127: 128 →
  `/value}`; 0 / 127 valid.
- `server/local/identifier/range/lowest` uint8 0..127: 128 →
  `/lowest}`; 0 / 127 valid.
- `server/local/identifier/range/highest` uint8 0..127: 128 →
  `/highest}`; 0 / 127 valid.
- `server/local/rekey/lifetime/days` uint8 1..30: 0 / 31 →
  `/days}`; 1 / 30 valid.
- `server/local/rekey/retransmit/seconds` uint8 10..60: 9 / 61
  → `/seconds}`; 10 / 60 valid.
- `server/local/sa/ipsec/replay/time/window-size` uint8 1..100
  (inside the `sa/ipsec` list, key `sequence`): 0 / 101 →
  `/window-size}`; 1 / 100 valid.

GO enum/pattern special classes IN THE ROTATION (14; bad
"bogus" → YangTypeError "expected enumeration" at the shown
node, pattern bads → pattern error; one valid member probed
each):
- ipsec profile `set/pfs/group` {group1, group2, group5,
  group14, group15, group16, group19, group20, group21,
  group24} at `/group}`; group14 valid.
- ipsec profile `set/security-association/dfbit` {clear, copy,
  set} at `/dfbit}`; clear valid.
- ipsec `ipv4-deny` {clear, drop, jump} at `/ipv4-deny}`; drop
  valid.
- ipsec `nat-transparency` {spi-matching, udp-encapsulation} at
  `/nat-transparency}`; spi-matching valid.
- ipsec `security-association/ecn` {discard, propagate} at
  `/ecn}`; propagate valid.
- ipsec `security-association/replay/window-size` {64, 128,
  256, 512, 1024} (string form) at `/window-size}`; "9999"
  rejected, "64" valid.
- ipsec profile `set/security-association/ecn` {discard,
  propagate} at `/ecn}`; propagate valid.
- ipsec profile `set/security-association/replay/window-size`
  {64, 128, 256, 512, 1024} (string form) at `/window-size}`;
  "9999" rejected, "64" valid.
- dynamic-map `set/security-association/ecn` {discard,
  propagate} at `/ecn}`; propagate valid.
- dynamic-map `set/security-association/replay/window-size`
  {64, 128, 256, 512, 1024} (string form) at `/window-size}`;
  "9999" rejected, "64" valid.
- isakmp `identity` {address, dn, hostname} at `/identity}`;
  hostname valid.
- ssl authorization policy `netmask` inet:ipv4-address pattern
  at `/netmask}`; "999.255.255.0" rejected, "255.255.255.0"
  valid.
- pki server `database/level` {complete, minimum, names} at
  `/level}`; complete valid.
- gdoi group `server/local/address/ipv4` inet:ipv4-address
  pattern at `/ipv4}`; "999.1.1.1" rejected, "10.1.1.1" valid.

NO-GO classes (probed or read, excluded — never relabeled):
- Union-typed leaves as arbitrated VALUES (lifetime
  `kilobytes` unions in ipsec/profile/dynamic-map, gdoi
  `rekey/address/ipv4`, gdoi authorization address): a bad value
  is still a valid member — no clean invalid form; excluded at
  plan time (v37 precedent).
- Choice-variant duplicate facts (`lifetime/days-case`,
  `lifetime/seconds-case` transparent variants of the plain
  leaves in the rotation): not separate classes; the plain
  leaves are used.
- Leaf-list identifier facts (`identifier/value-id`,
  `identifier/range/value-id`, kind leaf-list): not single-leaf
  classes; excluded.
- ipsec top-level `security-association/lifetime/days` (pyang
  fact range is `1..None` — upper bound not establishable from
  the facts): dropped per the exact-range rule, disclosed here.
  (The dynamic-map/profile `lifetime/days` facts carry the
  clean 1..30 range and ARE in the rotation / v37 resp.)
- Unqualified crypto children and integer-form uint64: rejected
  forms only (v37 §1, unchanged).
- All must/when-bearing facts: excluded at plan time — every §1
  class was confirmed must/when-free on the leaf in the pyang
  facts before probing.
- The v37 NO-GO set carries unchanged (crypto-map subtree,
  pki server duplicate-key class — max-elements 1).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v39 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: the v37 train contexts are reused as train contexts
  (IPSEC-CORE/EDGE profiles, isakmp policies 10/20, IKEGRP-*,
  ISAPROF-*, DMAP-* seqs 10/20, SSLAUTH-*, SSLPROF-*, PKISRV-*,
  TP-*, TOKEN-*, GDOI-*, MAP-*; gdoi sa sequence 10/20/30/40).
  Holdout names are the same stems with -HOLDOUT (policy 99,
  dynamic-map sequence 99, map seq 99, gdoi sa sequence 99) —
  the string "HOLDOUT" never appears in any train/dev record
  (the generator asserts this on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v39.py`:
  e.g. holdout ipsec dummy pps bad 27, valid 7; train bad 26,
  valid 0 / 25 / 10 / 20; holdout profile lifetime-seconds bad
  "100", valid "424242"; train bad "119" / "2592001"). Nameless
  top-level enum classes use a third bogus string and the
  unused member / a companion leaf so holdout prompts stay
  disjoint (the v37 mechanism). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v39 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v39`, verified zero prompt overlap
  against every v1–v38 train/dev file, holdout-v3–v38, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v39** — IV + SR/TE from reserved material (§2).
2. **IV crypto headroom** — the §1 rotation classes (40 range
   classes: two rounds over the train name/value domains —
   round B bads carry a companion leaf so prompts stay
   distinct — with matched valid controls, + 14 enum/pattern
   special classes × 4).
3. **SR/TE crypto headroom** — paired state_reconstruction /
   typed_edit records over the v4 transparent-path applier:
   set ipsec sa dummy pps / dummy seconds, set ipsec profile
   sa idle / sa lifetime seconds, set isakmp keepalive retry /
   nat keepalive / xauth timeout, set isakmp group max-logins /
   route-metric / configuration version, set isakmp profile
   keepalive number / virtual-template number, set dynamic-map
   dummy pps / lifetime days, set ssl-auth dpd server / rekey
   time / timeout idle, set ssl-profile virtual-template, set
   pki server lifetime hours, set pki crl retries number, set
   trustpoint retry period, set gdoi track / rekey days /
   replay time window-size — 24 templates × 4 variants × SR/TE
   pair.
4. **Finalize** — additions assembly, manifest_v39_addendum
   with strict coverage before/after (same file-set convention
   as v38 finalize — v38 set + v39 train/dev additions),
   BUILD_V39_LOG completion, git freeze check on v1–v38 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V39_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).

## 5. After v39

Remaining depth frontiers: RS profiles over the crypto headroom
classes (deferred from this tranche, the v37→v38 pattern —
v40), cross-family compositions, or new arbitrable ground in
other families' un-probed subtrees. With v39, every probed-GO
class on the v37 §1 map (rotation + headroom) has IV/SR/TE
depth. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it).
