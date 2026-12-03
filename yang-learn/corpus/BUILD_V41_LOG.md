# Corpus v41 build log — DEPTH tranche 39 (IV + SR/TE, SNMP rest-of-tree)

Plan: `yang-learn/CORPUS_V41_PLAN.md` (committed before
generation, 705dd75). IV + SR/TE depth over the SNMP
rest-of-tree the v30 plan left un-probed (group, user,
host-config lists, engineID remote host lists,
source-interface / trap-source under /native/snmp-server);
RS deferred to a later tranche (v30→v31 pattern). Method:
pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification
per batch, direct-to-main commits, no Co-Authored-By
trailer, $0 spend, no training.

Baseline: train 83,482 / dev 3,673 / holdouts 4,340; coverage
74,970 raw / 39,634 normalized (97.3% of the 77,026 goal).

Pre-generation probes (plan §1): 102 yangson instances —
96 arbitrated exactly as intended; the 6 traps
bgp-suboptions probes failed as a class (traps/bgp is an
empty leaf; bgp-v2 is not a traps member) and are NO-GO,
confirming the v30 exclusion. Rotation: 18 range classes +
22 enum/pattern/length specials + 8 duplicate-key specials.

## Batch 1 — Holdout-v41 (2026-12-03)

Generator: `gen_corpus_v41.py holdout`. IV + SR/TE from
reserved material only (plan §2): -HOLDOUT names, holdout
host address 10.99.0.1, disjoint value pools.

- total **140**: instance_validity 96, state_reconstruction
  22, typed_edit 22
- yangson drops: 0 (IV 0, SR/TE 0)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v40 train/dev files, parts_v3–
  parts_v40, holdout-v3–v40, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v41_holdout.py` (fresh
  code: split field, train-token exclusion, zero overlap vs
  all other files, yangson re-validation of every instance,
  independent apply-check): **140 checked, 0 errors** (first
  run clean)

Note: `gen_corpus_v41.py`, `verify_v41_holdout.py`,
`verify_v41_iv.py`, `verify_v41_srte.py` and
`verify_v41_common.py` were written after the plan commit
705dd75 and are committed with this batch (same as
v20–v40); no v41 generation preceded the plan commit. One
generator correction during bring-up: `_src_for` now resolves
source modules through the transparent→full path index
(v37 precedent) — the group/user transparent paths elide
choice segments, so the v30 direct-lookup form found no
module for them; fixed before any record was written, no
labels changed.

## Batch 2 — IV SNMP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v41.py iv_snmp_rest`. The plan §1
rotation: 18 range classes × 8 (two rounds over the train
name/value domains; round B bads carry a companion leaf so
prompts stay distinct) + 22 enum/pattern/length special
classes × 4 + 8 duplicate-key special classes × 4.

- generated **264** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v41: **0 dropped**
  (first generation run deduped 6 — the three CEM pattern
  classes' first train pair reused the holdout pair's values
  ("bogus" / "0/1/23") and source-interface states carry no
  name to reserve, so the prompts were identical to
  holdout-v41's; the train pair was changed to ("xyz" /
  "9/8/76"), the batch was regenerated before any commit,
  and the corrected run is clean — disclosed here, no labels
  were relabeled, holdout-v41 untouched)
- final **264**: instance_validity 264; verdicts invalid 132 /
  valid 132; splits train 252 / dev 12
- independent verification `verify_v41_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v41, holdout-marker
  exclusion, yangson re-validation of every instance):
  **264 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE SNMP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v41.py srte_snmp_rest`. 22 templates
(plan §3: 18 set templates + add/remove host-config entry +
add/remove user entry) × 4 variants × SR/TE pair, over the
transparent-path applier as the apply-check.

- generated **176** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v41 + the IV part:
  **0 dropped** (first generation run deduped 12 — three
  templates (group context match, group list match-node,
  user auth algorithm) repeated a variant's (name-context,
  value-pair) combination at variants 2/3, so those scenarios'
  prompts duplicated variants 0/1 exactly; variants 2/3 now
  use NORTH/SOUTH name contexts, the batch was regenerated
  before any commit, and the corrected run is clean —
  disclosed here, no labels were relabeled)
- final **176**: state_reconstruction 88, typed_edit 88;
  splits train 166 / dev 10
- independent verification `verify_v41_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v41 and the IV part,
  holdout-marker exclusion, yangson validity of every
  before/after state, independent apply-check): **176
  checked, 0 errors** (first run clean); holdout-v41
  re-verified in the same session: **140 checked, 0 errors**
