# Corpus v108 build log — DEPTH tranche 105 (IV + SR/TE, isis-under-TenGigabitEthernet only)

Plan: `yang-learn/CORPUS_V108_PLAN.md` (commit 13c2216b, committed
BEFORE any v108 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v106 completed IV/SR/TE depth over the
ospfv3-under-TenGigabitEthernet subtree and v107 its RS profiles;
this tranche takes the second protocol subtree v104 deferred
(isis, the v95/v97 order), mirroring v97's
isis-under-GigabitEthernet tranche with the list type changed.
RS over these classes is deferred to v109.

Generator: `gen_corpus_v108.py` (adapted from gen_corpus_v97.py;
disclosed adaptations: GigabitEthernet → TenGigabitEthernet in
all class paths and the NO_GO set (63 entries — the v93 set,
list-type normalized, minus mrp/ring, which is not a
TenGigabitEthernet candidate at all, the v104/v106 precedent),
assertions 42 classes / 24 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-06: exactly 42 classes, 24 range /
18 enumeration, 0 PRE_EXCLUDED — identical to the v97
GigabitEthernet set), holdout IP 10.108.0.1 new for v108, part
names iv_tisis/srte_tisis, finalize base-file set extended with
the v98–v107 additions, v108 ids/groups/origins, blockers text
updated with the v104 probe's 63 NO-GO TenGigabitEthernet
classes).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 123,403 / dev 6,081 / holdouts 16,433; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v108 (generated FIRST)

Generator: `gen_corpus_v108.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.108.0.1 only.

- generated **132**: IV 84 + SR 24 + TE 24
- yangson drops **2** (SR/TE only: 1 scenario pair,
  V108-HSR-041/V108-HTE-042, whose after state yangson rejected;
  dropped, never relabeled); prompt-overlap drops **0**
- final **130**: IV 84 / SR 23 / TE 23, split held_out_v108 —
  exactly the v97 holdout shape (130)
- independent verification `verify_v108_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v108.py`, `verify_v108_holdout.py`,
`verify_v108_iv.py`, `verify_v108_srte.py` and
`verify_v108_common.py` were written after the plan commit
13c2216b and are committed with this batch (same as v20–v107
practice); no v108 generation preceded the plan commit.

## Batch 2 — IV (`iv_tisis`)

Generator: `gen_corpus_v108.py iv_tisis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 263 / dev 26; verdicts invalid
  132 / valid 157 (v97's GigabitEthernet run generated the
  identical 289 with the same verdict mix; its split realized
  262/27 against the same quota — counted as generated here)
- independent verification `verify_v108_iv.py`: **289 checked,
  0 errors** (first run clean)
