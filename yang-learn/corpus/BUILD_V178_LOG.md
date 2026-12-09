# Corpus v178 build log — DEPTH tranche 175 (IV + SR/TE, Dialer)

Plan: `yang-learn/CORPUS_V178_PLAN.md` (commit 1ae56a325, committed
BEFORE any v178 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v177 completed the ATM RS profiles (ATM tree at
full depth, tenth interface type finished); this tranche
continues the remaining interface list types with Dialer — a
large GO set in the fresh v178 probe (137 GO of 157 candidates),
so the tranche follows the v93 pattern: interface-native subtrees
only (6 GO classes), the 131 protocol-subtree GO classes
(ospfv3 103, ip 17, ipv6 11) deferred to their own later
tranches, RS profiles deferred to v179. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v178.py` (adapted from gen_corpus_v176.py;
disclosed adaptations in CORPUS_V178_PLAN.md §3: scope
ATM → Dialer interface-native subtrees, NO_GO set replaced with
the 20 v178-probe Dialer NO-GO classes, DEFERRED_SUBTREES filter
added (ospfv3/isis/ip/ipv6, the v93 mechanism), class-count
assertions 33/15 → 6/0, part names iv_atm/srte_atm →
iv_dialer/srte_dialer, holdout IP 10.176.0.1 → 10.178.0.1,
integer interface names 1/0/1..1/0/24 → 1..24 (Dialer list key
is uint16 0..255) with the `_dummy_for` integer-name rule and
`"name": 24` holdout marker, finalize base-file set extended
with the v176–v177 additions, probe references v176 → v178, RS
deferral v177 → v179, tranche 173 → 175). The adapted generator
was diffed against gen_corpus_v176.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above. The class
derivation was run pre-generation as a confirmation count on
2026-12-09: exactly 6 classes (6 range / 0 enumeration), 0
SR/TE-eligible, 0 PRE_EXCLUDED — identical to the v178 plan §1
scope list. No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,709 / dev 8,837 / holdouts 27,157; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v178 (generated FIRST)

Generator: `gen_corpus_v178.py holdout`. Reservations:
Dialer name 24 only, holdout IP 10.178.0.1.

- generated **12 final**: IV 12 (split held_out_v178); the SR/TE
  holdout set is empty by construction (0 eligible classes)
- yangson drops: **0** (IV 0, SR/TE 0); prompt-overlap drops 0
- independent verification `verify_v178_holdout.py`: **12
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v178.py`, `verify_v178_holdout.py`,
`verify_v178_iv.py`, `verify_v178_srte.py` and
`verify_v178_common.py` were written after the plan commit
1ae56a325 and are committed with this batch (same as v20–v177
practice); no v178 generation preceded the plan commit.

## Batch 2 — IV (`iv_dialer`)

Generator: `gen_corpus_v178.py iv_dialer`. All 6 in-scope classes.

- generated **54**; yangson drops **0**; prompt dedupes **0**
- final **54**: splits train 27 / dev 27; verdicts invalid
  24 / valid 30
- independent verification `verify_v178_iv.py`: **54 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_dialer`)

Generator: `gen_corpus_v178.py srte_dialer`. The 0 eligible
classes only — all 6 in-scope classes have a choice ancestor
(the backup/interface and uplink-extension/interface choices),
so no class is SR/TE-eligible.

- generated **0**; yangson drops **0**; prompt dedupes **0**
  → **0 final** (empty part file committed as the batch record;
  nothing padded or relabeled to fill it, per plan §3)
- independent verification: no records to check —
  `verify_v178_srte.py` is in place for the deferred protocol
  tranches' pattern; holdout re-verified after the SR/TE batch
  landed: **12 checked, 0 errors**

## Finalize

- additions: train +27 / dev +27; holdout-v178 12
- corpus total after v178: **train 159,736** / dev 8,864 /
  holdouts 27,169
- coverage (strict, v3_coverage.py): before v178 75,154 raw /
  39,775 normalized → after v178 additions **75,154 raw /
  39,775 normalized** (flat by design — all 1,169
  /native/interface/Dialer leaves were already evidenced by
  the v5–v21 PM breadth; verified directly in the before/after
  coverage files: 1,169 Dialer leaves covered in both, 0 new;
  97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v178_addendum.json`
- git freeze check: no v1–v177 corpus file modified by this
  build (all v178 work in new files)
- MILESTONE: with v178 the Dialer interface-native subtrees have
  IV depth over the v178 probe map (all 6 GO classes; SR/TE
  empty by construction). Next frontier: RS profiles over the
  Dialer range classes (v179), then the deferred Dialer protocol
  subtrees (ospfv3 first, then ip/ipv6 — 131 GO classes) and the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
