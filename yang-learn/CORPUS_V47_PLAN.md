# Corpus v47 plan — DEPTH tranche 45 (IV + SR/TE, policy rest-of-tree)

Status: written 2026-12-03 BEFORE any v47 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v26 gave IV/SR/TE depth to 39
classes of `/native/policy` (class-map/policy-map first pass), v27
added policy RS. This tranche is the policy second pass: the rest
of the policy tree — scalar range/enumeration/length/pattern
classes v26 §1 did NOT use (every v26 §1 class is EXCLUDED here).
RS profiles over this ground are deferred to v48 (the v45→v46
pattern). No Codex gate. Corpus v1–v46 files are FROZEN. All v47
work lands as new files: `gen_corpus_v47.py`,
`corpus/parts_v47/`, `corpus/instances_v47/`,
`corpus/train_v47_additions.jsonl`,
`corpus/dev_v47_additions.jsonl`, `corpus/holdout_v47.jsonl`,
`corpus/BUILD_V47_LOG.md`, `corpus/manifest_v47_addendum.json`,
`verify_v47_holdout.py`, `verify_v47_iv.py`, `verify_v47_srte.py`
(+ `verify_v47_common.py`).

Method is v26/v45's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v47_*.py`). PV is skipped (NO_RENDERER for policy).

Baseline (verified 2026-12-03 by line count): corpus total
**85,587 train**, dev (incl. base) 3,822, holdouts total 5,051.
Coverage after v46 (strict, v3_coverage.py): **74,981 raw /
39,645 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,981 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Candidate supply: the wide pyang facts under `/native/policy`
(transparent paths) with a range, enumeration, length or pattern
type and no must/when complication on the leaf itself — 318
candidates after excluding every class v26 §1 used. Probed with
`validate_instances.py` / `gen_corpus.run_validator` (yangson,
scoped library, unmodified), 92 instances over 46 candidate
classes in four rounds. **43 classes arbitrated exactly as
intended** (bad value rejected at the leaf node, good value
accepted); 3 classes were NO-GO in every constructible form
(§1, end). Class-map entries always carry name + prematch;
policy-map event entries carry type control, as in v26.

GO classes — class-map match (`/native/policy/class-map/match`,
entry carries prematch unless noted):

- `authorization-failure` leaf-list enumeration
  {domain-change-failed, linksec-failed, tunnel-return}:
  ["bogus"] → YangTypeError at `/authorization-failure[`;
  ["linksec-failed"] valid.
- `authorizing-method-priority/greater-than` leaf-list uint8
  1..254: [0] → YangTypeError at `/greater-than[`; [100] valid.
- `authorizing-method-priority/less-than` leaf-list uint8
  1..254: [255] → YangTypeError at `/less-than[`; [100] valid.
- `current-method-priority/equal` leaf-list uint8 1..254: [0]
  → YangTypeError at `/equal[`; [100] valid.
- `current-method-priority/greater-than` leaf-list uint8
  1..254: [255] → YangTypeError at `/greater-than[`; [100]
  valid.
- `current-method-priority/less-than` leaf-list uint8 1..254:
  [0] → YangTypeError at `/less-than[`; [100] valid.
- `access-group/index_list` leaf-list union {uint16 1..199,
  uint16 1300..2699}: [200] → RawTypeError at `/index_list/`
  ("expected union value"); [150] valid.
- `access-group/input/index` uint32 1..2799 (choice form; full
  path `.../access-group/input/input-choice/index/index`): 0 →
  YangTypeError at `/input/index}`; 100 valid.
- `access-group/output/index` uint32 1..2799 (choice form):
  2800 → YangTypeError at `/output/index}`; 100 valid.
- `destination-address/mac` leaf-list yang:mac-address
  pattern: ["not-a-mac"] → YangTypeError at `/mac[`;
  ["00:11:22:33:44:55"] valid.
- `identity/source/user` leaf-list string length 1..255:
  [256 chars] → YangTypeError at `/user[`; ["alice"] valid.
- `identity/source/user-group` leaf-list string length 1..255:
  [256 chars] → YangTypeError at `/user-group`; ["admins"]
  valid.
- `ip/dscp` leaf-list union {uint8 0..63, dscp enum}: [64] →
  RawTypeError at `/dscp/`; [46] valid.
