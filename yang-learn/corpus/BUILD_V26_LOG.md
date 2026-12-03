# Corpus v26 build log — DEPTH tranche 24 (IV + SR/TE, policy)

Plan: `yang-learn/CORPUS_V26_PLAN.md` (commit 4619b7f, before any
v26 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; policy is the next depth frontier after IS-IS (v22 IV/SR/TE,
v23 RS) and LISP (v24 IV/SR/TE, v25 RS). Method: pyang facts only;
yangson verdicts only, scoped library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is IV + SR/TE only for
`/native/policy` (PV NO_RENDERER, RS deferred per plan §3). $0
spend, no training. Publishing: push + coverage Pages refresh
authorized (2026-12-02); the slm.aag1091.com public-log clone is
not touched (v23 run's execution-risk check; its v23–v26 rows stay
pending).

Baseline (line-counted 2026-12-02): train 78,298 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335); dev (incl. base) 3,306; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) +
90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) + 90 (v21)
+ 43 (v22) + 120 (v23) + 69 (v24) + 120 (v25) = 2,644.
Coverage after v25: 74,936 raw / 39,600 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay ~flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-02, 98 instances,
yangson via validate_instances.py): 39 GO classes — class-map
prematch mandatory + prematch/type/protocol enumerations, name
and description lengths, eleven match range/leaf-list classes
(cos, dscp, precedence, fr-dlci, qos-group, traffic-class,
discard-class, access-group index, sgt-name, service efp in LIST
form, authorizing-method-priority equal, vlan value), four match
enumeration/pattern classes (eap-type, day, session-type-name,
client-type-list), ip-address-list and source MAC patterns, the
match class-map leafref; policy-map type/protocol enumerations,
description length, the optimized must, action-type and trust
enumerations, bandwidth bits (deviation-narrowed range
100..40000000, boundaries probed) and percent, priority level /
percent / burst, fair-queue queue-limit, event class-number and
execution-type. NO-GO: the bare queue-limit action (its must
fires before the value range check) and the container form of
match/service (a list) — both excluded, never relabeled.

Reservations (plan §2, fixed before generation): holdout names
CM-HOLDOUT / PM-HOLDOUT / CM-HOLDOUT-TARGET / CM-HOLDOUT-KEEP /
PM-HOLDOUT-KEEP and per-class holdout value pools are disjoint
from the train pools; train names are CM-CORE / CM-EDGE /
PM-CORE / PM-EDGE. The generator asserts no holdout marker
("HOLDOUT") appears in any train/dev record. Holdout-v26 is
generated FIRST.


## Batch 1 — Holdout-v26 (2026-12-02)

Generator: `gen_corpus_v26.py holdout`. IV + SR/TE from reserved
material only (plan §2): holdout names/values.

- total **104**: instance_validity 78, state_reconstruction 13,
  typed_edit 13 (13 policy scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v25
  train/dev files, parts_v3–parts_v25, holdout-v3–v25, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v26_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all prior
  files, yangson re-validation of every on-disk
  instance/before/after file, independent apply-check with a
  keys-based list-selecting applier): **104 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v26.py`, `verify_v26_holdout.py`,
`verify_v26_iv.py`, `verify_v26_srte.py` and
`verify_v26_common.py` were written after the plan commit
4619b7f and are committed with this batch (same as v20–v25); no
v26 generation preceded the plan commit.


## Batch 2 — IV policy (2026-12-02)

Generator: `gen_corpus_v26.py iv_policy`. The 39 probed classes
(plan §1), each with matched valid controls, two rounds over the
train name/value domains (round B bads carry a description
companion so prompts stay distinct).

- generated **215** records: invalid 106 / valid 109
- by class: nineteen range classes (class-map cos, dscp,
  precedence, fr-dlci, qos-group, traffic-class, discard-class,
  access-group index, sgt-name, service efp,
  authorizing-method-priority equal, vlan value; policy-map
  bandwidth bits, bandwidth percent, priority level, priority
  percent, priority burst, fair-queue queue-limit, event
  class-number) 5–8 each = 135; twenty special classes (prematch
  mandatory, prematch/type/protocol enumerations, name and
  description lengths, eap-type, day, session-type-name,
  client-type-list enumerations, ip-address-list and MAC
  patterns, class-map leafref, policy-map type/protocol
  enumerations, description length, optimized must, action-type
  and trust enumerations, event execution-type) 4 each = 80
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v26: 0 dropped
- splits: train 203 / dev 12 (group-ordered quota 12)
- independent verification `verify_v26_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v26, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **215 checked, 0 errors**


