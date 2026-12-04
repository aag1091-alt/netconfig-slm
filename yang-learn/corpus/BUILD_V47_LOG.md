# Corpus v47 build log — DEPTH tranche 45 (IV + SR/TE, policy rest-of-tree)

Plan: `yang-learn/CORPUS_V47_PLAN.md` (commit e127d6d, committed
BEFORE any v47 generation). IV + SR/TE depth over the policy
rest-of-tree classes v26 §1 did not use (43 classes probed GO,
§1 of the plan); RS deferred to v48. Method: pyang facts only,
yangson verdicts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 85,587 / dev 3,822 / holdouts 5,051; coverage
74,981 raw / 39,645 normalized (97.3% of the 77,026 goal).

Pre-generation probes (plan §1): 92 yangson instances over 46
candidate classes in four rounds — 43 GO, 3 NO-GO in every
constructible form (rtp container form, join-time-of-day
single-key/bare-string forms, packet-tag partial-key forms;
the mac-address-list colon form is likewise NO-GO — dotted
form only). One generator fix during holdout bring-up: the
first holdout ipv6 bad value "999::1" is a VALID IPv6 address
(999 is a hex hextet) — yangson accepted it and the record was
dropped by the gate (never relabeled); the holdout pool value
was corrected to "gggg::1" and the holdout regenerated before
any train generation.

## Batch 1 — Holdout-v47 (2026-12-03)

Generator: `gen_corpus_v47.py holdout`. IV + SR/TE from
reserved material only (plan §2): CM-HOLDOUT47 / PM-HOLDOUT47
names and disjoint value pools.

- total **114**: instance_validity 86, state_reconstruction 14,
  typed_edit 14
- yangson drops: 0 (after the ipv6 pool fix above; the first
  bring-up run dropped 1, disclosed)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v46 train/dev files, parts_v3–
  parts_v46, holdout-v3–v46, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v47_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs all
  other files, yangson re-validation of every on-disk instance
  file, independent apply-check): **114 checked, 0 errors**
  (first run clean after the pool fix)

Note: `gen_corpus_v47.py`, `verify_v47_holdout.py`,
`verify_v47_iv.py`, `verify_v47_srte.py` and
`verify_v47_common.py` were written after the plan commit
e127d6d and are committed with this batch (same as v20–v46);
no v47 generation preceded the plan commit.

## Batch 2 — IV policy rest-of-tree (2026-12-03)

Generator: `gen_corpus_v47.py iv_policy_rest`. The 43 plan §1
classes, each with matched valid controls, two rounds over the
train name/value domains (round B bads carry a description
companion so prompts stay distinct).

- generated **241** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v47: **0 dropped**
- final **241**: instance_validity 241 (invalid 132 / valid
  109); splits train 224 / dev 17 (group-ordered quota 16)
- independent verification `verify_v47_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v47, HOLDOUT47-marker
  exclusion, yangson re-validation of every on-disk instance
  file against the intended verdict + expected node):
  **241 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE policy rest-of-tree (2026-12-03)

Generator: `gen_corpus_v47.py srte_policy_rest`. Paired
state_reconstruction / typed_edit records over the
transparent-path applier: set scenarios over 16 classes, add
scenarios over 6, unset scenarios over 4 (26 templates × 4
variants = 104 scenarios). The list-keyed classes (rtp
port1/port2, join-time-of-day, packet-tag) and the event-type /
action-number key classes are IV-only, per plan §3.

- generated **208** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v47 + the IV part:
  **0 dropped** (after the generator fix below)
- final **208**: state_reconstruction 104 / typed_edit 104;
  splits train 198 / dev 10 (group-ordered quota 10)
- independent verification `verify_v47_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v47 and the IV part,
  HOLDOUT47-marker exclusion, yangson validity of every
  before/after file, independent apply-check): **208 checked,
  0 errors**; holdout-v47 re-verified in the same session:
  **114 checked, 0 errors**

Generator fix disclosed (the v26 SR/TE precedent): the first
SR/TE run deduped 24 records — six templates (set/add/unset
event-match-type, set destination-mac, set mac-address-list,
add oui-list) repeated their v0/v1 prompts at v2/v3 because
the string value pools cycled and the variant contexts repeat
the train names. Fixed generator-side only (no labels
changed): distinct pool values for the mac/oui classes and a
per-variant class-number companion (10/10/20/30) for the
policy-map event scenarios; regenerated, 0 dedupes, verified
clean above.

## Drops summary (whole build)

- yangson drops: 0 across all committed batches (the one
  bring-up drop — the holdout ipv6 "999::1" value — was fixed
  in the pool and regenerated before any train generation,
  disclosed in batch 1)
- prompt-collision dedupes: 0 in the committed batches (the
  first SR/TE run's 24 dedupes were fixed generator-side and
  regenerated, disclosed in batch 3)
- ambiguous-schema exclusions: the 3 NO-GO probe classes and
  the mac-address-list colon form were excluded at plan time
  (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — RS deferred
  to v48 per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v47.py finalize` assembled the IV part (241) and
the SR/TE part (208) into `train_v47_additions.jsonl` (**422**)
and `dev_v47_additions.jsonl` (**27**) and wrote
`manifest_v47_addendum.json`. By family: train = IV 224,
SR 99, TE 99; dev = IV 17, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v46
set + v47 train/dev additions): **74,981 → 74,982 raw /
39,645 → 39,646 normalized** (of 154,052 / 68,248 eligible;
74,982 raw = 97.3% of the 77,026-path 50% goal) — +1/+1, one
rest-of-tree leaf first directly evidenced by a v47 record;
the tranche's gain is depth, not breadth, as the plan
predicted.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v47 (gated in-generator; independently verified by
verify_v47_iv.py / verify_v47_srte.py / verify_v47_holdout.py).
Git freeze check: since the v46 coverage commit 56135fb, only
v47 files were created — no v1–v46 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v47: **train 85,587 + 422 = 86,009**;
dev (incl. base) 3,822 + 27 = 3,849; holdouts 5,051 + 114
(v47) = 5,165.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v47 the policy rest-of-tree has
IV/SR/TE depth on the v47 probe map. Next frontier: RS
profiles over the policy rest-of-tree classes (v48), then
cross-family compositions or new arbitrable ground. The
20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not
computed (tokenizer file absent on this VM, same as v4–v46).
