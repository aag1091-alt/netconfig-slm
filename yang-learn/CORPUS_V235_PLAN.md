# Corpus v235 plan — DEPTH tranche 232 (IV + SR/TE, /native/interface/Port-channel-subinterface, interface-native subtrees) — PROBE-STOPPED, NO GENERATION

Status: written 2026-12-11 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing
direction as clarified 2026-12-02: dataset generation runs freely
(the ONLY thing held is model TRAINING — $0 spend, no paid jobs, no
Hugging Face publishing); when path-meaning breadth is exhausted,
proceed into IV/SR/TE/RS DEPTH tranches by the established method.
Codex acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v234 completed the Loopback map and named
the next frontier: **the remaining non-reserved interface list type
Port-channel-subinterface**, deferred since v216 for its nested
two-level list shape
(/native/interface/Port-channel-subinterface/Port-channel/...).
This tranche was scoped as the v226 pattern for that list type:
IV + SR/TE depth, interface-native subtrees only, RS deferred to
v236.

**Outcome: PROBE-STOPPED before any generation (see §1). No v235
records exist; corpus totals and coverage are unchanged. This plan
and corpus/BUILD_V235_LOG.md are the tranche's only artifacts.**

Step 1 — reservation check (PASSED): Port-channel-subinterface is
NOT one of the twenty-nine reserved holdout lists (NO_TRAIN_LISTS21
in gen_corpus_v21.py, re-verified on disk 2026-12-11: the set is
AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright — no
Port-channel-subinterface, no Port-channel). No reserved pool was
touched.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 185,437 / dev 11,094 / holdouts 34,889; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal) —
unchanged by this tranche.

## 1. Yangson arbitration probe (run pre-generation, 2026-12-11) — 0 GO, BLOCKER FOUND

Probe: `probe_v235.py` in the goal's hidden_files/v235probe/ — the
v226 probe adapted only by the list-type name
(Port-channel-subinterface), the version references and the output
directory; one valid + one bad instance per class, yangson verdicts
only, scoped library UNMODIFIED. Schema facts (pyang wide load):
`Port-channel-subinterface` is a CONTAINER (module
Cisco-IOS-XE-interfaces); the nested list is `Port-channel` inside
it, keyed by `name`, a string whose pattern is
`[1-9][0-9]*\.[1-9][0-9]*` (e.g. "1.1").

- Run 1 (probe_out.txt, context name "1/0/1" carried from the v226
  probe): **340 candidates, 0 PRE_EXCLUDED, 680 instances —
  GO 0 / NO-GO 340.**
- Run 2 (probe_out2.txt): the context name was corrected to "1.1",
  conforming to the key pattern (the v226-precedent class of fix:
  the context key value must fit the list key's type — Loopback
  needed integer names for its uint32 key). Result IDENTICAL:
  **GO 0 / NO-GO 340**; drops 669/680 (verdict 340 — every valid
  instance judged invalid; node-mismatch 310; class 19).

Diagnosis (hidden_files/v235probe/DIAGNOSIS.md): the standalone
yangson validator on a valid probe instance returns
`SemanticError` at
`/native/interface/Port-channel-subinterface/Port-channel[name="1.1"]/name`
— **must-violation: "To create a Port-channel subinterface, the
Port-channel interface needs to be created 1st; vice versa for
delete."** The must sits on the subinterface list's KEY leaf and
references the sibling parent list `/native/interface/Port-channel`:
a cross-tree must. The established chain-driven builder constructs
states containing only the target leaf's ancestor chain, never that
sibling entry, so **no chain-only instance for any of the 340
classes can validate** — valid instances all fail on the key's
must, and bad instances fail at that node instead of the target
leaf (the 310 node-mismatch drops).

Confirmation that the diagnosis is exact: the identical instance
plus a companion parent entry
`/native/interface/Port-channel/Port-channel[name=1]`
(must_companion_test.json in hidden_files/v235probe/) validates
**Valid**. The classes are therefore arbitrable in principle, but
only with a companion-state construction the established method
does not perform.

## 2. Why this stops the tranche (precedent, not improvisation)

This is the VRF_DEF_MUST blocker class, carried unchanged in every
plan since it was named: a cross-tree must that requires an extra
subtree (there, a full /native/vrf definition for ip/route/vrf
variants) puts the ground out of IV/SR/TE scope under the
established method — the project has never engineered around a
cross-tree must mid-tranche, and the SR/TE transparent applier and
preserved-path accounting are likewise defined over chain-only
states. Building companion-state construction is a methodology
change for a deliberate future tranche (or Codex coordination), not
an hourly-run improvisation. Per the tranche's stop rule — probe
yields 0 GO interface-native classes under the established method —
generation STOPPED: no generator was written, no holdout was
reserved, no records were generated, dropped, or relabeled, and the
scoped yangson library is UNMODIFIED (B1 stands).

## 3. Blockers

- **B1 (library)**: unchanged; library unmodified.
- **VRF_DEF_MUST**: unchanged (out of scope).
- **NO_RENDERER**: unchanged.
- **NEW — PCS_PARENT_MUST**: every class under
  /native/interface/Port-channel-subinterface/Port-channel/ is
  un-arbitrable with chain-only states because the list key leaf
  `name` carries a cross-tree must requiring the companion parent
  entry /native/interface/Port-channel/Port-channel[name=<parent>]
  in the same instance. 340 candidates probed, 0 GO. A future
  tranche could arbitrate this ground only by adopting
  companion-state construction (parent entry added to every state,
  with matching SR/TE edit/preserved-path semantics) as a planned
  methodology extension.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule); none were touched here.

## 4. After v235

Corpus unchanged: train 185,437 / dev 11,094 / holdouts 34,889;
coverage 75,189 raw / 39,775 normalized (97.6% of goal). With
Port-channel-subinterface blocked on PCS_PARENT_MUST, the
remaining frontier is cross-family compositions, a planned
companion-state methodology extension for the Port-channel-
subinterface ground (340 candidate classes — the largest remaining
non-reserved interface ground), or the held B1 library extension.
Training stays held until Avinash says run it in chat; this tranche
spent $0, launched no training, and published nothing to Hugging
Face.