## Batch 3 — SR/TE policy (2026-12-02)

Generator: `gen_corpus_v26.py srte_policy`. Thirteen scenario
templates (set class-map match cos, set class-map match dscp,
set class-map prematch, set class-map description, add
class-map, remove class-map, set policy-map type, set bandwidth
bits, set bandwidth percent, add policy-map class, remove
policy-map class, add policy-map, set trust) × 4 variants, each
as a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v4 transparent-path applier.

- generated **104** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **0 dropped** after one generator fix — the
  first run deduped 8 records: the remove-class-map and
  remove-policy-map-class scenarios for variants v0/v2 and
  v1/v3 produced identical prompts (their states depend only on
  the cm/cm_keep/pm fields, which repeat across those variant
  pairs). The removed entries now carry the variant's own cos /
  trust values, making every prompt distinct by construction;
  regenerated with --force, no record label changed
- final **104**: state_reconstruction 52 / typed_edit 52;
  splits train 94 / dev 10 (group-ordered quota 10)
- independent verification `verify_v26_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v26 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **104 checked, 0 errors**; holdout-v26 re-verified in the
  same run: **104 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: 0 (holdout 0, IV 0, SR/TE 0 — every intended
  label confirmed by yangson; intended labels are dropped,
  never relabeled, when yangson disagrees — none did)
- prompt-collision dedupes: 0 in the final parts (the SR/TE
  first run's 8 in-batch collisions were fixed generator-side
  and regenerated, see Batch 3; holdout generated first, every
  train prompt distinct by construction — companion leaves and
  per-variant values)
- ambiguous-schema exclusions: none new; both ATM
  load-interval paths remain excluded by construction in the
  PM generators (not touched by this depth tranche). The two
  probe NO-GO classes (bare queue-limit action, container-form
  match/service) were excluded at plan time, never generated.
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — depth-only
  scope per plan (PV NO_RENDERER; RS deferred to v27, needs
  new declarative predicate design over policy instances)

## Finalize (2026-12-02)

`gen_corpus_v26.py finalize` assembled the IV part (215) and
the SR/TE part (104) into `train_v26_additions.jsonl` (**297**)
and `dev_v26_additions.jsonl` (**22**) and wrote
`manifest_v26_addendum.json`. By family: train = IV 203, SR 47,
TE 47; dev = IV 12, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v25
set + v26 train/dev additions): **74,936 → 74,943 raw** and
**39,600 → 39,607 normalized** (of 154,052 / 68,248 eligible;
74,943 raw = 97.3% of the 77,026-path 50% goal). The plan
expected coverage to stay ~flat (the policy leaves were
already PM-evidenced); strict accounting in fact credits
+7 raw / +7 normalized — leaves whose first direct evidence
is an IV/SR/TE record rather than a PM record (the v24
pattern). The tranche's gain is depth, not breadth, either
way.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v26 (gated in-generator; independently verified by
verify_v26_iv.py / verify_v26_srte.py / verify_v26_holdout.py).
Git freeze check: since the v25 coverage commit f0783a3, only
v26 files were created — no v1–v25 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v26: **train 78,298 + 297 = 78,595**;
dev (incl. base) 3,306 + 22 = 3,328; holdouts 2,644 + 104
(v26) = 2,748.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches: RS
profiles over policy (deferred from this tranche),
IV/SR/TE/RS depth for crypto, SNMP, AAA (new yangson probes
per family, plan-first), the 20,220 interface facts at the
reserved lists (holdout-only by design), and the 2,300
non-interface facts in the v5/v6 reserved hash slices (same
caveat). Token counts not computed (tokenizer file absent on
this VM, same as v4–v25).