- `ip/precedence` leaf-list union {uint8 0..7, enum}: [8] →
  RawTypeError at `/precedence/`; [5] valid.
- `ip/rtp/port1` uint16 2000..65535 — `rtp` is a LIST keyed by
  (port1, port2); entry {port1 1999, port2 2000} → YangTypeError
  at `/port1}`; {2000, 2001} valid. IV-only (list keys).
- `ip/rtp/port2` uint16 0..16383 — entry {port1 2000,
  port2 16384} → YangTypeError at `/port2}`; {2000, 16383}
  valid. IV-only (list keys).
- `ipv6-address-list` leaf-list inet:ipv6-address pattern:
  ["not-an-ipv6"] → YangTypeError at `/ipv6-address-list[`;
  ["2001:db8::1"] valid.
- `join-time-of-day/start-time` ios hhmm pattern — the leaf is
  a LIST key (join-time-of-day entries are keyed by start-time
  + end-time) and the pattern requires the colon form:
  entry {start-time "25:00", end-time "23:59"} → YangTypeError
  at `/start-time}`; {"12:30", "23:59"} valid. IV-only.
- `join-time-of-day/end-time` ios hhmm pattern: entry
  {start-time "12:30", end-time "99:99"} → YangTypeError at the
  end-time node (same hhmm type as start-time, probed via the
  start-time pair in round 4); {"12:30", "23:59"} valid.
  IV-only.
- `mac-address-list` leaf-list cisco-mac-address pattern —
  the DOTTED form arbitrates: ["not-a-mac"] → YangTypeError at
  `/mac-address-list[`; ["0011.2233.4455"] valid (the colon
  form "00:11:22:33:44:55" is rejected by this pattern —
  NO-GO form, never generated).
- `oui-list` leaf-list cisco-mac-address pattern (dotted):
  ["not-a-mac"] → YangTypeError at `/oui-list[`;
  ["0011.2233.4455"] valid.
- `mpls/experimental/topmost` leaf-list uint8 0..7: [8] →
  YangTypeError at `/topmost[`; [7] valid.
- `packet/length/max` uint16 1..2000: 0 → YangTypeError at
  `/length/max}`; 2000 valid.
- `packet/length/min` uint16 1..2000: 2001 → YangTypeError at
  `/length/min}`; 100 valid.
- `packet-tag/packet-tag/pak-type` uint8 1..8 — packet-tag
  entries are keyed by (pak-type, pak-value, pak-mask) and
  carry all three: {9, 100, 255} → YangTypeError at
  `/pak-type`; {8, 100, 255} valid. IV-only (list keys).
- `packet-tag/packet-tag/pak-value` uint32 0..65535:
  {4, −1, 255} → YangTypeError at the pak-value node;
  {4, 100, 255} valid. IV-only.
- `packet-tag/packet-tag/pak-mask` uint32 0..65535:
  {4, 100, 65536} → YangTypeError at the pak-mask node;
  {4, 100, 255} valid. IV-only.
- `port-type-list` leaf-list enumeration {dot11-port, l2-port,
  l3-port}: ["bogus"] → YangTypeError at `/port-type-list[`;
  ["l3-port"] valid.
- `vlan/inner` leaf-list union {uint16 1..4094, string}: [0] →
  RawTypeError at `/inner/`; [100] valid.

GO classes — class-map no-match (`/native/policy/class-map/
no-match`, a sibling container of match on the same entry):

- `sgt-name` leaf-list uint16 2..65519: [1] → YangTypeError at
  `/sgt-name[`; [100] valid.
- `session-type-name` leaf-list enumeration {wired, wireless}:
  ["satellite"] → YangTypeError at `/session-type-name[`;
  ["wired"] valid.
- `eap-type` leaf-list enumeration {fast, gtc, leap, md5,
  mschapv2, peap, tls}: ["bogus"] → YangTypeError at
  `/eap-type[`; ["peap"] valid.

GO classes — policy-map event (`/native/policy/policy-map/
event`, entry keyed by event-type, class-number entries keyed
by number, action-number entries keyed by number):

- `event-type` enumeration {aaa-available, …, session-started,
  …, violation} (list key): "bogus-event" → YangTypeError at
  `/event-type}`; "session-started" valid.
- `match-type` enumeration {match-all, match-first}: "bogus" →
  YangTypeError at `/match-type}`; "match-all" valid.
