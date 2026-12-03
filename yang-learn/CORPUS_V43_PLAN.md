# Corpus v43 plan — DEPTH tranche 41 (IV + SR/TE, IS-IS rest-of-tree)

Status: written 2026-12-03 BEFORE any v43 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v22/v23 gave IV/SR/TE/RS depth
to six scalar classes of `/native/router/isis`; v37–v42 then did
second passes over the crypto, SNMP and AAA rest-of-trees. This
tranche is the IS-IS second pass: the rest of the router IS-IS tree
the v22 plan never probed (576 wide pyang facts under
`/native/router/isis`, of which v22 used a handful). RS profiles
over this ground are deferred to v44 (the v41→v42 pattern). No
Codex gate. Corpus v1–v42 files are FROZEN. All v43 work lands as
new files: `gen_corpus_v43.py`, `corpus/parts_v43/`,
`corpus/instances_v43/`, `corpus/train_v43_additions.jsonl`,
`corpus/dev_v43_additions.jsonl`, `corpus/holdout_v43.jsonl`,
`corpus/BUILD_V43_LOG.md`, `corpus/manifest_v43_addendum.json`,
`verify_v43_holdout.py`, `verify_v43_iv.py`, `verify_v43_srte.py`
(+ `verify_v43_common.py`).

Method is v22's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v43_*.py`). PV is skipped (NO_RENDERER for IS-IS).

Baseline (verified 2026-12-03 by line count): corpus total
**84,235 train**, dev (incl. base) 3,720, holdouts total 4,600.
Coverage after v42 (strict, v3_coverage.py): **74,973 raw /
39,637 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,973 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 56 instances (28 candidate classes × bad/good). 23
classes arbitrated exactly as intended (bad value rejected with a
YangTypeError "not in range" / "expected enumeration" at the shown
node, good value accepted); 3 classes are NO-GO below. The
rotation takes 22 range classes (incl. two companion-bearing
specials) + 1 enumeration class.

GO range classes (all under `/native/router/isis`, presence
container `Cisco-IOS-XE-isis:isis`; type from pyang wide facts,
leaf must/when-free in every case):

- `priority` uint8 0..127 — 128 / −1 rejected at `/priority}`;
  0 / 64 valid.
- `maximum-paths` uint32 1..32 — 0 / 33 rejected; 1 / 16 valid.
- `adjacency/stagger/init-number` uint32 2..64 — 65 rejected at
  `/init-number}`; 10 valid.
- `prc-interval/interval` uint32 1..120 — 121 rejected; 60 valid.
- `prc-interval/initial-wait` uint32 1..120000 — 120001 rejected;
  5000 valid.
- `prc-interval/minimum-wait` uint32 1..120000 — 0 rejected;
  1000 valid.
- `lsp-fast-flooding/max-lsp-tx` uint32 33..5000 — 32 rejected;
  100 valid.
- `lsp-fast-flooding/remote-psnp-delay` uint32 1..10000 — 10001
  rejected; 500 valid.
- `distance/ip-distance/number` uint8 1..255 — 256 rejected;
  115 valid.
- `distance/clns-distance/number` uint8 1..255 — 0 rejected;
  120 valid.
- `update-queue-depth` uint32 1..2147483647 — 0 rejected;
  1000 valid.
- `skeptical/interval` uint16 0..1440 — 1441 rejected; 60 valid.
- `uloop-ribupdate/microloop/avoidance/rib-update-delay` uint32
  1..600000 — 600001 rejected; 5000 valid.
- `mpls/traffic-eng/scanner/interval` uint32 1..60 — 61
  rejected; 30 valid.
- `mpls/traffic-eng/scanner/max-flash/max-flash-value` uint32
  0..200 — 201 rejected; 100 valid.
- `redistribute/maximum-prefix/number` uint32 1..4294967295 —
  0 rejected; 1000 valid.
- `redistribute/maximum-prefix/threshold-value` uint32 1..100 —
  101 rejected; 75 valid.
- `redistribute/connected/metric` uint32 0..4261412864 —
  4261412865 rejected; 100 valid.
- `fast-reroute/tie-break/level-1/downstream` uint8 1..255 —
  256 rejected; 10 valid.
- `fast-reroute/ti-lfa/level-1/maximum-metric` uint32
  1..4294967295 — 0 rejected; 1000 valid.
- `set-sa-bit/intervals/maximum` uint32 1..3600 — 3601 rejected
  at `/maximum}`; 100 valid (states carry the companion leaves
  `start` 10 / `clear` 100, as probed).
- `distribute/link-state/link-state-only-levels/throttle`
  uint8 5..20 — 21 rejected; 10 valid (states carry the companion
  leaf `levels` level-1, as probed).

GO enumeration class:

- `area-password/encrypt` enumeration {0, 6} (JSON string form) —
  "7" rejected with "expected enumeration" at `/encrypt}`; "0"
  valid.

NO-GO classes (probed, excluded — never relabeled): the list
forms `metric/metrics`, `redistribute/eigrp`,
`redistribute/ospf` and `authentication/mode` — yangson reports
RawTypeError "expected array" for both bad and good object forms;
list-form classes are out of this tranche (the v41 duplicate-key /
list precedent would need keyed entries; not padded here).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v43 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **NETs**: train NETs are the v22 train NETs (train material,
  reused as companions only). Holdout NETs are NEW:
  49.0098.1000.0000.9801.00 / 49.0098.1000.0000.9802.00 — never in
  any train record (the generator asserts this on every train
  batch, and asserts the "49.0098" prefix likewise).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v43.py`: e.g. holdout priority bad 150, valid
  7 / 33; train priority bad 128 / 255, valid 0 / 127 / 64 / 100).
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v43 = IV + SR/TE on the reserved NET/values only, split
  field `held_out_v43`, verified zero prompt overlap against
  every v1–v42 train/dev file, holdout-v3–v42, bench v1 and test,
  in the generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v43** — IV + SR/TE from reserved material (§2).
2. **IV IS-IS rest** — the §1 classes, each with matched valid
   controls, two rounds over the train NET/value domains (round B
   range bads carry a NET companion so prompts stay distinct).
3. **SR/TE IS-IS rest** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit` as
   the apply-check): set / add / unset scenarios over the §1
   range classes.
4. **Finalize** — additions assembly, manifest_v43_addendum with
   strict coverage before/after, BUILD_V43_LOG completion, git
   freeze check on v1–v42 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V43_LOG.md entry → commit, direct to main. No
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

## 5. After v43

RS profiles over the IS-IS rest-of-tree classes (v44, the
v41→v42 pattern), then second passes for the remaining
first-pass families (LISP rest-of-tree, policy rest-of-tree) or
new arbitrable ground, per the loop's methodology judgment.
Training stays held until Avinash says run it; $0 spend.
