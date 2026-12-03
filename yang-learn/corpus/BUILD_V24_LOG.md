# Corpus v24 build log — DEPTH tranche 22 (IV + SR/TE, router LISP)

Plan: `yang-learn/CORPUS_V24_PLAN.md` (commit e2727ac, before any
v24 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; LISP is the next depth frontier after IS-IS (v22 IV/SR/TE,
v23 RS). Method: pyang facts only; yangson verdicts only, scoped
library unmodified (B1 stands, BGP/RIP PM-only); this tranche is
IV + SR/TE only for `/native/router/lisp` (PV NO_RENDERER, RS
deferred per plan §3). $0 spend, no training. Publishing: push +
coverage Pages refresh authorized (2026-12-02); the
slm.aag1091.com public-log clone is not touched (v23 run's
execution-risk check; its v23/v24 rows stay pending).

Baseline (line-counted 2026-12-02): train 77,771 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334); dev
(incl. base) 3,255; holdouts 250 (v3) + 223 (v4) + 307 (v5) +
162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) +
90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) + 90 (v16) + 90 (v17)
+ 90 (v18) + 90 (v19) + 90 (v20) + 90 (v21) + 43 (v22) + 120
(v23) = 2,455.
Coverage after v23: 74,934 raw / 39,598 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-02, 55 instances,
yangson via validate_instances.py): ALL classes GO — lisp-list
key range, nine container range classes (control-packet/mtu,
ddt/cache-limit, domain-id, multihoming-id, other-xtr-probe/
period, publication-delete-timer, warning-threshold,
ipv4/path-mtu-discovery/max, instance-list key), decrement
range, two enumerations (service encapsulation, site
address-family), four pattern/union classes (locator-down
address, prefix-list prefix, remote-locator-set address, ddt
root), three musts (extranet provider/subscriber exclusion,
passive-open locator-set reference, first-packet-petr
remote-locator-set reference), one when-gate (decrement
requires track-peers). NO-GO: none.

Reservations (plan §2, fixed before generation): holdout names
LS-HOLDOUT / RLS-HOLDOUT / PL-HOLDOUT / S-HOLDOUT / EXT-HOLDOUT,
instance id 4242, addresses 10.99.0.x and per-class holdout
value pools are disjoint from the train pools; train names are
LS-CORE / LS-EDGE / RLS-CORE / RLS-EDGE / PL-CORE / S-CORE /
EXT-CORE. The generator asserts no holdout marker ("HOLDOUT",
"4242", "10.99.") appears in any train/dev record. Holdout-v24
is generated FIRST.


## Batch 1 — Holdout-v24 (2026-12-02)

Generator: `gen_corpus_v24.py holdout`. IV + SR/TE from
reserved material only (plan §2): holdout names/ids/values.

- total **69**: instance_validity 43, state_reconstruction 13,
  typed_edit 13 (13 LISP scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v23
  train/dev files, parts_v3–parts_v23, holdout-v3–v23, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v24_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs all
  prior files, yangson re-validation of every on-disk
  instance/before/after file, independent apply-check):
  **69 checked, 0 errors** (first run caught 2 apply-check
  errors on the add-instance pair — the fresh applier cannot
  create the missing instance-container intermediate; the
  scenario was fixed generator-side with a pre-existing
  instance entry in-state, the same pattern as the lisp-list
  add-entry template, and re-verified clean; no record label
  changed)

Note: `gen_corpus_v24.py`, `verify_v24_holdout.py`,
`verify_v24_iv.py`, `verify_v24_srte.py` and
`verify_v24_common.py` were written after the plan commit
e2727ac and are committed with this batch (same as v20–v23);
no v24 generation preceded the plan commit. Two generator
fixes landed before the first successful holdout run, both
provenance-only (no data existed yet): add-entry templates now
name a leaf inside the entry as their edited path (the v22
precedent — list paths have no module mapping), for
locator-set (locator-set/name) and remote-locator-set
(ipv4-address/address).


## Batch 2 — IV LISP (2026-12-02)

Generator: `gen_corpus_v24.py iv_lisp`. The 21 probed classes
(plan §1), each with matched valid controls, two rounds over
the train name/value domains (round B range bads carry a
domain-id companion so prompts stay distinct).

- generated **114** records: invalid 55 / valid 59
- by class: nine range classes (mtu, cache-limit, domain-id,
  multihoming-id, period, publication-delete-timer,
  warning-threshold, path-mtu max, decrement) 8 each = 72;
  instance-list key range 6; lisp-list key range 4;
  encapsulation enum 4; locator-down pattern 4; prefix
  pattern 4; extranet must 4; address-family enum 3;
  remote-locator-set address pattern 3; ddt root pattern 3;
  passive-open must 3; first-packet-petr must 2; decrement
  when-gate 2
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v24: 0 dropped
- splits: train 98 / dev 16 (group-ordered quota 12)
- independent verification `verify_v24_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v24, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **114 checked, 0 errors**


## Batch 3 — SR/TE LISP (2026-12-02)

Generator: `gen_corpus_v24.py srte_lisp`. Thirteen scenario
templates (set control-packet mtu, set ddt cache-limit, set
domain-id, add other-xtr-probe period, set
publication-delete-timer, add locator-set, remove locator-set,
add remote-locator-set, set ipv4 encapsulation, add
instance-list entry, unset domain-id, set passive-open with
the locator-set present, add lisp-list entry) × 4 variants,
each as a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v4 transparent-path applier.

- generated **104** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **0 dropped** (companion domain-ids and
  per-variant values keep every prompt distinct, incl. against
  holdout-v24)
- final **104**: state_reconstruction 52 / typed_edit 52;
  splits train 94 / dev 10 (group-ordered quota 10)
- independent verification `verify_v24_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v24 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **104 checked, 0 errors**
