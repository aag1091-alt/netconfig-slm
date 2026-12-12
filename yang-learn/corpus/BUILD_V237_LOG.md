# Corpus v237 build log — DEPTH tranche 234 (RS, VirtualPortGroup interface-native profiles)

Plan: `yang-learn/CORPUS_V237_PLAN.md` (commit 88df319ef,
committed BEFORE any v237 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v236 supplied IV/SR/TE depth over the 57
VirtualPortGroup interface-native GO classes and deferred RS to
this tranche (the v226→v227 pattern). This tranche supplies that
RS over 24 of the 39 range classes in the v236 supply. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v237.py` (adapted from gen_corpus_v232.py;
disclosed adaptations in CORPUS_V237_PLAN.md §3: scope
ip-under-Loopback → VirtualPortGroup interface-native, supply
v231 → v236, profile ids P839–P844/P845/P846 → P855–P860/P861/P862,
part name rs_loopbackip → rs_vpg, finalize base-file set extended
through v236 (v235 added no files), coverage dir v232cov →
v237cov, tranche 229 → 234, RS precedent lists extended through
v234, finalize blocker text updated for the VirtualPortGroup/v236
supply, and the profile definitions replaced wholesale with the
plan §1 VirtualPortGroup definitions over the 24 RS-targeted
leaves; question values authored for the new ranges by the
adaptation script's range-checked generators — every value inside
its leaf's base range, both verdict outcomes present per rule).
The adapted generator was diffed against gen_corpus_v232.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean).
The class derivation was re-run pre-generation on 2026-12-12
(derive_v237.py + derive_out.txt in hidden_files/v237probe/):
exactly 57 classes (39 range / 18 enumeration), all 24 chosen
paths present with the plan §1 ranges, PRE_EXCLUDED empty. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,066 / dev 11,147 / holdouts 35,063; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v237 (generated FIRST)

Generator: `gen_corpus_v237.py holdout`. Reservations:
profiles P861/P862 only.

- generated **120**: RS 120 (P861 60 + P862 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v237
- independent verification `verify_v237_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v237.py`, `verify_v237_common.py`,
`verify_v237_holdout.py` and `verify_v237_rs.py` were written
after the plan commit 88df319ef and are committed with this batch
(same as v20–v236 practice); no v237 generation preceded the
plan commit.

## Batch 2 — RS (`rs_vpg`)

Generator: `gen_corpus_v237.py rs_vpg`. Profiles P855–P860,
24 distinct range leaves (plan §1).

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 178 / not_allowed 182
- independent verification `verify_v237_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS carries validation tool none, per
  method)
- prompt dedupes: **0**
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth landed in v236; PM breadth exhausted at v21; PV
  NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v237 120
- corpus total after v237: **train 186,401** / dev 11,172 /
  holdouts 35,183
- coverage (strict, v3_coverage.py): before v237 75,189 raw /
  39,775 normalized → after v237 additions **75,189 raw /
  39,775 normalized** (flat by design — every RS rule-target leaf
  was already evidenced by v236; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v237_addendum.json`
- git freeze check: no v1–v236 corpus file modified by this
  build (all v237 work in new files; v235 added no files)
- Next frontier: the deferred VirtualPortGroup protocol
  subtrees (ip first, then ipv6 — 21 GO classes of the v236
  probe), then the other remaining non-reserved single-level
  interface list types (ucse, Serial, vmi, LISP, Multilink, Vif,
  overlay and smaller types), cross-family compositions, or a
  planned companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
