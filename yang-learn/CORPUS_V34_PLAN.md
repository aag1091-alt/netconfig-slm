# Corpus v34 plan — DEPTH tranche 32 (IV + SR/TE, AAA headroom)

Status: written 2026-12-03 BEFORE any v34 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v22–v33 completed the first full IV/SR/TE/RS depth pass over
the standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA).
This tranche is the first SECOND-PASS depth tranche: it takes the
five probed-GO AAA headroom classes that the v32 plan (§1) arbitrated
but deliberately left out of the v32 IV rotation, and that v33 used
only as RS rule targets (special-case, lifetime minutes/month/year)
or not at all (lifetime seconds). No Codex gate (the board does not
block generation). Corpus v1–v33 files are FROZEN: no earlier corpus
file, part, manifest, holdout or combined train file is modified.
All v34 work lands as new files: `gen_corpus_v34.py`,
`corpus/parts_v34/`, `corpus/instances_v34/`,
`corpus/train_v34_additions.jsonl`, `corpus/dev_v34_additions.jsonl`,
`corpus/holdout_v34.jsonl`, `corpus/BUILD_V34_LOG.md`,
`corpus/manifest_v34_addendum.json`, `verify_v34_holdout.py`,
`verify_v34_iv.py`, `verify_v34_srte.py` (+ `verify_v34_common.py`).

Why second-pass AAA headroom: PM train breadth is EXHAUSTED (v21
finalize). The v32 plan disclosed exactly five probed-GO classes as
headroom "for later tranches"; v33 §5 named "the probed-GO AAA
headroom classes" first among the remaining frontiers. These five
are the only remaining yangson-arbitrated, un-generated IV/SR/TE
ground in the AAA family. RS over these leaves already exists
(v33, for four of them) — IV/SR/TE prompts are a different record
form (full instance JSON / edit pairs), and the zero-prompt-overlap
gate enforces disjointness mechanically.

Method is v24/v26/v28/v30/v32's, unchanged: facts ONLY from pyang
(wide load via `gen_corpus_v4.wide_facts`, run in the repo `.venv`);
verdicts ONLY from yangson against the scoped library
(`yang-learn/scoped-library.json`, 64 modules, UNMODIFIED — blocker
B1 stands). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v34_*.py`), not the generator's
own logic. PV is skipped (NO_RENDERER for AAA, unchanged). RS is
NOT in this tranche (v33 already covers RS for these leaves).

Baseline (re-verified 2026-12-03 by line count): corpus total
**81,001 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310 + v31 335 + v32 330 + v33 335), dev (incl. base)
3,502, holdouts total 3,546. Coverage after v33 (strict,
v3_coverage.py): **74,955 raw / 39,619 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 74,955 = 97.3% of the
goal). This is a DEPTH tranche over leaves already PM-evidenced
(and, for four of them, RS-evidenced), so coverage is expected to
stay flat — the gain is IV/SR/TE depth on the last un-generated
AAA classes, reported as such. The tranche is smaller than v32 by
construction (5 classes, not 31): ~136 train/dev records planned,
not padded to a larger number.

## 1. Yangson arbitration probes (re-run pre-generation, 2026-12-03)

Re-probed fresh for this tranche with `validate_instances.py`
(yangson, scoped library, unmodified), 11 instances, encoding as
in v32 (unqualified `aaa` key, qualified `Cisco-IOS-XE-aaa:`
direct child, unqualified descendants; common-criteria entries
keyed by `policy`). All five classes arbitrated at the expected
node, confirming the v32 round-3 probes:

- `common-criteria/special-case` uint8 0..127: 128 / 200 →
  YangTypeError at `/special-case}`; 2 valid.
- `common-criteria/lifetime/minutes` uint8 0..59: 60 →
  YangTypeError at `/minutes}`; 30 valid.
- `common-criteria/lifetime/month` uint8 0..11: 12 →
  YangTypeError at `/month}`; 6 valid.
- `common-criteria/lifetime/seconds` uint8 0..59: 60 →
  YangTypeError at `/seconds}`; 30 valid.
- `common-criteria/lifetime/year` uint8 0..99: 100 →
  YangTypeError at `/year}`; 50 valid.

NO-GO classes (unchanged from v32, excluded — never relabeled):
unqualified `aaa` children; qualified `aaa` container;
union-typed group/cache leaves; all must/when facts. The narrow
leaves v32 already generated (extended-delay 1..2,
character-repetition 2..5) are NOT regenerated here.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v34 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train common-criteria policies POL-CORE / POL-EDGE
  (the v32 train names, reused as train contexts — RS/IV prompts
  for them in earlier tranches are a different form and the
  zero-overlap gate applies). Holdout name POL-HOLDOUT /
  POL-HOLDOUT-KEEP — the string "HOLDOUT" never appears in any
  train/dev record (the generator asserts this on every train
  batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v34.py`:
  e.g. holdout special-case bad 129, valid 9; train bad 128 /
  200, valid 0 / 127 / 2 / 4). Every holdout IV state carries
  the holdout-only companion leaf `max-sessions` 4242 (the v32
  holdout-companion precedent) so prompts stay distinct even
  where values might otherwise repeat. Disjointness is
  additionally enforced by the zero-prompt-overlap gate
  (prompts embed the full state).
- Holdout-v34 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v34`, verified zero prompt overlap
  against every v1–v33 train/dev file, holdout-v3–v33, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v34** — IV + SR/TE from reserved material (§2):
   IV 10 (5 classes × bad + valid), SR/TE 14 (7 scenarios ×
   SR/TE pair, one holdout variant).
2. **IV AAA headroom** — the §1 classes, four rounds per class
   (train policies POL-CORE and POL-EDGE, with and without a
   companion leaf — max-sessions 2000 / session-id common — so
   repeated bad values stay distinct, the v32 round-B
   mechanism): 2 bad + 2 valid per round = 16 per class, 80
   total, matched valid controls throughout.
3. **SR/TE AAA headroom** — paired state_reconstruction /
   typed_edit records over the v32 transparent-path applier:
   set special-case, set lifetime minutes, set lifetime month,
   set lifetime seconds, set lifetime year, add common-criteria
   entry (with special-case), remove common-criteria entry
   (carrying special-case) — 7 templates × 4 variants × SR/TE
   pair = 56.
4. **Finalize** — additions assembly, manifest_v34_addendum
   with strict coverage before/after (same file-set convention
   as v33 finalize — v33 set + v34 train/dev additions),
   BUILD_V34_LOG completion, git freeze check on v1–v33 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V34_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: VRF definitions required by cross-tree must
  expressions stay out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).

## 5. After v34

With v34, every probed-GO AAA class has IV/SR/TE depth. Remaining
frontiers need a fresh methodology call: second-pass depth in the
earlier families (analogous probed-GO headroom, if any remains
undisclosed), cross-family compositions, or new arbitrable ground
(new probes into un-probed subtrees — e.g. the rest of the aaa
tree, which v32 left un-probed). Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it).
