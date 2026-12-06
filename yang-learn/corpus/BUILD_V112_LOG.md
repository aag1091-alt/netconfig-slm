# Corpus v112 build log — DEPTH tranche 109 (IV + SR/TE, /native/interface/TenGigabitEthernet/ipv6)

Plan: `yang-learn/CORPUS_V112_PLAN.md` (commit 2af746a1, committed
BEFORE any v112 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v104 deferred the protocol-under-TenGigabitEthernet
subtrees; ospfv3 landed in v106/v107, isis in v108/v109, ip in
v110/v111; this tranche takes the fourth and last deferred
subtree, ipv6. RS is deferred to v113 (the v110→v111 pattern).

Generator: `gen_corpus_v112.py` (adapted from gen_corpus_v110.py;
disclosed adaptations: SCOPE_SUBTREE ip → ipv6, assertions 11
classes / 10 SR/TE-eligible (derivation confirmed pre-generation
2026-12-06: exactly 11 classes, 9 range / 2 enumeration,
0 PRE_EXCLUDED — identical to the v102 GigabitEthernet set),
holdout IP 10.112.0.1 new for v112, part names
iv_tipv6/srte_tipv6, finalize base-file set extended with the
v110–v111 additions, v112 ids/groups/origins, blockers text
updated for the ipv6 scope; the NO_GO set is the v104 probe's
63-class TenGigabitEthernet set carried unchanged from v110).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 124,963 / dev 6,243 / holdouts 16,927; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v104 re-probe (unqualified-`interface` encoding, 367-class
  TenGigabitEthernet slice: 304 GO / 63 NO-GO / 1 PRE_EXCLUDED)
  counted **ipv6 11 GO**, deferred there.
- Pre-generation confirmation count (the v112 derivation, same
  filter as the probe, run 2026-12-06): **11 classes (9 range /
  2 enumeration), 10 SR/TE-eligible, 0 PRE_EXCLUDED** — exactly
  the probe count. The 1 ineligible class: ospf
  database-filter/all (choice ancestor + single-member
  enumeration, IV depth only).

## Batch 1 — holdout-v112 (generated FIRST)

Generator: `gen_corpus_v112.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.112.0.1 only.

- IV 22 + SR 10 + TE 10 = **42** records, split held_out_v112 —
  exactly the v102 holdout shape (42)
- yangson drops **0** (IV and SR/TE), prompt-overlap drops **0**
- independent verification `verify_v112_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v112.py`, `verify_v112_holdout.py`,
`verify_v112_iv.py`, `verify_v112_srte.py` and
`verify_v112_common.py` were written after the plan commit
2af746a1 and are committed with this batch (same as v20–v111
practice); no v112 generation preceded the plan commit.

## Batch 2 — IV (`iv_tipv6`)

Generator: `gen_corpus_v112.py iv_tipv6`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: valid 49 / invalid 40; splits train 62 / dev 27
  (dev quota 26 is met by whole scenario groups — the
  group-ordered assign_splits of the established method; the
  8–9-record IV groups overshoot the quota, disclosed here;
  v102's identical class set realized train 57 / dev 32 under
  the v102 corpus state)
- independent verification `verify_v112_iv.py`: **89 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **42 checked, 0 errors**

## Batch 3 — SR/TE (`srte_tipv6`)

Generator: `gen_corpus_v112.py srte_tipv6`. 10 eligible classes,
op rotation set/add/unset, 4 variants per class.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: state_reconstruction 40 / typed_edit 40;
  splits train 54 / dev 26 — exactly the v102 SR/TE shape (80)
- independent verification `verify_v112_srte.py` (incl.
  independent apply-check): **80 checked, 0 errors** (first run
  clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v113; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v112.py finalize` assembled the IV part (89) and the
SR/TE part (80) into `train_v112_additions.jsonl` (**116**) and
`dev_v112_additions.jsonl` (**53**) and wrote
`manifest_v112_addendum.json`. By family: train = IV 62 / SR 27 /
TE 27; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v111 set +
v112 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **+7 raw / flat normalized vs v111**:
seven concrete ipv6-under-TenGig leaf paths are direct-evidenced
for the first time by these IV/SR/TE records, under normalized
paths already covered (the v102 pattern, which also realized
+7 raw); the tranche is otherwise depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v112 (gated in-generator; independently verified by
verify_v112_holdout.py / verify_v112_iv.py / verify_v112_srte.py,
all 0 errors). Git freeze check: the v112 commits (plan 2af746a1,
batches 8d07a72b / dc255333 / df98d50a and this finalize) touch
only v112 files — no v1–v111 corpus file, generator, or the
scoped library was modified. (Interleaved parallel work on the
candidate-v98 Tinker run — its commits and log files — touches
no corpus files and was left untouched by this job, per plan §3.)

Corpus totals after v112: **train 124,963 + 116 = 125,079**;
dev 6,243 + 53 = 6,296; holdouts 16,927 + 42 = 16,969.

MILESTONE: with v112 the ipv6-under-TenGigabitEthernet subtree
has IV/SR/TE depth (11 classes; SR/TE over the 10 eligible
classes, mirroring v102's ipv6-under-GigabitEthernet), and with
it every protocol subtree deferred in v104 has IV/SR/TE depth
(ospfv3 v106, isis v108, ip v110, ipv6 v112). Next frontiers: RS
profiles over these classes (v113), the other interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
