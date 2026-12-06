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

## Batch 3 — SR/TE (`srte_tisis`)

Generator: `gen_corpus_v108.py srte_tisis`. 24 eligible classes,
op rotation set/add/unset, 4 variants per class.

- generated **192**; yangson drops **8** (after 8 — see the
  drops note below); prompt dedupes **0**
- final **184**: state_reconstruction 92 / typed_edit 92;
  splits train 158 / dev 26
- independent verification `verify_v108_srte.py` (incl.
  independent apply-check): **184 checked, 0 errors** (first
  run clean); holdout re-verified after the train parts landed:
  **130 checked, 0 errors**

## Drops note — the authentication-lan mode/options class (disclosed)

All 10 yangson drops in this build (2 holdout + 8 train SR/TE)
come from the same single class,
`isis/isis-lan/authentication-lan/authentication/mode/options`
(enumeration {md5, text}): yangson rejects the SR/TE after-state
for every scenario of this class (its op is `set`, so every
after-state carries the leaf in the chain-built form), so all
4 train variant pairs and the 1 holdout pair were DROPPED —
never relabeled, never padded (the v104 probe arbitrated this
class GO on IV-style instances, and its IV records in this build
are unaffected, drops 0). The class keeps IV depth only within
SR/TE scope; the remaining 23 eligible classes have full SR/TE
depth. Identical behaviour to v97's GigabitEthernet build (same
10 drops, same class).

## Drops summary (whole build)

- yangson drops: 10 (holdout SR/TE 2, train SR/TE 8; IV 0) —
  all the authentication-lan mode/options class above
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v109 (the v106→v107 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v108.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v108_additions.jsonl` (**421**)
and `dev_v108_additions.jsonl` (**52**) and wrote
`manifest_v108_addendum.json`. By family: train = IV 263 /
SR 79 / TE 79; dev = IV 26 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v107 set
+ v108 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v107**, the usual depth
pattern: every IV/SR/TE target leaf was already evidenced by
the v5–v21 PM breadth, so this tranche adds depth, not new
paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v108 (gated in-generator; independently verified by
verify_v108_holdout.py / verify_v108_iv.py /
verify_v108_srte.py, all 0 errors). Git freeze check: the v108
commits (plan 13c2216b, batches e2f3985e / a2875201 / 44b7d8f6
and this finalize) touch only v108 files — no v1–v107 corpus
file, generator, or the scoped library was modified.
(Interleaved parallel work on the candidate-v98 Tinker run —
its commits and log files — touches no corpus files and was
left untouched by this job, per plan §3.)

Corpus totals after v108: **train 123,403 + 421 = 123,824**;
dev 6,081 + 52 = 6,133; holdouts 16,433 + 130 = 16,563.

MILESTONE: with v108 the isis-under-TenGigabitEthernet subtree
has IV/SR/TE depth (42 classes; SR/TE over 23 of the 24 eligible
classes — the authentication-lan mode/options class keeps IV
depth only, per the drops note). Next frontiers: RS profiles
over the v108 range classes (v109), then the remaining deferred
protocol-under-TenGig subtrees (ip, then ipv6 under-TenGig),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
