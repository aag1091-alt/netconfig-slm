# Corpus v45 plan — DEPTH tranche 43 (IV + SR/TE, LISP rest-of-tree)

Status: written 2026-12-03 BEFORE any v45 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v24 gave IV/SR/TE depth to ~21
classes of `/native/router/lisp` (container form), v25 added LISP
RS. This tranche is the LISP second pass: the rest of the router
LISP tree — scalar range/enumeration classes v24 did not use. RS
profiles over this ground are deferred to v46 (the v43→v44
pattern). No Codex gate. Corpus v1–v44 files are FROZEN. All v45
work lands as new files: `gen_corpus_v45.py`,
`corpus/parts_v45/`, `corpus/instances_v45/`,
`corpus/train_v45_additions.jsonl`,
`corpus/dev_v45_additions.jsonl`, `corpus/holdout_v45.jsonl`,
`corpus/BUILD_V45_LOG.md`, `corpus/manifest_v45_addendum.json`,
`verify_v45_holdout.py`, `verify_v45_iv.py`, `verify_v45_srte.py`
(+ `verify_v45_common.py`).

Method is v24/v43's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v45_*.py`). PV is skipped (NO_RENDERER for LISP).

Baseline (verified 2026-12-03 by line count): corpus total
**84,900 train**, dev (incl. base) 3,771, holdouts total 4,820.
Coverage after v44 (strict, v3_coverage.py): **74,976 raw /
39,640 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,976 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Candidate supply: the wide pyang facts under
`/native/router/lisp/` (container form) with a range or
enumeration type, no must/when, no union — 206 candidates after
excluding every class v24 §1 used. Probed with
`validate_instances.py` (yangson, scoped library, unmodified),
54 instances (27 candidate classes × bad/good). ALL 27 classes
arbitrated exactly as intended (bad value rejected with a
YangTypeError "not in range" / "expected enumeration" at the
shown node, good value accepted); 0 NO-GO. The rotation takes
25 range classes + 2 enumeration classes.

GO range classes (all under `/native/router/lisp`, presence
container `Cisco-IOS-XE-lisp:lisp`; type from pyang wide facts,
leaf must/when-free in every case):

Plain-container classes:

- `ipv4/path-mtu-discovery/min` uint16 68..65535 — 67 rejected
  at `/min}`; 1500 valid.
- `ipv6/path-mtu-discovery/max` uint16 68..65535 — 67 rejected;
  1500 valid.
- `ipv6/path-mtu-discovery/min` uint16 68..65535 — 66000
  rejected; 1400 valid.
- `map-server/nmr/non-site-ttl` uint16 1..1440 — 0 rejected;
  720 valid.
- `platform/resource-usage/local-host` uint8 1..100 — 0
  rejected; 50 valid.
- `platform/resource-usage/warning` uint8 1..95 — 96 rejected;
  50 valid.
- `service/ipv4/etr/map-cache-ttl` uint16 60..10080 — 59
  rejected; 3600 valid.
- `service/ipv4/itr/nmr-ttl` uint16 1..900 — 0 rejected; 300
  valid.
- `service/ipv4/map-cache-limit/max-map-cache-entries` uint32
  0..100000 — 100001 rejected; 5000 valid.
- `service/ipv4/map-cache-limit/warning-threshold` uint8
  0..100 — 101 rejected; 80 valid.
- `service/ipv4/map-cache-persistent/interval` uint16
  1..1440 — 0 rejected; 720 valid.
- `service/ipv4/registration-history/limit` uint32
  0..1000000 — 1000001 rejected; 5000 valid.
- `service/ipv4/site-registration/limit` uint32
  1..4294967295 — 0 rejected; 1000 valid.
- `service/ipv4/site-registration/warning-threshold` uint8
  1..100 — 0 rejected; 50 valid.
- `service/ipv4/solicit-map-request/max-per-entry` uint8
  1..100 — 0 rejected; 10 valid.
- `service/ipv4/solicit-map-request/suppression-time` uint16
  1..600 — 0 rejected; 60 valid.
- `service/ipv4/distance/alt` uint8 1..255 — 0 rejected; 100
  valid.
