# Corpus v71 build log — DEPTH tranche 69 (IV, object-group tree)

Plan: `yang-learn/CORPUS_V71_PLAN.md` (commit a28da4db, committed
BEFORE any v71 generation). IV only for the object-group tree:
the fresh probe (plan §1) found 43 candidates, 42 GO / 1 NO-GO
(the security tags leaf-list, citation-form mismatch); all 42 GO
classes are key-target enumerations, so the SR/TE-eligible set is
empty and there is no SR/TE or RS batch. Method: pyang facts
only, yangson verdicts only, fresh reserved holdout first with
zero overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 104,977 / dev 4,697 / holdouts 10,903; coverage
75,075 raw / 39,739 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v71 (2026-12-04)

Generator: `gen_corpus_v71.py holdout`. IV from the plan §2
reservations only (name HOLD71OG, pid 7100, ip 10.97.0.1;
enumeration bad "not-a-real-value", first member as valid).

- total **84**: instance_validity 84 (42 classes × bad + valid)
- yangson drops: **0**
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v70 train/dev files, parts_v3–v70,
  holdout-v3–v70, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v71_holdout.py` (fresh code:
  split field, reservation — HOLD71OG tokens on every
  non-context-invariant class, the knob class waived per plan §2,
  zero overlap vs all other files, yangson re-validation of
  every instance file): **84 checked, 0 errors** (first run
  clean)

Note: `gen_corpus_v71.py`, `verify_v71_holdout.py`,
`verify_v71_iv.py` and `verify_v71_common.py` were written after
the plan commit a28da4db and are committed with this batch (same
as v20–v70 practice); no v71 generation preceded the plan commit.

## Batch 2 — IV object-group (2026-12-04)

Generator: `gen_corpus_v71.py iv_og`. The 42 §1 GO classes, each
with matched train-context cases (enumeration: bad + all
members, split across two contexts per the v69 pattern — the
250-member country enumeration alone contributes 252 cases).

- generated **461** records; yangson drops **0**; prompt
  dedupes **2** — both are the plan §2 knob collisions: the knob
  class is context-invariant (its only list is keyed by the
  target leaf itself), so its second-context bad case duplicates
  the first, and its first-member valid case duplicates
  holdout-v71 (holdout was generated first and wins)
- final **459**: instance_validity 459 (invalid 83 / valid 376);
  splits train 429 / dev 30 (group-ordered quota 26; the country
  class is subgrouped per plan §1)
- independent verification `verify_v71_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v71, no holdout marker,
  yangson re-validation of every instance file): **459 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: holdout 0, IV 0
- prompt-collision dedupes: holdout 0, IV 2 (both the plan §2
  knob context-invariant collisions, disclosed in batch 2)
- relabels: 0; padding: none
- SR/TE / RS / PM / PV: not generated in this tranche — SR/TE
  has no eligible class (all 42 GO classes are key-target,
  plan §1), RS has no range GO class, PM breadth exhausted at
  v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v71.py finalize` assembled the IV part (459) into
`train_v71_additions.jsonl` (**429**) and
`dev_v71_additions.jsonl` (**30**) and wrote
`manifest_v71_addendum.json`. By family: train = IV 429;
dev = IV 30.

Strict coverage (v3_coverage.py accounting, file set = v70 set +
v71 train/dev additions): **75,079 raw / 39,743 normalized**
(of 154,052 / 68,248 eligible; 75,079 raw = 97.4% of the
77,026-path 50% goal) — **+4/+4 vs v70**: four object-group
leaves first directly evidenced by v71 IV records; the rest of
the tranche is depth over leaves already PM-evidenced, as
planned.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v71 (gated in-generator; independently verified by
verify_v71_holdout.py / verify_v71_iv.py, all 0 errors). Git
freeze check: since the v70 coverage commit 68b0dd69, only the
v71 plan, generator, verifiers and v71 files were created — no
v1–v70 corpus file, generator, or the scoped library was touched
(the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v71: **train 104,977 + 429 = 105,406**;
dev (incl. base) 4,697 + 30 = 4,727; holdouts 10,903 + 84
(v71) = 10,987.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v71 the object-group tree has IV depth over all
42 yangson-arbitrable classes probed in plan §1 — the last
subtree named in the v61 plan §1 probe session now has depth.
Next frontiers: cross-family compositions or new arbitrable
ground. The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v70).
