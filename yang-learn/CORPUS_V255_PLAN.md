# Corpus v255 plan — DEPTH tranche 252 (RS, LISP isis profiles)

Status: written 2026-12-13 BEFORE any v255 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v254 supplied IV/SR/TE depth
over the 42 isis-under-LISP GO classes of the v252 fresh probe and
explicitly deferred RS to this tranche (the v252→v253 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate
over one v254-ground range leaf, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v253 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v254 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-13, §1 — the v254 derivation re-run this run: exactly 42
classes, 24 range / 18 enumeration, 24 SR/TE-eligible, 0
PRE_EXCLUDED; all 24 chosen range paths present in the v254
classes() table AND in the v254 train/dev/holdout records,
ranges identical to the §1 values below, every class
must/when-free by the v254 class filter; derive_v255.py +
derive_out.txt in hidden_files/v255probe/).
Supply note: the v254 in-scope GO set carries **24 range classes**
(the other 18 GO classes are enumerations), so the standard
6-profile × 4-rule train shape is filled leaf-disjointly with
24 DISTINCT leaves — all 24 range leaves in scope (the v247/v251
pattern); no leaf is reused across profiles and no profile reuses
a leaf in two of its rules (the v23 guard, held in full). No pair
rules are authored in this tranche: all 24 train rules are
standalone cap/floor/multiple/exactly predicates, so the
leaf-disjoint accounting is exact (the v251 precedent). The 18
enumeration classes are NOT RS targets (RS predicates are
numeric, the v23–v253 precedent). Holdout profiles re-predicate
train leaves with different predicates, thresholds and question
values (the v23 precedent), so holdout prompts are disjoint from
train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v254 files are FROZEN. All v255 work lands as new
files: `gen_corpus_v255.py`, `corpus/parts_v255/`,
`corpus/train_v255_additions.jsonl`,
`corpus/dev_v255_additions.jsonl`, `corpus/holdout_v255.jsonl`,
`corpus/BUILD_V255_LOG.md`, `corpus/manifest_v255_addendum.json`,
`verify_v255_rs.py`, `verify_v255_holdout.py`,
`verify_v255_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **192,268 train**, dev 11,819,
holdouts total 37,039. Coverage after v254 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v254,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 24 RS-targeted range classes of the v254 `classes()` table
(derived 2026-12-13 with the repo venv python by running the
v254 generator's `classes()` derivation: exactly 42 classes,
24 range / 18 enumeration — matching the v254 plan §1 counts;
every path present in transparent form, type/range identical
to the v254 §1 values, `must=[]` / `when=[]` on every leaf by
the v254 class filter). Prompt nouns are digit-free shorthands
(the pair/verifier number-extraction lesson): the ipv6 subtree
is spelled "IP version six" in nouns, never with a digit.

- `/native/interface/LISP/isis/delay/normalize/interval` — uint32 1..16777215
- `/native/interface/LISP/isis/delay/normalize/offset` — uint32 1..16777215
- `/native/interface/LISP/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 1..4294967295
- `/native/interface/LISP/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 1..4294967295
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 1..255
- `/native/interface/LISP/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 1..255
- `/native/interface/LISP/isis/hello-multiplier-lan/hello-multiplier/value` — uint16 3..1000
- `/native/interface/LISP/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 1..4294967295
- `/native/interface/LISP/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 1..4294967295
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 1..255
- `/native/interface/LISP/isis/ipv6/tag` — uint32 1..4294967295
- `/native/interface/LISP/isis/priority/priority-list/value` — uint8 0..127
- `/native/interface/LISP/isis/remote-psnp-delay/number` — uint32 1..10000

NOT RS targets: the 18 enumeration classes of the v254 in-scope
set (RS predicates are numeric, the v23–v253 precedent), the
3 deferred ipv6-subtree (interface-level, not isis/ipv6) GO
classes of the v252 probe (they keep their deferred status for
their own later tranche, the v93 pattern) and the 22 NO-GO
classes of the v252 plan §1, excluded at plan time there.

Predicate vocabulary (v179 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P925/P926 v253
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P926; v254 authored no RS profiles). v255
train = **P927–P932**; v255 holdout = **P933/P934** (reserved —
never in any train/dev record; the generator asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total):

- **P927 LISP isis delay standard**: (1) delay normalize
  interval cap 1000000; (2) delay normalize offset floor 100;
  (3) TI-LFA protection maximum-metric multiple of 5;
  (4) TI-LFA maximum-metric exactly 1000.
