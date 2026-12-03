# Corpus v28 build log — DEPTH tranche 26 (IV + SR/TE, crypto)

Plan: `yang-learn/CORPUS_V28_PLAN.md` (commit bc7921d, before any
v28 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; crypto is the next depth frontier after IS-IS (v22
IV/SR/TE, v23 RS), LISP (v24 IV/SR/TE, v25 RS) and policy (v26
IV/SR/TE, v27 RS). Method: pyang facts only; yangson verdicts
only, scoped library unmodified (B1 stands, BGP/RIP PM-only);
this tranche is IV + SR/TE only for `/native/crypto` (PV
NO_RENDERER, RS deferred per plan §3). $0 spend, no training.
Publishing: push + coverage Pages refresh authorized
(2026-12-02); the slm.aag1091.com public-log clone is not
touched.

Baseline (line-counted 2026-12-02): train 78,930 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335 + v26 297 + v27 335); dev (incl. base) 3,353;
holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) +
90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) +
90 (v14) + 90 (v15) + 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19)
+ 90 (v20) + 90 (v21) + 43 (v22) + 120 (v23) + 69 (v24) + 120
(v25) + 104 (v26) + 120 (v27) = 2,868.
Coverage after v27: 74,943 raw / 39,607 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay ~flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-02, 112 instances,
yangson via validate_instances.py): 35 range classes (call
admission ike/ipsec/all limits; ikev2 cluster-options
holdtime/port, master+primary overload-limit and weights,
secondary hello/update/priority/max-session/load-normalization,
slave hello/update/priority/max-session; cookie-challenge, dpd,
retry-interval, fragmentation mtu, nat keepalive, redirect
max-redirects, diagnose error; authorization policy
session-lifetime in uint64 STRING form, dhcp timeout, ipv6
prefix, configuration version, ipsec flow-limit, mobileopt-serv
port-number, route distance), 2 enumerations (dpd-query,
redirect gateway), 6 patterns (configuration url, dns
primary/secondary, wins primary, netmask, ipv6 dns primary),
2 when-gates (wins secondary, ipv6 dns secondary — SchemaError
member-not-allowed without the primary), and the policy-name
duplicate-key rejection. NO-GO: session-lifetime in integer form
(yangson rejects every integer uint64, RawTypeError) and
unqualified crypto children (RawMemberError) — both excluded,
never relabeled; the rest of the crypto tree was not probed and
is out of scope.

Reservations (plan §2, fixed before generation): holdout names
POL-HOLDOUT / POL-HOLDOUT-KEEP and per-class holdout value pools
are disjoint from the train pools; train names are POL-CORE /
POL-EDGE. The generator asserts no holdout marker ("HOLDOUT")
appears in any train/dev record. Holdout-v28 is generated FIRST.


## Batch 1 — Holdout-v28 (2026-12-02)

Generator: `gen_corpus_v28.py holdout`. IV + SR/TE from reserved
material only (plan §2): holdout names/values.

- total **126**: instance_validity 92, state_reconstruction 17,
  typed_edit 17 (17 crypto scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v27
  train/dev files, parts_v3–parts_v27, holdout-v3–v27, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v28_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all prior
  files, yangson re-validation of every on-disk
  instance/before/after file, independent apply-check with a
  keys-based list-selecting applier): **126 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v28.py`, `verify_v28_holdout.py`,
`verify_v28_iv.py`, `verify_v28_srte.py` and
`verify_v28_common.py` were written after the plan commit
bc7921d and are committed with this batch (same as v20–v27); no
v28 generation preceded the plan commit. One generator fix
during this batch: the duplicate-key IV records first pointed
their source lookup at the policy LIST path (not a leaf, no
fact) — they now cite the `policy-name` key-leaf path; no
record content changed.


## Batch 2 — IV crypto (2026-12-02)

Generator: `gen_corpus_v28.py iv_crypto`. The 35 probed range
classes plus 11 special classes (plan §1), each with matched
valid controls, two rounds over the train name/value domains
(round B bads carry a companion leaf so prompts stay distinct).

- generated **312** records: invalid 150 / valid 162
- by class: thirty-five range classes (call admission ike sa,
  ike/all in-negotiation-sa, ipsec sa; cluster holdtime, port,
  master/primary overload-limit + crypto/system weights,
  secondary hello/update/priority/max-session/load-normalization,
  slave hello/update/priority/max-session; cookie-challenge,
  dpd, retry-interval, fragmentation mtu, nat keepalive,
  redirect max-redirects, diagnose error; policy
  session-lifetime, dhcp timeout, ipv6 prefix, configuration
  version, ipsec flow-limit, mobileopt-serv port-number, route
  distance) = 268; eleven special classes (dpd-query and
  redirect-gateway enumerations, configuration-url / dns
  primary / dns secondary / wins primary / netmask / ipv6-dns
  primary patterns, wins-secondary and ipv6-dns-secondary
  when-gates, policy-name duplicate key) 4 each = 44
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v28: 0 dropped
- splits: train 300 / dev 12 (group-ordered quota 12)
- independent verification `verify_v28_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v28, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **312 checked, 0 errors**


