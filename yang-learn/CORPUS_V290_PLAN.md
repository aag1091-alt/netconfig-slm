# Corpus v290 plan — DEPTH tranche 287 (RS, Port-channel-subinterface profiles, tenth pass, FINAL partial pass)

Status: written 2026-12-14 BEFORE any v290 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v280 supplied IV/SR/TE depth
over the 285 GO classes of the Port-channel-subinterface tree
under the companion-state extension, v281 supplied RS over the
first 24 selected range classes of that supply, v282 over the
next 24, v283 over a further 24, v284 over a further 24, v285
over a further 24, v286 over a further 24, v287 over a further
24, v288 over a further 24, and v289 over a further 24. This
tranche is the TENTH and FINAL RS pass: RS over the last 4
distinct range classes of the same v280 supply that remain
eligible under the established selection rule (disjoint from
v281–v289's 216 by construction — the §1 selection excludes
every v281–v289 leaf, machine-checked in the derivation),
following the same established RS method: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v280-ground range leaf, 15
questions per rule, verdicts computed by the predicate in the
generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value back out of the
prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23–v289 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v280 generator's `classes()`
table, and every rule's source path is a real constrained fact
in that supply (re-verified 2026-12-14, §1 — the v280 derivation
re-run this run in the RS form: exactly 285 classes, 238 range /
47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED; all 4
selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v280 train/dev/holdout records, none among the
216 v281–v289 RS leaves, and the 4 are exactly ALL the classes
still eligible in table order after the v289 selection under
the selection rule — machine-checked in derive_v290.py +
derive_out in hidden_files/v290probe/, ALL_CLASSES_OK True).
SMALLER-THAN-STANDARD SHAPE (disclosed, per the v289 plan §5
anticipation): only 4 eligible range leaves remain, and 4
leaves fill only one 4-rule train profile, so this tranche is
1 train profile × 4 rules × 15 questions = 60 RS records
(not the standard 360), and the holdout is likewise 1 profile
× 4 rules × 15 = 60 records (not 120). No leaf is reused to
pad the tranche to the standard shape, and no ineligible leaf
(width-2 / multi-range / typedef-chained) is admitted to fill
it — the shape follows the supply, reported as such. Supply
note: the v280 GO set carries **238 range classes** (plus 47
enumeration classes, which are NOT RS targets in this tranche
— numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). After
this tranche, RS depth covers 220 of the 238 range classes;
the remaining 18 range leaves are the width-2
`ip/igmp/version` leaf (uint8 1..3, below the width-≥6 floor),
the 6 private-vlan primary/secondary-range leaves (true
multi-range unions `2..1001 | 1006..4094` — a single-range
predicate cannot state the base range faithfully) and the 11
typedef-chained cos/exp leaves (chained typedef ranges are not
single pyang ranges in the classes() table form used by every
prior RS pass) — all excluded at plan time under this rule,
unchanged from v281–v289, and NOT RS targets in this tranche.
Selection rule for this pass (unchanged from v289): in
`classes()` table order, single (non-union) ranges with width
at least 6, ADMITTING prompt nouns whose digits are
protocol-inherent or schema-inherent list-position suffixes
(weight2/weight3/weight4 are spelled exactly as in the schema;
the v289 precedence-value precedent). The switchport priority
extend cos leaf carries the small base range uint8 0..7 (width
7, above the floor); its rules in this tranche use
cap/floor/exactly predicates only — no multiple predicate is
authored over a 0..7 leaf, because the established 15-value
multiple pattern cannot stay inside that range (the v289
precedence-value precedent). Every profile targets 4 DISTINCT
leaves (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profile
re-predicates the 4 single-use train leaves with different
predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate. No Codex
gate.
Corpus v1–v289 files are FROZEN. All v290 work lands as new
files: `gen_corpus_v290.py`, `corpus/parts_v290/`,
`corpus/train_v290_additions.jsonl`,
`corpus/dev_v290_additions.jsonl`, `corpus/holdout_v290.jsonl`,
`corpus/BUILD_V290_LOG.md`, `corpus/manifest_v290_addendum.json`,
`verify_v290_rs.py`, `verify_v290_holdout.py`,
`verify_v290_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **204,784 train**, dev 12,995,
holdouts total 41,087. Coverage after v289 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v280,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

4 range classes selected from the v280 `classes()` table (the
v280 derivation re-run 2026-12-14: exactly 285 classes, 238
range / 47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v280 class filter, all 4 present in the v280
records, none among the 216 v281–v289 RS leaves, and the 4 are
exactly all the eligible classes remaining in table order
after the v289 selection under the selection rule above —
machine-checked in derive_v290.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under the nested list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `srr-queue/bandwidth/share/weight2` — uint8 1..255
- `srr-queue/bandwidth/share/weight3` — uint8 1..255
- `srr-queue/bandwidth/share/weight4` — uint8 1..255
- `switchport-config/switchport/priority/extend/cos` — uint8 0..7

NOT RS targets in this tranche: the other 18 range classes
(the width-2, multi-range and typedef-chained leaves itemised
above) and all 47 enumeration classes of the v280 GO set —
they keep their v280 IV/SR/TE depth. The 55 NO-GO classes of
the v280 companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1101/P1102 v289
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1102).
v290 train = **P1103**; v290 holdout = **P1104** (reserved —
never in any train/dev record; the generator asserts this).
Train profile (4 rules × 15 = 60 total). Leaf letters: A =
srr-queue bandwidth share weight2, B = srr-queue bandwidth
share weight3, C = srr-queue bandwidth share weight4, D =
switchport-config switchport priority extend cos.

- **P1103 Port-channel-subinterface srr-queue share weight2-4 switchport priority extend cos standard**: (1) A cap
  200; (2) B floor 50; (3) C multiple of 10; (4) D exactly
  3.

Holdout profile (4 rules × 15 = 60 total; generated FIRST;
every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1104 Port-channel-subinterface holdout standard**: (1) A floor
  100; (2) B cap 150; (3) C exactly 100; (4) D cap 5.

Leaf accounting: train rules touch 4 leaf-slots over 4
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 4 further leaf-slots over the same 4 distinct
single-use train leaves, each with a different predicate and
threshold from its train rule. The other 18 range leaves and
the 47 enumeration classes are disclosed above as not RS
targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v290** — RS from P1104 only, split
   `held_out_v290`, zero prompt overlap against every v1–v289
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profile P1103 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v290_addendum
   with strict coverage before/after, BUILD_V290_LOG
   completion, git freeze check on v1–v289 files.

Split quota: RS tranches v23–v289 used quota 24 for the
360-record RS part (realized train 335 / dev 25). For this
60-record part the quota is reduced proportionally to 4,
disclosed here: with the established 5-question scenario
groups the realized split is train 55 / dev 5 regardless of
hash order (every group carries exactly 5 questions).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V290_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v290.py` (adapted from
gen_corpus_v289.py; disclosed adaptations: version v289 → v290
throughout, profile ids P1095–P1100/P1101/P1102 → P1103 train /
P1104 holdout, profile functions
_rs_profiles289/_rs_profiles_holdout289 → _rs_profiles290/
_rs_profiles_holdout290, the 24 v289 source paths replaced with
the 4 tenth-pass range-class paths of §1 and the §2 profile
design (predicates, thresholds and question values) authored
for those ranges, the RS split quota 24 → 4 (see above),
finalize base-file set extended through v289, coverage dir
v289cov → v290cov, tranche 286 → 287, RS precedent lists
extended through v289, the finalize blocker text updated for
the tenth (final partial) RS pass). The adapted generator is
diffed against gen_corpus_v289.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile/shape changes above.
Verifiers: `verify_v290_common.py`, `verify_v290_holdout.py`,
`verify_v290_rs.py` (adapted from the v289 verifiers, same token
changes, with the RS verifier's profile set reduced to {P1103}
and the holdout verifier's to {P1104}).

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

## 5. After v290

With v290 the Port-channel-subinterface tree has RS depth over
220 of the 238 v280 range classes cumulatively (24 each in
v281–v289, 4 here), with the other 18 range classes and the 47
enumeration classes keeping their v280 IV/SR/TE depth. The
eligible RS supply under the established selection rule is
then EXHAUSTED: what remains is the width-2 / multi-range /
typedef-chained leaves (18, excluded until a rule covers
them), cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked,
Avinash's word required).
This tranche launches NO training; v290 records land in later
snapshots.
