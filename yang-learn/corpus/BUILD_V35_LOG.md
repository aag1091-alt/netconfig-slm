# Corpus v35 build log — DEPTH tranche 33 (IV + SR/TE, AAA second subtree)

Plan: `yang-learn/CORPUS_V35_PLAN.md` (committed before generation,
1e53812). The AAA subtrees v32 left un-probed (radius server /
proxy / group server-private / cache / attribute-list), probed
fresh 2026-12-03 (66 instances, two rounds — round 1's
proxy-timer instances omitted the `timer` container level and
failed RawMemberError; round 2 rebuilt them as `proxy/timer/…`
and all 20 range classes + 4 duplicate-key classes arbitrated at
the expected node). Method: pyang facts only, yangson verdicts
only, fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 81,115 / dev 3,524 / holdouts 3,570; coverage
74,955 raw / 39,619 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v35 (2026-12-03)

Generator: `gen_corpus_v35.py holdout`. IV + SR/TE from reserved
material only (plan §2): GRP-HOLDOUT / ATTR-HOLDOUT names,
holdout server-private names 10.9.9.9 / 10.9.9.8, disjoint value
pools + the holdout-only max-sessions 4242 companion on IV
states. (One generator run was interrupted by a service restart
after the instance files were written but before the holdout
file; the batch was re-run cleanly — no partial artifacts were
committed.)

- total **90**: instance_validity 48, state_reconstruction 21,
  typed_edit 21
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v34
  train/dev files, parts_v3–parts_v34, holdout-v3–v34, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v35_holdout.py` (fresh code:
  split field, train-name exclusion incl. ATTR-CORE/ATTR-EDGE and
  the train server-private IPs, zero overlap vs all other files,
  yangson re-validation, independent apply-check):
  **90 checked, 0 errors** (first run clean)

Note: `gen_corpus_v35.py`, `verify_v35_holdout.py`,
`verify_v35_iv.py`, `verify_v35_srte.py` and
`verify_v35_common.py` were written after the plan commit
1e53812 and are committed with this batch (same as v20–v34);
no v35 generation preceded the plan commit.

## Batch 2 — IV AAA second subtree (2026-12-03)

Generator: `gen_corpus_v35.py iv_aaa2`. The 20 §1 range classes,
two rounds each over the train name/value domains (round B bads
carry the max-sessions 2000 companion so prompts stay distinct,
the v32 mechanism), matched valid controls throughout, plus the
4 duplicate-key special classes (radius server-private,
tacacsplus server-private, attribute type, attribute list) × 4.

- generated **176** records: invalid 88 / valid 88 (8 per range
  class, 4 per duplicate-key class)
- yangson drops: **0** — every intended verdict confirmed, every
  invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v35: 0 dropped
- splits: train 160 / dev 16 (group-ordered quota 12 — whole
  groups to dev until the quota is met)
- independent verification `verify_v35_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v35, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **176 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE AAA second subtree (2026-12-03)

Generator: `gen_corpus_v35.py srte_aaa2`. Twenty-one scenario
templates (set dscp auth, set dynamic-author tls port, set proxy
timer acct-stop / reauth-fail / ip-address / reconnect / request
/ roaming, set session-identifier attribute / vsa type / vsa
vendor, set radius cache expiry, set tacacsplus cache expiry,
set radius server-private acct-port / timeout, set tacacsplus
server-private port, set attribute type tag, add radius
server-private entry, remove radius server-private entry, add
attribute type entry, remove attribute type entry) × 4 variants,
each as a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v32 transparent-path applier (`_apply35`,
keys-based selection extended to the nested server-private /
attribute-type lists).

- generated **168** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: 0 dropped
- final **168**: state_reconstruction 84 / typed_edit 84;
  splits train 158 / dev 10 (group-ordered quota 10)
- independent verification `verify_v35_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v35 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **168 checked, 0 errors** (first run clean); holdout-v35
  re-verified in the same session: **90 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches (holdout 0, IV 0, SR/TE 0
  — every intended label confirmed)
- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0, SR/TE 0)
- ambiguous-schema exclusions: none new; the v32 NO-GO classes
  (unqualified members, union-typed leaves as arbitrated values,
  all must/when facts) were excluded at plan time, never
  generated; the proxy client-list repetitions of the same
  leaves were disclosed as not generated in plan §1
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — IV/SR/TE depth
  only per plan (PV NO_RENDERER; RS not in this tranche)

## Finalize (2026-12-03)

`gen_corpus_v35.py finalize` assembled the IV part (176) and
the SR/TE part (168) into `train_v35_additions.jsonl` (**318**)
and `dev_v35_additions.jsonl` (**26**) and wrote
`manifest_v35_addendum.json`. By family: train = IV 160, SR 79,
TE 79; dev = IV 16, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v34 set
+ v35 train/dev additions): **74,955 → 74,956 raw / 39,619 →
39,620 normalized** (of 154,052 / 68,248 eligible; 74,956 raw =
97.3% of the 77,026-path 50% goal). The single new
direct-evidence leaf is `/native/aaa/attribute/list/name` — the
attribute list key, first evidenced by the v35 attribute-list
states; every other leaf in the tranche was already evidenced.
The tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v35 (gated in-generator; independently verified by
verify_v35_iv.py / verify_v35_srte.py / verify_v35_holdout.py).
Git freeze check: since the v34 coverage commit 2d68cf0, only
v35 files were created — no v1–v34 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v35: **train 81,115 + 318 = 81,433**;
dev (incl. base) 3,524 + 26 = 3,550; holdouts 3,570 + 90
(v35) = 3,660.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v35 the AAA tree's arbitrable range ground
is close to mined out on the current probe map (remaining: the
proxy client-list repetitions, method-list choice nests, and
must/when ground — all excluded by the standing method).
Remaining frontiers need a fresh methodology call: second-pass
depth in earlier families, cross-family compositions, or new
arbitrable ground in other families' un-probed subtrees; the
20,220 interface facts at the reserved lists stay holdout-only
by design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer file
absent on this VM, same as v4–v34).
