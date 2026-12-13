# Corpus v256 build log — DEPTH tranche 253 (IV + SR/TE, LISP ipv6 subtree)

Plan: `yang-learn/CORPUS_V256_PLAN.md` (commit c575e30,
committed BEFORE any v256 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v252 completed the LISP interface-native
IV/SR/TE depth and v253 its RS profiles; v254/v255 completed
the isis subtree; the 3 ipv6-subtree GO classes of the v252
probe were deferred to this tranche (the v93 pattern). This
tranche supplies IV/SR/TE over all 3 ipv6 classes and defers
RS to v257. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v256.py` (adapted from
gen_corpus_v254.py; disclosed adaptations in
CORPUS_V256_PLAN.md §3: scope isis subtree only → ipv6 subtree
only (SCOPE_SUBTREE = "ipv6"), version v254 → v256, class-count
assertions 42/24 → 3/3, part names
iv_lispisis/srte_lispisis → iv_lispipv6/srte_lispipv6, holdout
IP 10.254.0.1 → 10.99.56.1 (the version-based 10.<version>.0.1
pattern cannot extend past 255), finalize base-file set
extended through v255, coverage dir v254cov → v256cov, tranche
251 → 253, RS deferral v255 → v257, probe references stay
v252 (the whole-tree probe, reused as the arbitration basis)).
The adapted generator was diffed against gen_corpus_v254.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean in
kind). The class derivation was re-run pre-generation on
2026-12-13 (derive_v256.py + derive_out.txt in
hidden_files/v256probe/): exactly 3 classes (2 range /
1 enumeration), 3 eligible, 0 PRE_EXCLUDED — matching the
v252 probe. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,603 / dev 11,844 / holdouts 37,159; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v256 (generated FIRST)

Generator: `gen_corpus_v256.py holdout`. Reservations:
interface name 24 only, holdout IP 10.99.56.1.

- generated **12**: IV 6 / SR 3 / TE 3
- yangson drops **0** (IV 0, SR/TE 0)
- prompt-overlap drops **0**
- final **12**: IV 6 / SR 3 / TE 3, split held_out_v256
- independent verification `verify_v256_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v256.py`, `verify_v256_common.py`,
`verify_v256_holdout.py`, `verify_v256_iv.py` and
`verify_v256_srte.py` were written after the plan commit
c575e30 and are committed with this batch (same as
v20–v255 practice); no v256 generation preceded the plan
commit.

## Batch 2 — IV (`iv_lispipv6`)

Generator: `gen_corpus_v256.py iv_lispipv6`. All 3 classes.

- generated **23**; yangson drops **0**; prompt dedupes **0**
- final **23**: splits train 0 / dev 23 (the whole-group quota
  of the v93 lineage lands whole groups in dev for a 3-class
  set — the v244 disclosed outcome, carried unchanged);
  verdicts invalid 10 / valid 13
- independent verification `verify_v256_iv.py`: **23 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_lispipv6`)

Generator: `gen_corpus_v256.py srte_lispipv6`. The 3 eligible
classes only, op rotation set/add/unset by class index,
4 variants per class.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: SR 12 / TE 12; splits train 0 / dev 24
  (whole-group quota, same disclosed outcome as batch 2)
- independent verification `verify_v256_srte.py`: **24
  checked, 0 errors** (first run clean)
