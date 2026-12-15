# Corpus v296 plan — DEPTH tranche 293 (RS, ospfv3-under-GigabitEthernet profiles, FIFTH pass, FINAL pass over the eligible supply)

Status: written 2026-12-14 BEFORE any v296 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v295 completed the FOURTH RS
pass over the v95 ospfv3-under-GigabitEthernet supply (RS depth over
96 of its 99 range classes cumulatively). This tranche is the FIFTH
and FINAL RS pass over that supply: it RS-targets ALL 3 range
classes that remain eligible under the established selection rule,
disjoint from the v96+v293+v294+v295 passes by construction
(machine-checked in the derivation, §1). After this tranche the
eligible RS supply of the v95 ospfv3-under-GigabitEthernet tree is
EXHAUSTED under the selection rule (the remaining 4 classes are the
enumeration classes, which keep their v95 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v95-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v295 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v95 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v95 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v95 derivation; all
3 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v95 train/dev/holdout records, none among the 96
v96+v293+v294+v295 RS leaves, and the 3 are exactly ALL the eligible
classes remaining in table order after the v295 selection under
the selection rule — machine-checked in derive_v296.py +
derive_out.txt in hidden_files/v296probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v295): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedence-value
precedents).
SHAPE (disclosed, following the v290 final-partial precedent —
the shape follows the supply, no leaf is reused to pad the
tranche to the standard 360 and no ineligible leaf is admitted
to fill it): 3 distinct leaves fill one 3-rule train profile, so
this tranche is 3 rules × 15 questions = 45 RS records (not the
standard 360), and the holdout is likewise 1 profile × 3 rules
× 15 = 45 records (not 120). Every profile targets DISTINCT
leaves within itself (the v23 guard); the single train profile
does. No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the v271
precedent). The holdout profile re-predicates all 3 train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate. No
Codex gate.
Corpus v1–v295 files are FROZEN. All v296 work lands as new
files: `gen_corpus_v296.py`, `corpus/parts_v296/`,
`corpus/train_v296_additions.jsonl`,
`corpus/dev_v296_additions.jsonl`, `corpus/holdout_v296.jsonl`,
`corpus/BUILD_V296_LOG.md`, `corpus/manifest_v296_addendum.json`,
`verify_v296_rs.py`, `verify_v296_holdout.py`,
`verify_v296_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **206,469 train**, dev 13,125,
holdouts total 41,747. Coverage after v295 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v95,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

3 range classes selected from the v95 `classes()` table (the
v95 derivation re-run 2026-12-14: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v95 class filter, all 3 present in the v95
records, none among the 96 v96+v293+v294+v295 RS leaves, and the 3 are
exactly all the eligible classes remaining in table order
after the v295 selection under the selection rule above —
machine-checked in derive_v296.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under `/native/interface/GigabitEthernet/ospfv3`.

- `process-id/retransmit-interval` — uint32 range 1..65535
- `process-id/transmit-delay` — uint32 range 1..65535
- `transmit-delay` — uint32 range 1..65535

NOT RS targets in this tranche: all 4
enumeration classes of the v95 GO set; they keep their v95
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v93 probe
(and the full 64-class Gi NO-GO set) stay excluded at plan
time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1143/P1144 v295
holdout — verified by a corpus-wide profile-id scan in
derive_v296.py, highest in use = P1144).
v296 train = **P1145**; v296 holdout = **P1146**
(reserved — never in any train/dev record; the generator
asserts this).
Train profile (1 × 3 rules × 15 = 45 total). Leaf letters in
§1 order: A = process ospfv3 retransmit-interval, B = process
ospfv3 transmit-delay, C = ospfv3 transmit-delay.

- **P1145 ospfv3 process interval final pass standard**: (1) A cap
  60000; (2) B floor 1000; (3) C multiple of 1000.

Holdout profile (1 × 3 rules × 15 = 45 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1146 ospfv3 holdout final pass standard**: (1) A floor
  500; (2) B cap 50000; (3) C exactly 2000.

Leaf accounting: train rules touch 3 leaf-slots over 3
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 3 further leaf-slots over the same 3 train leaves,
each with a different predicate and threshold from its train
rule. The 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v296** — RS from P1146 only, split
   `held_out_v296`, zero prompt overlap against every v1–v295
   file, gated in-generator.
2. **RS ospfv3-under-GigabitEthernet** — profile P1145
   (part `rs_gi`).
3. **Finalize** — additions assembly, manifest_v296_addendum
   with strict coverage before/after, BUILD_V296_LOG
   completion, git freeze check on v1–v295 files.

Split quota: the v290 final-partial precedent sets the RS split
quota to the rule count (4 rules → quota 4, realized train 55 /
dev 5); this tranche keeps that rule with 3 rules → quota 3, so
the realized split is expected to be train 40 /
dev 5 regardless of hash order (scenario groups are 5-question
blocks; the first group in hash order fills the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V296_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v296.py` (adapted from
gen_corpus_v295.py; disclosed adaptations: version v295 → v296
throughout, profile ids P1137–P1142/P1143/P1144 → P1145 train /
P1146 holdout, the 24 v295 source paths replaced with the
3 final-pass range-class paths of §1 and the §2 profile
design authored for those ranges, RS split quota 24 → 3,
finalize base-file set
extended through v295, coverage dir v295cov → v296cov, tranche
292 → 293, RS precedent lists extended through v295, the
finalize blocker text updated for the ospfv3-under-GigabitEthernet
fifth/final RS pass). The adapted generator is diffed against
gen_corpus_v295.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply/shape changes above.
Verifiers: `verify_v296_common.py`, `verify_v296_holdout.py`,
`verify_v296_rs.py` (adapted from the v295 verifiers, same token
changes, with the RS verifier's profile set {P1145} and
the holdout verifier's {P1146}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v270 probe,
  the 34 NO-GO classes of the v272 probe, and the 55 NO-GO
  classes of the v280 companion probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): RESOLVED for
  Port-channel-subinterface by the v280 companion-state
  extension; remains in force for L2LISP-subinterface and
  MFR-subinterface, whose companion parents are reserved
  holdout lists, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