- **P928 LISP isis tie-break standard**: (1) tie-break
  downstream cap 200; (2) tie-break linecard-disjoint floor
  100; (3) tie-break lowest-backup-path-metric multiple of 5;
  (4) tie-break node-protecting exactly 100.
- **P929 LISP isis tie-break path standard**: (1) tie-break
  primary-path cap 200; (2) tie-break secondary-path floor 50;
  (3) tie-break srlg-disjoint multiple of 10; (4) hello-multiplier
  value exactly 500.
- **P930 LISP isis six ti-lfa standard**: (1) IP version six
  TI-LFA protection maximum-metric cap 2000000; (2) IP version
  six TI-LFA maximum-metric floor 1000; (3) IP version six
  tie-break downstream multiple of 5; (4) IP version six
  tie-break linecard-disjoint exactly 100.
- **P931 LISP isis six tie-break standard**: (1) IP version six
  tie-break lowest-backup-path-metric cap 200; (2) IP version
  six tie-break node-protecting floor 100; (3) IP version six
  tie-break primary-path multiple of 10; (4) IP version six
  tie-break secondary-path exactly 50.
- **P932 LISP isis misc standard**: (1) IP version six
  tie-break srlg-disjoint cap 150; (2) IP version six tag floor
  100000; (3) priority value multiple of 5; (4) remote PSNP
  delay number exactly 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P933 LISP isis holdout standard**: (1) delay normalize
  interval multiple of 1000; (2) tie-break downstream floor 50;
  (3) hello-multiplier value cap 800; (4) priority value
  exactly 64.
- **P934 LISP isis holdout strict standard**: (1) TI-LFA
  protection maximum-metric floor 500000; (2) IP version six
  tag multiple of 100; (3) remote PSNP delay number cap 5000;
  (4) tie-break primary-path exactly 200.

Leaf accounting: train rules touch 24 leaf-slots over the 24
distinct range leaves — every range leaf in the v254 supply
appears exactly once across the train profiles. Holdout rules
touch 8 further leaf-slots over 8 distinct leaves, each with a
different predicate and threshold from its train rule.
Within-profile leaf-disjointness holds for all eight profiles
(4 distinct leaves each; no pair rules in this tranche).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v255** — RS from P933/P934 only, split
   `held_out_v255`, zero prompt overlap against every v1–v254
   file, gated in-generator.
2. **RS LISP isis** — profiles P927–P932 (part `rs_lispisis`).
3. **Finalize** — additions assembly, manifest_v255_addendum
   with strict coverage before/after, BUILD_V255_LOG
   completion, git freeze check on v1–v254 files.

Split quota: RS tranches v23–v253 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V255_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

Generator: `gen_corpus_v255.py` (adapted from
gen_corpus_v253.py; disclosed adaptations: scope LISP
interface-native → LISP isis, version v253 → v255 throughout,
supply v252 → v254, profile ids P919–P924/P925/P926 →
P927–P932 train / P933/P934 holdout, part name rs_lisp →
rs_lispisis, profile functions _rs_profiles253/
_rs_profiles_holdout253 → _rs_profiles255/
_rs_profiles_holdout255, the path/noun table extended from
the 9 LISP interface-native leaves to the 24 LISP isis range
leaves of §1, the six train and two holdout profiles
re-authored over those leaves per §2 (standalone predicates
only, no pair rules — the v251 pattern), finalize base-file
set extended through v254, coverage dir v253cov → v255cov,
tranche 250 → 252, RS precedent lists extended through v253,
and the finalize blocker text updated for the v254 tranche
(42 isis GO classes built in v254) plus the PCS_PARENT_MUST
blocker carried since v235).
The adapted generator is diffed against gen_corpus_v253.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile
changes above.
Verifiers: `verify_v255_common.py`, `verify_v255_holdout.py`,
`verify_v255_rs.py` (adapted from the v253 verifiers, same
token changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 22 NO-GO LISP classes of the
  v252 probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v255

With v255 the LISP isis ground has full IV/SR/TE/RS depth over
the v252 probe map (RS over all 24 in-scope range leaves).
What remains: the deferred LISP ipv6 subtree (3 GO classes) in
its own IV/SR/TE and RS tranches, then the other remaining
non-reserved single-level interface list types (Multilink,
Vif, overlay and smaller types, same method), cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface ground. This
tranche launches NO training; v255 records land in later
snapshots.
