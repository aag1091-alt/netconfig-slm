# Corpus v182 build log — DEPTH tranche 179 (IV + SR/TE, Dialer/ip)

Plan: `yang-learn/CORPUS_V182_PLAN.md` (commit 56318bf85, committed
BEFORE any v182 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v178 completed the Dialer interface-native subtrees
(6 GO classes, IV only) and v179 their RS profiles; v180/v181
took the ospfv3-under-Dialer subtree (103 GO classes, IV/SR/TE +
RS); this tranche takes the SECOND of the protocol subtrees v178
deferred — **ip under Dialer** (17 GO classes in the v178 probe
supply, all under `ip/router-ospf/ospf`), mirroring v180's
ospfv3-under-Dialer tranche with the scope subtree changed.
RS profiles over these classes are deferred to v183. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v182.py` (adapted from gen_corpus_v180.py;
disclosed adaptations in CORPUS_V182_PLAN.md §3: scope subtree
ospfv3 → ip (SCOPE_SUBTREE = "ip", the v166/v180 mechanism),
class-count assertions 103/67 → 17/15, part names
iv_dialerospf/srte_dialerospf → iv_dialerip/srte_dialerip,
holdout IP 10.180.0.1 → 10.182.0.1, finalize base-file set
extended through v181, RS deferral v181 → v183, tranche
177 → 179). The adapted generator was diffed against
gen_corpus_v180.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-09
(in-memory derivation from the transformed v180 generator;
derive_v182.py + derive_out.txt in hidden_files/v182probe/):
exactly 17 classes (17 range / 0 enumeration), 15
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v178 probe's
ip-subtree GO count. No generator bring-up fixes were needed.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 161,760 / dev 8,967 / holdouts 27,741; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v182 (`holdout`)

Generator: `gen_corpus_v182.py holdout`. Reservations: interface
name 24 + holdout IP 10.182.0.1 only (plan §2).

- generated **64** (IV 34 / SR 15 / TE 15); yangson drops **0**
  (IV 0, SR/TE 0); prompt overlap dropped **0**
- final **64**: split `held_out_v182`
- independent verification `verify_v182_holdout.py`: **64 checked,
  0 errors** (first run clean)

## Batch 2 — IV (`iv_dialerip`)

Generator: `gen_corpus_v182.py iv_dialerip`. IV over all 17 classes.

- generated **153**; yangson drops **0**; prompt dedupes **0**
- final **153**: splits train 126 / dev 27; verdicts invalid 68 /
  valid 85
- independent verification `verify_v182_iv.py`: **153 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_dialerip`)

Generator: `gen_corpus_v182.py srte_dialerip`. SR/TE over the 15
eligible classes only.

- generated **120**; yangson drops **0**; prompt dedupes **0**
- final **120**: splits train 94 / dev 26; families
  state_reconstruction 60 / typed_edit 60
- independent verification `verify_v182_srte.py`: **120 checked,
  0 errors** (first run clean); holdout re-verified after the
  train parts landed in the finalize step
- note: the multi-area/multi-area-id-cost/cost class's SR/TE
  states were accepted by yangson as generated (0 drops) —
  unlike the ospfv3 multi-area classes of v95/v106/v116/v126/
  v136/v146/v156/v166/v180, whose leaf-omitted states rejected;
  disclosed in CORPUS_V182_PLAN.md §1