- `service/ipv6/etr/map-cache-ttl` uint16 60..10080 — 10081
  rejected; 3600 valid.
- `service/ipv6/itr/nmr-ttl` uint16 1..900 — 901 rejected; 300
  valid.
- `service/ethernet/etr/map-cache-ttl` uint16 60..10080 — 59
  rejected; 3600 valid.
- `service/ethernet/map-cache-limit/max-map-cache-entries`
  uint32 0..100000 — 100001 rejected; 5000 valid.
- `service/ethernet/site-registration/warning-threshold`
  uint8 1..100 — 101 rejected; 50 valid.

List-bearing classes (entry keys are part of the state, as in
v24):

- `site/site-id` uint32 0..4294967295 (site list, key `sname`)
  — −1 rejected at `/site-id}`; 42 valid.
- `remote-locator-set/ipv4-address/weight` uint8 0..100 —
  101 rejected at `/weight}`; 50 valid.
- `locator-set/ip-address/priority-and-weight/weight` uint8
  0..100 — 101 rejected at `/weight}`; 50 valid.

GO enumeration classes:

- `site/allow-locator-service-etr/address-family` enumeration
  {ipv4, ipv6} — "ipv5" rejected with "expected enumeration"
  at `/address-family}`; "ipv4" valid.
- `extranet/eid-record-subscriber/service-insertion/service-type`
  enumeration {firewall, s2s} — "nat" rejected with "expected
  enumeration" at `/service-type}`; "firewall" valid (states
  carry the companion leaf `service-id`, as probed).

NO-GO classes: none — every probed class arbitrated as
intended. (The remaining ~179 unprobed candidates — deeper
list-nested and route-import subtrees — stay unprobed headroom,
not padded into this tranche.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v45 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train names are the v24 TRAIN names (train
  material, reused as state companions only): locator-sets
  LS-CORE / LS-EDGE, remote locator-sets RLS-CORE / RLS-EDGE,
  site S-CORE, extranet EXT-CORE. Holdout names are NEW,
  disjoint from v24's reservations AND from train: LS-RES45,
  RLS-RES45, S-RES45, EXT-RES45 — the string "RES45" never
  appears in any train/dev record (the generator asserts this
  on every train batch, and asserts the "10.98." prefix
  likewise).
- **Addresses / ids**: train RLOC addresses 10.2.2.x, locator
  IPs 10.10.0.1, SR/TE base domain-ids {100, 200, 300, 400}.
  Holdout: addresses 10.98.0.x, SR/TE base domain-id 9800,
  site instance-id 98, extranet subscriber id 78 — none of
  these appear in any train/dev record (asserted likewise).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v45.py`: e.g. holdout ipv4 pmtu-min bad 60,
  valid 1200 / 2000; train bad 67 / 65536, valid 68 / 65535 /
  1500 / 1400). Disjointness is additionally enforced by the
  zero-prompt-overlap gate (prompts embed the full state).
- Holdout-v45 = IV + SR/TE on the reserved names/ids/values
  only, split field `held_out_v45`, verified zero prompt
  overlap against every v1–v44 train/dev file, holdout-v3–v44,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v45** — IV + SR/TE from reserved material (§2).
2. **IV LISP rest** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B range bads carry a domain-id companion so prompts
   stay distinct).
3. **SR/TE LISP rest** — paired state_reconstruction /
   typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset
   scenarios over the §1 plain-container range classes (the
   list-bearing and enumeration classes are IV-only here —
   their SR/TE shapes need keyed-entry edits, the v43 list-form
   precedent).
4. **Finalize** — additions assembly, manifest_v45_addendum
   with strict coverage before/after, BUILD_V45_LOG completion,
   git freeze check on v1–v44 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V45_LOG.md entry → commit, direct to main. No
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

## 5. After v45

RS profiles over the LISP rest-of-tree classes (v46, the
v43→v44 pattern), then second passes for the remaining
first-pass family (policy rest-of-tree), cross-family
compositions, or new arbitrable ground. Training stays held
until Avinash says run it; $0 spend.
