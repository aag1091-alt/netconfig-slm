# Corpus v104 build log — DEPTH tranche 101 (IV + SR/TE, /native/interface/TenGigabitEthernet interface-native subtrees)

Plan: `yang-learn/CORPUS_V104_PLAN.md` (commit c21fc5f7, committed
BEFORE any v104 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v93–v103 completed the GigabitEthernet probe map
(interface-native v93/v94, ospfv3 v95/v96, isis v97/v99 — v98 was
COMPOSITION tranche 1 — ip v100/v101, ipv6 v102/v103); this
tranche opens the frontier those logs named next: the other
interface list types, starting with TenGigabitEthernet, scoped
exactly as v93 scoped GigabitEthernet (interface-native subtrees
only, RS deferred to v105).

Generator: `gen_corpus_v104.py` (adapted from gen_corpus_v93.py;
disclosed adaptations: list type GigabitEthernet →
TenGigabitEthernet, NO_GO set spliced from the fresh v104 probe
result (63 classes, §1), holdout IP 10.104.0.1 new for v104,
part names iv_tgi/srte_tgi, finalize base-file set extended with
the v93–v103 additions per the v103 pattern, v104 ids/groups/
origins). One disclosed adaptation fix: the NO_GO splice ran
before the global list-type rename and briefly produced
"TenTenGigabitEthernet" paths; caught on review and corrected
before any generation ran — no records were produced from the
corrupted set, and the runtime class derivation (below) confirms
the corrected set.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 119,924 / dev 5,920 / holdouts 15,481; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, fresh probe 2026-12-06)

- Probe `probe_v104.py` (the v93 re-probe with the
  unqualified-`interface` encoding, list type renamed) in the
  goal's hidden_files/v104probe/: **367 candidates, 304 GO /
  63 NO-GO / 1 PRE_EXCLUDED** (734 yangson instances).
- The GO set is identical to the GigabitEthernet GO set after
  list-type normalization; the one difference is `mrp/ring`,
  a Gi candidate arbitrated NO-GO that is not a
  TenGigabitEthernet candidate at all (367 vs 368 candidates,
  63 vs 64 NO-GO).
- Runtime derivation in gen_corpus_v104.classes() re-derived
  **exactly 113 classes, 77 SR/TE-eligible** (asserted
  in-generator), PRE_EXCLUDED = the same evpn
  ethernet-segment identifier-type class as Gi.

## Batch 1 — holdout-v104 (generated FIRST)

Generator: `gen_corpus_v104.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.104.0.1 only.

- IV 226 + SR 77 + TE 77 = **380** records, split held_out_v104
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- independent verification `verify_v104_holdout.py`: **380
  checked, 0 errors** (first run clean); re-verified after the
  train parts landed: **380 checked, 0 errors**

## Batch 2 — IV (`iv_tgi`)

Generator: `gen_corpus_v104.py iv_tgi`. All 113 classes.

- generated **907**; yangson drops **0**; prompt dedupes **0**
- final **907**: splits train 875 / dev 32; verdicts invalid
  398 / valid 509
- independent verification `verify_v104_iv.py`: **907 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_tgi`)

Generator: `gen_corpus_v104.py srte_tgi`. The 77 eligible
classes only.

- generated **616**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled)
- final **606**: SR 303 / TE 303; splits train 580 / dev 26
- independent verification `verify_v104_srte.py`: **606
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 10 (SR/TE batch only, disclosed
  above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v105 (the v93→v94 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v104.py finalize` assembled the IV + SR/TE parts
(1,513) into `train_v104_additions.jsonl` (**1,455**) and
`dev_v104_additions.jsonl` (**58**) and wrote
`manifest_v104_addendum.json`. By family: train = IV 875,
SR 290, TE 290; dev = IV 32, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v103 set
+ v104 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v103**, as with v93 itself:
the v5–v21 PM breadth already evidenced every interface leaf
under every list type (the TenGigabitEthernet covered-path
count in the coverage output is identical before and after,
1,946); this tranche is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v104 (gated in-generator; independently verified by
verify_v104_holdout.py / verify_v104_iv.py /
verify_v104_srte.py, all 0 errors). Git freeze check: the v104
commits (plan c21fc5f7, batches b47f1cb1 / a644ade2 / 4e4f2bd8
and this finalize) touch only v104 files — no v1–v103 corpus
file, generator, or the scoped library was modified.
(Interleaved parallel work on the candidate-v98 Tinker run —
its log files — touches no corpus files and was left untouched
by this job, per plan §3.)

Corpus totals after v104: **train 119,924 + 1,455 = 121,379**;
dev 5,920 + 58 = 5,978; holdouts 15,481 + 380 = 15,861.

MILESTONE: with v104 the TenGigabitEthernet interface-native
subtrees have full IV/SR/TE depth (113 classes, mirroring
GigabitEthernet v93). Next frontiers: RS profiles over these
classes (v105), the deferred protocol-under-TenGig subtrees
(ospfv3 first, the v95 order), the remaining interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
