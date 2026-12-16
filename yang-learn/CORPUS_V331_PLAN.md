# Corpus v331 plan — DEPTH tranche 328 (RS, ospfv3-under-FourHundredGigE profiles, FIFTH pass, FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v331 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v330 completed the FOURTH RS
pass over the v146 ospfv3-under-FourHundredGigE supply (RS depth over
96 of its 99 range classes cumulatively) and its log named the next
frontier: the fifth/final RS pass over that same supply, following
the v324 precedent (the identical fifth/final pass over the
ospfv3-under-TwoHundredGigE supply). This tranche is the FIFTH
and FINAL RS pass over the v146 supply: it RS-targets ALL 3 range
classes that remain eligible under the established selection rule,
disjoint from the v147+v328+v329+v330 passes by construction
(machine-checked in the derivation, §1). After this tranche the
eligible RS supply of the v146 ospfv3-under-FourHundredGigE tree is
EXHAUSTED under the selection rule (the remaining 4 classes are the
enumeration classes, which keep their v146 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v146-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v330 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v146 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v146 derivation re-run this run: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v146 derivation; all 3 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v146
train/dev/holdout records, none among the 96 v147+v328+v329+v330
RS leaves, and the 3 are exactly ALL the eligible classes
remaining in table order after the v330 selection under the
selection rule — machine-checked in derive_v331.py +
derive_out.txt in hidden_files/v331probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v330): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedence-value
precedents).
SHAPE (disclosed, following the v290/v296/v303/v317 final-partial
precedent — the shape follows the supply, no leaf is reused to
pad the tranche to the standard 360 and no ineligible leaf is
admitted to fill it): 3 distinct leaves fill one 3-rule train
profile, so this tranche is 3 rules × 15 questions = 45 RS
records (not the standard 360), and the holdout is likewise 1
profile × 3 rules × 15 = 45 records (not 120). Every profile
targets DISTINCT leaves within itself (the v23 guard); the
single train profile does. No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profile
re-predicates all 3 train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v330 files are FROZEN. All v331 work lands as new
files: `gen_corpus_v331.py`, `corpus/parts_v331/`,
`corpus/train_v331_additions.jsonl`,
`corpus/dev_v331_additions.jsonl`, `corpus/holdout_v331.jsonl`,
`corpus/BUILD_V331_LOG.md`, `corpus/manifest_v331_addendum.json`,
`verify_v331_rs.py`, `verify_v331_holdout.py`,
`verify_v331_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **215,459 train**, dev 13,810,
holdouts total 45,572. Coverage after v330 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v146,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

3 range classes selected from the v146 `classes()` table (the
v146 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v146 class filter, all 3 present in the v146
records, none among the 96 v147+v328+v329+v330 RS leaves, and
the 3 are exactly all the eligible classes remaining in table
order after the v330 selection under the selection rule above
— machine-checked in derive_v331.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/FourHundredGigE/ospfv3`.

- `process-id/retransmit-interval` — uint32 range 1..65535
- `process-id/transmit-delay` — uint32 range 1..65535
- `transmit-delay` — uint32 range 1..65535

NOT RS targets in this tranche: all 4
enumeration classes of the v146 GO set; they keep their v146
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v144 probe
stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1375/P1376 v330
holdout — verified by a corpus-wide profile-id scan in
derive_v331.py, highest in use = P1376).
v331 train = **P1377**; v331 holdout = **P1378**
(reserved — never in any train/dev record; the generator
asserts this).
Train profile (1 × 3 rules × 15 = 45 total). Leaf letters in
§1 order: A = process ospfv3 retransmit-interval, B = process
ospfv3 transmit-delay, C = ospfv3 transmit-delay. Rule design
carried from v324 (the identical
ospfv3-under-TwoHundredGigE final-pass design) unchanged
— predicates, thresholds and question values are the v324
final-pass design applied to the FourHundredGigE leaves (the
ranges are identical; only the interface list type in the
paths and the profile ids change, so no prompt can collide
with a v324 record — gated by the dedupe check against every
earlier file).

- **P1377 ospfv3 process interval final pass standard**: (1) A cap
  60000; (2) B floor 1000; (3) C multiple of 1000.

Holdout profile (1 × 3 rules × 15 = 45 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1378 ospfv3 holdout final pass standard**: (1) A floor
  500; (2) B cap 50000; (3) C exactly 2000.

Leaf accounting: train rules touch 3 leaf-slots over 3
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 3 further leaf-slots over the same 3 train leaves,
each with a different predicate and threshold from its train
rule. The 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v331** — RS from P1378 only, split
   `held_out_v331`, zero prompt overlap against every v1–v330
   file, gated in-generator.
2. **RS ospfv3-under-FourHundredGigE** — profile P1377
   (part `rs_400ospf`).
3. **Finalize** — additions assembly, manifest_v331_addendum
   with strict coverage before/after, BUILD_V331_LOG
   completion, git freeze check on v1–v330 files.

Split quota: the v290/v296/v303/v317 final-partial precedents set the RS split
quota to the rule count (3 rules → quota 3), so
the realized split is expected to be train 40 /
dev 5 regardless of hash order (scenario groups are 5-question
blocks; the first group in hash order fills the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V331_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v331.py` (adapted from
gen_corpus_v324.py; disclosed adaptations: version v324 → v331
throughout, profile ids P1331/P1332 → P1377 train /
P1378 holdout, interface list type
TwoHundredGigE → FourHundredGigE in all 3 source paths,
supply v146 (first pass v147, second pass v328, third pass v329, fourth pass v330) replacing the TwoHundredGigE
counterpart supply v136/v137/v321/v322/v323, part name rs_200ospf → rs_400ospf,
finalize base-file set extended through v330, coverage dir
v324cov → v331cov, tranche 321 → 328, RS precedent lists
extended through v330, the finalize blocker text updated for
the ospfv3-under-FourHundredGigE fifth/final RS pass: the B1 tail now
cites the 61 NO-GO FourHundredGigE classes of the v144 probe and
the ospfv3 multi-area-id-cost rejection list extended with v146).
The adapted generator is diffed against gen_corpus_v324.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v331_common.py`, `verify_v331_holdout.py`,
`verify_v331_rs.py` (adapted from the v324 verifiers, same token
changes, with the RS verifier's profile set {P1377} and
the holdout verifier's {P1378}).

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
