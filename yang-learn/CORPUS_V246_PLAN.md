# Corpus v246 plan — DEPTH tranche 243 (IV + SR/TE, /native/interface/Serial, all subtrees)

Status: written 2026-12-12 BEFORE any v246 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v245 completed the ucse tree
on the v242 probe map and named the next frontier: the other
remaining non-reserved single-level interface list types (Serial,
vmi, LISP, Multilink, Vif, overlay and smaller types). The inventory
check for this tranche (2026-12-12, wide load) found Serial the
largest of those (898 wide facts) and NOT one of the twenty-nine
reserved holdout lists (v21 plan §2, NO_TRAIN_LISTS21 in
gen_corpus_v21.py — re-verified 2026-12-12: Serial is not in the
set; the set is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF,
BDI, Bundle, Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
Serial is a single-level list keyed by `name` whose subtree shape
matches the established v174/v242 generator pattern (the v174
Cellular all-subtrees pattern, with the v93/v242 string-name
contexts). Unlike the Ethernet-like types, the Serial slice is
small (35 candidates, §1), so this tranche scopes the WHOLE Serial
tree in one pass — there are no large protocol subtrees to defer
(its ip subtree is router-ospf only on the probe map, its ipv6
subtree is nd/flow only; no ospfv3/isis subtrees exist under Serial
on the probe map). RS over these classes is deferred to v247
(the v174→v175 pattern).
Serial is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216/v226/v236/v242.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,710 / dev 11,476 / holdouts 35,957; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-12)

Probe: `probe_v246.py` in the goal's hidden_files/v246probe/ — the
v242-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Serial), the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v246_result.json in
hidden_files/v246probe/):

- Serial slice: **35 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **28 GO / 7 NO-GO** (70 instances; drops 14 —
  node-mismatch 4, verdict 7, class 3).
- GO by subtree: ip 17, ipv6 3, backup 3, uplink-extension 3,
  xconnect 2. Of the 28 GO classes (26 range / 2 enumeration),
  **20 are SR/TE-eligible** (not key-target, no choice/case
  ancestor, not a single-member enumeration) and **8 are
  IV-only** — 6 are choice-ancestor interface-reference leaves
  (the backup/interface and uplink-extension/interface
  CEM-ACR/Loopback/MFR choice variants), 1 is the key-target
  class (ip/router-ospf message-digest-key id) and 1 is the
  choice-ancestor ospf ttl-security hops class.
- NO-GO (7): ip/flow/monitor-new/direction,
  ip/flow/monitor-new/subtraffic,
  ipv6/flow/monitor-new/direction,
  ipv6/flow/monitor-new/subtraffic, ipv6/nd/ns-interval,
  ipv6/nd/reachable-time, ipv6/nd/router-preference.

**Scope of this tranche: all 28 GO classes** (26 range / 2
enumeration; 20 SR/TE-eligible). No deferrals — the whole
Serial tree is in scope. The 7 NO-GO classes are excluded at
plan time in the generator (NO_GO set). Scoped library
UNMODIFIED (B1 stands). Note, disclosed: the many Serial
subtrees whose classes never reached the probe (storm-control,
ppp, standby and the rest, and the direct leaves such as mtu /
delay / transmitter-delay) are absent because their leaves fail
the candidate filter or their defining modules are not in the
scoped yangson library, the same B1-class limitation as before;
they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is a
**string** (re-verified 2026-12-12: /native/interface/Serial/name,
type string, Cisco-IOS-XE-interfaces — the v242 probe's instances
carry `"name": "1/0/1"` and arbitrated GO, the v93 pattern).
Train contexts: Serial names **1/0/1, 1/0/2, 1/0/3**
(VARIANT_CTXS rotation; pid/ip dummy fields carried for non-name
list keys). Holdout context: name **1/0/24** ONLY — never in any
train record (asserted in-generator by the `1/0/24` marker
check), with holdout IP 10.246.0.1 (new for v246; the v242
10.242.0.1 pool is not reused) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file
is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/0/1 etc.) coincide with the
v93–v245 string-named tranches' names, but every prompt carries
the Serial list key and full Serial path, so no prompt can collide
with a v93–v245 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v174/v242 method, unchanged)

- IV over all 28 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 20 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v242 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v246_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v246.py` (adapted from gen_corpus_v242.py;
disclosed adaptations: scope ucse → Serial, scope mode
interface-native-with-deferred-protocol-subtrees → the whole
Serial tree (DEFERRED_SUBTREES emptied, SCOPE comment updated —
the v174 all-subtrees pattern), NO_GO set replaced with the 7
v246-probe Serial NO-GO classes, class-count assertions 68/37 →
28/20, part names iv_ucse/srte_ucse → iv_serial/srte_serial,
holdout IP 10.242.0.1 → 10.246.0.1, finalize base-file set
extended through v245, probe references v242 → v246, RS deferral
v243 → v247, tranche 239 → 243, coverage dir v242cov → v246cov,
key-type texts updated to Serial's string name).
The adapted generator is diffed against gen_corpus_v242.py
(normalizing the renamed tokens) before any generation: only
intended differences, plus the DEFERRED removal above.
Verifiers: `verify_v246_common.py`, `verify_v246_holdout.py`,
`verify_v246_iv.py`, `verify_v246_srte.py` (adapted from the
v242 verifiers, same token changes; part names updated).

Corpus v1–v245 files are FROZEN. All v246 work lands as new
files: `gen_corpus_v246.py`, `corpus/parts_v246/`,
`corpus/instances_v246/`, `corpus/train_v246_additions.jsonl`,
`corpus/dev_v246_additions.jsonl`, `corpus/holdout_v246.jsonl`,
`corpus/BUILD_V246_LOG.md`, `corpus/manifest_v246_addendum.json`,
`verify_v246_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 7 NO-GO Serial classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v246

With v246 the Serial tree has IV/SR/TE depth over the v246 probe
map (28 GO classes) — Serial is the nineteenth interface type
opened. RS profiles over these classes follow in v247. What
remains after that: the other remaining non-reserved
single-level interface list types (vmi, LISP, Multilink, Vif,
overlay and the smaller types, same method; the subinterface
types carry the v235 PCS_PARENT_MUST risk), cross-family
compositions, a planned companion-state methodology extension
for the Port-channel-subinterface ground, or the held B1
library extension. Training stays held until Avinash says run
it in chat; v246 records land in later snapshots.
