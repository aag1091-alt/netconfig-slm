# Corpus v303 plan — DEPTH tranche 300 (RS, ospfv3-under-TenGigabitEthernet profiles, FIFTH pass, FINAL pass over the eligible supply)

Status: written 2026-12-15 BEFORE any v303 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v302 completed the FOURTH RS
pass over the v106 ospfv3-under-TenGigabitEthernet supply (RS depth over
96 of its 99 range classes cumulatively). This tranche is the FIFTH
and FINAL RS pass over that supply: it RS-targets ALL 3 range
classes that remain eligible under the established selection rule,
disjoint from the v107+v300+v301+v302 passes by construction
(machine-checked in the derivation, §1). After this tranche the
eligible RS supply of the v106 ospfv3-under-TenGigabitEthernet tree is
EXHAUSTED under the selection rule (the remaining 4 classes are the
enumeration classes, which keep their v106 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v106-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v302 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v106 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v106 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v106 derivation; all
3 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v106 train/dev/holdout records, none among the 96
v107+v300+v301+v302 RS leaves, and the 3 are exactly ALL the eligible
classes remaining in table order after the v302 selection under
the selection rule — machine-checked in derive_v303.py +
derive_out.txt in hidden_files/v303probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v302): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedence-value
precedents).
SHAPE (disclosed, following the v290/v296 final-partial precedent —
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
Corpus v1–v302 files are FROZEN. All v303 work lands as new
files: `gen_corpus_v303.py`, `corpus/parts_v303/`,
`corpus/train_v303_additions.jsonl`,
`corpus/dev_v303_additions.jsonl`, `corpus/holdout_v303.jsonl`,
`corpus/BUILD_V303_LOG.md`, `corpus/manifest_v303_addendum.json`,
`verify_v303_rs.py`, `verify_v303_holdout.py`,
`verify_v303_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **208,279 train**, dev 13,265,
holdouts total 42,512. Coverage after v302 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v106,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

3 range classes selected from the v106 `classes()` table (the
v106 derivation re-run 2026-12-15: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v106 class filter, all 3 present in the v106
records, none among the 96 v107+v300+v301+v302 RS leaves, and the 3 are
exactly all the eligible classes remaining in table order
after the v302 selection under the selection rule above —
machine-checked in derive_v303.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under `/native/interface/TenGigabitEthernet/ospfv3`.

- `process-id/retransmit-interval` — uint32 range 1..65535
- `process-id/transmit-delay` — uint32 range 1..65535
- `transmit-delay` — uint32 range 1..65535

NOT RS targets in this tranche: all 4
enumeration classes of the v106 GO set; they keep their v106
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v104 probe
(and the full 63-class TenGig NO-GO set) stay excluded at plan
time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1190/P1191 v302
holdout — verified by a corpus-wide profile-id scan in
derive_v303.py, highest in use = P1191).
v303 train = **P1192**; v303 holdout = **P1193**
(reserved — never in any train/dev record; the generator
asserts this).
Train profile (1 × 3 rules × 15 = 45 total). Leaf letters in
§1 order: A = process ospfv3 retransmit-interval, B = process
ospfv3 transmit-delay, C = ospfv3 transmit-delay.

- **P1192 ospfv3 process interval final pass standard**: (1) A cap
  60000; (2) B floor 1000; (3) C multiple of 1000.

Holdout profile (1 × 3 rules × 15 = 45 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1193 ospfv3 holdout final pass standard**: (1) A floor
  500; (2) B cap 50000; (3) C exactly 2000.

Leaf accounting: train rules touch 3 leaf-slots over 3
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 3 further leaf-slots over the same 3 train leaves,
each with a different predicate and threshold from its train
rule. The 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v303** — RS from P1193 only, split
   `held_out_v303`, zero prompt overlap against every v1–v302
   file, gated in-generator.
2. **RS ospfv3-under-TenGigabitEthernet** — profile P1192
   (part `rs_tospf`).
3. **Finalize** — additions assembly, manifest_v303_addendum
   with strict coverage before/after, BUILD_V303_LOG
   completion, git freeze check on v1–v302 files.

Split quota: the v290 final-partial precedent sets the RS split
quota to the rule count (4 rules → quota 4, realized train 55 /
dev 5); the v296 final-partial precedent keeps that rule with
3 rules → quota 3, so
the realized split is expected to be train 40 /
dev 5 regardless of hash order (scenario groups are 5-question
blocks; the first group in hash order fills the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V303_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v303.py` (adapted from
gen_corpus_v302.py; disclosed adaptations: version v302 → v303
throughout, profile ids P1184–P1189/P1190/P1191 → P1192 train /
P1193 holdout, the 24 v302 source paths replaced with the
3 final-pass range-class paths of §1 and the §2 profile
design authored for those ranges, RS split quota 24 → 3,
finalize base-file set
extended through v302, coverage dir v302cov → v303cov, tranche
299 → 300, RS precedent lists extended through v302, the
finalize blocker text updated for the ospfv3-under-TenGigabitEthernet
fifth/final RS pass). The adapted generator is diffed against
gen_corpus_v302.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply/shape changes above.
Verifiers: `verify_v303_common.py`, `verify_v303_holdout.py`,
`verify_v303_rs.py` (adapted from the v302 verifiers, same token
changes, with the RS verifier's profile set {P1192} and
the holdout verifier's {P1193}).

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