- `class-number/action-number/number` uint8 1..254: 0 →
  YangTypeError at `/number}`; 100 valid.
- `class-number/action-number/authenticate/using/retries`
  uint8 1..5: 6 → YangTypeError at `/retries}`; 3 valid.
- `class-number/action-number/authenticate/using/retry-time`
  uint16 0..65535: 65536 → YangTypeError at `/retry-time}`;
  100 valid.
- `class-number/action-number/authenticate/using/priority`
  uint8 1..254: 0 → YangTypeError at `/priority}`; 100 valid.
- `class-number/action-number/authenticate/using/method`
  enumeration {dot1x, mab, webauth}: "bogus" → YangTypeError
  at `/method}`; "mab" valid.
- `class-number/action-number/authentication-restart` uint16
  1..65535: 0 → YangTypeError at `/authentication-restart}`;
  100 valid.
- `class-number/action-number/set-timer/value` uint16
  0..65535: 65536 → YangTypeError at `/value}`; 100 valid.
- `class-number/action-number/set-domain` enumeration {data,
  voice, switch}: "bogus" → YangTypeError at `/set-domain}`;
  "data" valid.
- `class-number/action-number/terminate-config` enumeration
  {dot1x, mab, webauth}: "bogus" → YangTypeError at
  `/terminate-config}`; "dot1x" valid.

NO-GO classes (probed, excluded — never relabeled):

- `ip/rtp` in CONTAINER form: `rtp` is a list — the container
  shape is a RawTypeError ("expected array"). The class is
  generated in list form only (GO above).
- `join-time-of-day` in bare-string / single-key form: entries
  are keyed by start-time + end-time, so a single-key entry is
  a SchemaError ("list-key-missing"); the no-colon value form
  ("1230") is rejected by the hhmm pattern even for valid
  times. Generated only as full keyed entries with colon-form
  values (GO above).
- `packet-tag` in partial-key form: entries missing any of
  (pak-type, pak-value, pak-mask) are a SchemaError
  ("list-key-missing"). Generated only with all three keys
  (GO above).
- `mac-address-list` / `oui-list` colon form: rejected by the
  cisco-mac-address pattern; dotted form only (GO above).
- Carried from v26 §1, still NO-GO: the bare queue-limit
  action and the container form of match/service.
- The remaining ~272 unprobed candidates (deep application/*
  vendor-conf enumerations, match/not/* mirrors, police/*
  action subtrees whose leaves carry action-type whens) stay
  unprobed headroom, not padded into this tranche.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v47 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train class-maps CM-CORE / CM-EDGE, policy-maps
  PM-CORE / PM-EDGE (the v26 TRAIN names — train material,
  reused as state companions only). Holdout names are NEW,
  disjoint from v26/v27's reservations AND from train:
  CM-HOLDOUT47 / PM-HOLDOUT47 — the string "HOLDOUT47" never
  appears in any train/dev record (the generator asserts this
  on every train batch; v26's bare "HOLDOUT" marker is NOT
  used as the v47 marker because v26 holdout names are a
  different reservation).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v47.py`: e.g. holdout mpls topmost bad [9],
  valid [3]; train bad [8], valid [0, 5, 7]; holdout packet
  length max bad 2001, valid 777; train bad 0 / 2001 by class,
  valid 1 / 2000 / 100 / 500). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v47 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v47`, verified zero prompt overlap
  against every v1–v46 train/dev file, holdout-v3–v46, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v47** — IV + SR/TE from reserved material (§2).
2. **IV policy rest** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B bads carry a companion leaf so prompts stay
   distinct).
3. **SR/TE policy rest** — paired state_reconstruction /
   typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset
   scenarios over the §1 plain classes (the list-keyed classes
   — rtp port1/port2, join-time-of-day, packet-tag — and the
   event-type / action-number key classes are IV-only here —
   their SR/TE shapes need keyed-entry edits, the v45
   list-form precedent; disclosed, not padded).
4. **Finalize** — additions assembly, manifest_v47_addendum
   with strict coverage before/after, BUILD_V47_LOG completion,
   git freeze check on v1–v46 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V47_LOG.md entry → commit, direct to main. No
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
  train (hard rule).

## 5. After v47

RS profiles over the policy rest-of-tree classes (v48, the
v45→v46 pattern), then cross-family compositions or new
arbitrable ground. Training stays held until Avinash says run
it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