## Batch 3 — SR/TE crypto (2026-12-02)

Generator: `gen_corpus_v28.py srte_crypto`. Seventeen scenario
templates (set call ike sa, set cluster holdtime, set cluster
port, set master overload-limit, set secondary hello, set dpd,
set dpd-query, set fragmentation mtu, set cookie-challenge,
set nat keepalive, set policy session-lifetime, set policy dhcp
timeout, set policy ipv6 prefix, set policy dns primary, add
policy entry, remove policy entry, unset policy
session-lifetime) × 4 variants, each as a
state_reconstruction + typed_edit pair, apply-checked
in-generator with the v4 transparent-path applier.

- generated **136** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **0 dropped** after one generator fix — the
  first run deduped 6 records: the set-dpd-query scenarios for
  variants v0/v2 and v1/v3 produced identical prompts (only two
  dpd-query values exist, and the bare dpd-container states
  carry nothing variant-specific; the v0 pair also collided
  with the holdout-v28 pair, which was generated first). The
  dpd-query states now also carry the variant's own dpd value
  as a companion leaf, making every prompt distinct by
  construction; regenerated with --force, no record label
  changed (the holdout's own dpd-query records, generated
  before the fix, are untouched and remain valid)
- final **136**: state_reconstruction 68 / typed_edit 68;
  splits train 126 / dev 10 (group-ordered quota 10)
- independent verification `verify_v28_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v28 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **136 checked, 0 errors**; holdout-v28 re-verified in the
  same run: **126 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: 0 (holdout 0, IV 0, SR/TE 0 — every intended
  label confirmed by yangson; intended labels are dropped,
  never relabeled, when yangson disagrees — none did)
- prompt-collision dedupes: 0 in the final parts (the SR/TE
  first run's 6 in-batch/cross-batch collisions were fixed
  generator-side and regenerated, see Batch 3; holdout
  generated first, every train prompt distinct by construction
  — companion leaves and per-variant values)
- ambiguous-schema exclusions: none new; both ATM
  load-interval paths remain excluded by construction in the
  PM generators (not touched by this depth tranche). The two
  probe NO-GO classes (integer-form session-lifetime,
  unqualified crypto children) were excluded at plan time,
  never generated.
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — depth-only
  scope per plan (PV NO_RENDERER; RS deferred to v29, needs
  new declarative predicate design over crypto instances)

## Finalize (2026-12-02)

`gen_corpus_v28.py finalize` assembled the IV part (312) and
the SR/TE part (136) into `train_v28_additions.jsonl` (**426**)
and `dev_v28_additions.jsonl` (**22**) and wrote
`manifest_v28_addendum.json`. By family: train = IV 300, SR 63,
TE 63; dev = IV 12, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v27
set + v28 train/dev additions): **74,943 → 74,945 raw** and
**39,607 → 39,609 normalized** (of 154,052 / 68,248 eligible;
74,945 raw = 97.3% of the 77,026-path 50% goal). The plan
expected coverage to stay ~flat (the crypto leaves were
already PM-evidenced); strict accounting in fact credits
+2 raw / +2 normalized — leaves whose first direct evidence
is an IV/SR/TE record rather than a PM record (the v24
pattern). The tranche's gain is depth, not breadth, either
way.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v28 (gated in-generator; independently verified by
verify_v28_iv.py / verify_v28_srte.py / verify_v28_holdout.py).
Git freeze check: since the v27 coverage commit ef4b407, only
v28 files were created — no v1–v27 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v28: **train 78,930 + 426 = 79,356**;
dev (incl. base) 3,353 + 22 = 3,375; holdouts 2,868 + 126
(v28) = 2,994.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches: RS
profiles over crypto (deferred from this tranche),
IV/SR/TE/RS depth for SNMP, AAA (new yangson probes per
family, plan-first), the 20,220 interface facts at the
reserved lists (holdout-only by design), and the 2,300
non-interface facts in the v5/v6 reserved hash slices (same
caveat). Token counts not computed (tokenizer file absent on
this VM, same as v4–v27).
