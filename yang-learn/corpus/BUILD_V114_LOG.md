# Corpus v114 build log — DEPTH tranche 111 (IV + SR/TE, /native/interface/FortyGigabitEthernet interface-native subtrees)

Plan: `yang-learn/CORPUS_V114_PLAN.md` (commit 2b83ebc6, committed
BEFORE any v114 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v104–v113 completed the TenGigabitEthernet probe map
(interface-native v104/v105, ospfv3 v106/v107, isis v108/v109, ip
v110/v111, ipv6 v112/v113); this tranche continues the frontier
those logs named next: the other interface list types, with
FortyGigabitEthernet, scoped exactly as v104 scoped
TenGigabitEthernet (interface-native subtrees only, RS deferred
to v115). FortyGigabitEthernet is not one of the twenty-nine
reserved holdout lists (v21 plan §2); no reserved pool is used.

Generator: `gen_corpus_v114.py` (adapted from gen_corpus_v104.py;
disclosed adaptations: list type TenGigabitEthernet →
FortyGigabitEthernet, part names iv_tgi/srte_tgi → iv_fgi/srte_fgi,
holdout IP 10.114.0.1 new for v114, tranche 101 → 111, finalize
base-file set extended with the v104–v113 additions, NO-GO comment
and blocker text updated with the fresh v114 probe numbers).
Disclosed adaptation fixes, both caught BEFORE any record was
generated: (1) the in-generator class-count assertions carried
v104's values (113 classes / 77 SR/TE-eligible) and were updated
to the probe-derived 112 / 76 — the first derivation run failed
the 113 assertion with exactly 112, confirming the probe count;
(2) the finalize base-file tuple, after the mechanical
103 → 113 rename, briefly read (93..102, 113) and was rewritten
as the explicit 93–113 sequence. One further disclosed incident:
the first batch-1 commit attempt failed on a `parts_v114`
pathspec (the parts directory is created by the IV batch, after
holdout) and committed nothing; batch 1 was recommitted cleanly
as 5d0afb06 with the generator, verifiers and holdout file only.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 125,414 / dev 6,321 / holdouts 17,089; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, fresh probe 2026-12-06)

- Probe `probe_v114.py` (the v104 probe with the
  unqualified-`interface` encoding, list type renamed) in the
  goal's hidden_files/v114probe/: **366 candidates, 303 GO /
  63 NO-GO / 1 PRE_EXCLUDED** (732 yangson instances).
- The NO-GO set is identical to the TenGigabitEthernet NO-GO set
  after list-type normalization (63/63). The GO set is identical
  after normalization except `cts/role-based/sgt-map/sgt` — GO
  under TenGigabitEthernet — which is not a FortyGigabitEthernet
  candidate at all (366 vs 367 candidates, 303 vs 304 GO; the
  v104 mrp/ring precedent, mirrored).
- Runtime derivation in gen_corpus_v114.classes() re-derived
  **exactly 112 classes, 76 SR/TE-eligible** (asserted
  in-generator), PRE_EXCLUDED = the same evpn
  ethernet-segment identifier-type class as Gi/TenGig.

## Batch 1 — holdout-v114 (generated FIRST)

Generator: `gen_corpus_v114.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.114.0.1 only.

- IV 224 + SR 76 + TE 76 = **376** records, split held_out_v114
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- independent verification `verify_v114_holdout.py`: **376
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v114.py`, `verify_v114_holdout.py`,
`verify_v114_iv.py`, `verify_v114_srte.py` and
`verify_v114_common.py` were written after the plan commit
2b83ebc6 and are committed with this batch (same as v104
practice); no v114 generation preceded the plan commit.

## Batch 2 — IV (`iv_fgi`)

Generator: `gen_corpus_v114.py iv_fgi`. All 112 classes.

- generated **898**; yangson drops **0**; prompt dedupes **0**
- final **898**: splits train 871 / dev 27; verdicts invalid
  394 / valid 504
- independent verification `verify_v114_iv.py`: **898 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_fgi`)

Generator: `gen_corpus_v114.py srte_fgi`. The 76 eligible
classes only.

- generated **608**; yangson drops **0**; prompt dedupes **10**
  (cross-variant prompt collisions of the established kind —
  identical scenario prompts generated from different variant
  pairs; dropped, never relabeled)
- final **598**: SR 299 / TE 299; splits train 572 / dev 26
- independent verification `verify_v114_srte.py`: **598
  checked, 0 errors** (first run clean); holdout re-verified
  in the finalize cross-checks below

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt-collision dedupes: **10** (all in SR/TE, above)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v115; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v114.py finalize` assembled the IV part (898) and
the SR/TE part (598) into `train_v114_additions.jsonl`
(**1,443**) and `dev_v114_additions.jsonl` (**53**) and wrote
`manifest_v114_addendum.json`. By family: train = IV 871,
SR 286, TE 286; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v113 set +
v114 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v113**: every
FortyGigabitEthernet leaf in scope canonicalizes to a normalized
path already direct-evidenced under GigabitEthernet /
TenGigabitEthernet, so this tranche adds IV/SR/TE depth, not new
paths (the usual depth pattern).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v114 (gated in-generator; independently verified by
verify_v114_holdout.py / verify_v114_iv.py / verify_v114_srte.py,
all 0 errors). Git freeze check: the v114 commits (plan 2b83ebc6,
batches 5d0afb06 / 041540bc / 21e8dde8 and this finalize) touch
only v114 files — no v1–v113 corpus file, generator, or the
scoped library was modified. (Interleaved parallel work on the
candidate-v98 paired comparison, board #259, touches no corpus
files and was left untouched by this job.)

Corpus totals after v114: **train 125,414 + 1,443 = 126,857**;
dev 6,321 + 53 = 6,374; holdouts 17,089 + 376 (v114) = 17,465.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92 and the 63 NO-GO FortyGigabitEthernet
classes of the v114 probe), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. Next frontiers: RS profiles over the 112
classes' 85 range leaves (v115), the deferred
protocol-under-FortyGig subtrees (ospfv3 first), the remaining
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v113).
