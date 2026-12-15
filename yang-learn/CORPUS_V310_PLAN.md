# Corpus v310 plan — DEPTH tranche 307 (RS, ospfv3-under-FortyGigabitEthernet profiles, FIFTH pass, FINAL pass over the eligible supply)

Status: written 2026-12-15 BEFORE any v310 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v309 completed the FOURTH RS
pass over the v116 ospfv3-under-FortyGigabitEthernet supply (RS depth over
96 of its 99 range classes cumulatively). This tranche is the FIFTH
and FINAL RS pass over that supply: it RS-targets ALL 3 range
classes that remain eligible under the established selection rule,
disjoint from the v117+v307+v308+v309 passes by construction
(machine-checked in the derivation, §1). After this tranche the
eligible RS supply of the v116 ospfv3-under-FortyGigabitEthernet tree is
EXHAUSTED under the selection rule (the remaining 4 classes are the
enumeration classes, which keep their v116 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v116-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v309 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v116 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v116 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v116 derivation; all
3 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v116 train/dev/holdout records, none among the 96
v117+v307+v308+v309 RS leaves, and the 3 are exactly ALL the eligible
classes remaining in table order after the v309 selection under
the selection rule — machine-checked in derive_v310.py +
derive_out.txt in hidden_files/v310probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v309): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedence-value
precedents).
SHAPE (disclosed, following the v290/v296/v303 final-partial precedent —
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
Corpus v1–v309 files are FROZEN. All v310 work lands as new
files: `gen_corpus_v310.py`, `corpus/parts_v310/`,
`corpus/train_v310_additions.jsonl`,
`corpus/dev_v310_additions.jsonl`, `corpus/holdout_v310.jsonl`,
`corpus/BUILD_V310_LOG.md`, `corpus/manifest_v310_addendum.json`,
`verify_v310_rs.py`, `verify_v310_holdout.py`,
`verify_v310_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **210,079 train**, dev 13,400,
holdouts total 43,277. Coverage after v309 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v116,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

3 range classes selected from the v116 `classes()` table (the
v116 derivation re-run 2026-12-15: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v116 class filter, all 3 present in the v116
records, none among the 96 v117+v307+v308+v309 RS leaves, and the 3 are
exactly all the eligible classes remaining in table order
after the v309 selection under the selection rule above —
machine-checked in derive_v310.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under `/native/interface/FortyGigabitEthernet/ospfv3`.

- `process-id/retransmit-interval` — uint32 range 1..65535
- `process-id/transmit-delay` — uint32 range 1..65535
- `transmit-delay` — uint32 range 1..65535

NOT RS targets in this tranche: all 4
enumeration classes of the v116 GO set; they keep their v116
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v114 probe
(and the full 63-class FortyGig NO-GO set) stay excluded at plan
time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1236/P1237 v309
holdout — verified by a corpus-wide profile-id scan in
derive_v310.py, highest in use = P1237).
v310 train = **P1238**; v310 holdout = **P1239**
(reserved — never in any train/dev record; the generator
asserts this).
Train profile (1 × 3 rules × 15 = 45 total). Leaf letters in
§1 order: A = process ospfv3 retransmit-interval, B = process
ospfv3 transmit-delay, C = ospfv3 transmit-delay.

- **P1238 ospfv3 process interval final pass standard**: (1) A cap
  60000; (2) B floor 1000; (3) C multiple of 1000.

Holdout profile (1 × 3 rules × 15 = 45 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1239 ospfv3 holdout final pass standard**: (1) A floor
  500; (2) B cap 50000; (3) C exactly 2000.

Leaf accounting: train rules touch 3 leaf-slots over 3
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 3 further leaf-slots over the same 3 train leaves,
each with a different predicate and threshold from its train
rule. The 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v310** — RS from P1239 only, split
   `held_out_v310`, zero prompt overlap against every v1–v309
   file, gated in-generator.
2. **RS ospfv3-under-FortyGigabitEthernet** — profile P1238
   (part `rs_fospf`).
3. **Finalize** — additions assembly, manifest_v310_addendum
   with strict coverage before/after, BUILD_V310_LOG
   completion, git freeze check on v1–v309 files.

Split quota: the v290/v296/v303 final-partial precedents set the RS split
quota to the rule count (3 rules → quota 3), so
the realized split is expected to be train 40 /
dev 5 regardless of hash order (scenario groups are 5-question
blocks; the first group in hash order fills the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V310_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v310.py` (adapted from
gen_corpus_v309.py; disclosed adaptations: version v309 → v310
throughout, profile ids P1230–P1235/P1236/P1237 → P1238 train /
P1239 holdout, the 24 v309 source paths replaced with the
3 final-pass range-class paths of §1 and the §2 profile
design authored for those ranges, RS split quota 24 → 3,
finalize base-file set
extended through v309, coverage dir v309cov → v310cov, tranche
306 → 307, RS precedent lists extended through v309, the
finalize blocker text updated for the ospfv3-under-FortyGigabitEthernet
fifth/final RS pass). The adapted generator is diffed against
gen_corpus_v309.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply/shape changes above.
Verifiers: `verify_v310_common.py`, `verify_v310_holdout.py`,
`verify_v310_rs.py` (adapted from the v309 verifiers, same token
changes, with the RS verifier's profile set {P1238} and
the holdout verifier's {P1239}).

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
