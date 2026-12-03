# Corpus v30 build log — DEPTH tranche 28 (IV + SR/TE, SNMP)

Plan: `yang-learn/CORPUS_V30_PLAN.md` (commit 2395808, before any
v30 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; SNMP is the next depth frontier after IS-IS (v22
IV/SR/TE, v23 RS), LISP (v24 IV/SR/TE, v25 RS), policy (v26
IV/SR/TE, v27 RS) and crypto (v28 IV/SR/TE, v29 RS). Method:
pyang facts only; yangson verdicts only, scoped library
unmodified (B1 stands, BGP/RIP PM-only); this tranche is IV +
SR/TE only for `/native/snmp-server` (PV NO_RENDERER, RS
deferred per plan §3). $0 spend, no training. Publishing: push +
coverage Pages refresh authorized (2026-12-02); the
slm.aag1091.com public-log clone is not touched.

Baseline (line-counted 2026-12-03): train 79,691 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192 + v25 335 + v26 297 + v27 335 + v28 426 + v29 335); dev
(incl. base) 3,400; holdouts 250 (v3) + 223 (v4) + 307 (v5) +
162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) +
90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) + 90 (v16) + 90 (v17)
+ 90 (v18) + 90 (v19) + 90 (v20) + 90 (v21) + 43 (v22) + 120
(v23) + 69 (v24) + 120 (v25) + 104 (v26) + 120 (v27) + 126
(v28) + 120 (v29) = 3,114.
Coverage after v29: 74,945 raw / 39,609 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM-evidenced in v5/v6, so
coverage is expected to stay ~flat; the gain is IV/SR/TE depth
on a previously PM-only family.

Probes (plan §1, run pre-generation 2026-12-03, 97 instances,
yangson via validate_instances.py): 19 range classes
(packetsize, queue-length, ip dscp/precedence, manager
session-timeout, trap timeout, subagent cache/datastage
timeout, subagent fetch count; traps atm pvc interval /
fail-interval, atm subif count/interval, errdisable
notification-rate, port-security trap-rate, ospf + ospfv3
rate-limit max-traps/window-size — the last two under
containers qualified with their own modules), 5 enumerations
(community permission, community encryption and traps
mibversion in STRING form only, view inc-exl, file-transfer
protocol), engineID local pattern+length, community view/ipv6
lengths, and 4 duplicate-key rejections (community-config,
view, context, file-transfer protocol). NO-GO: unqualified
snmp-server children (RawMemberError), numeric enumerations in
integer form (RawTypeError), traps paths without the
enable-choice segment, traps bgp suboptions (RawTypeError
"expected empty value"), allow/vrf must-gate (VRF_DEF_MUST
pattern) — all excluded at plan time, never relabeled.

Reservations (plan §2, fixed before generation): holdout names
COMM-HOLDOUT / COMM-HOLDOUT-KEEP, VIEW-HOLDOUT, CTX-HOLDOUT and
per-class holdout value pools are disjoint from the train pools
(train names COMM-CORE / COMM-EDGE, VIEW-CORE / VIEW-EDGE,
CTX-CORE / CTX-EDGE). The generator asserts no holdout marker
("HOLDOUT") appears in any train/dev record. Holdout-v30 is
generated FIRST.


## Batch 1 — Holdout-v30 (2026-12-03)

Generator: `gen_corpus_v30.py holdout`. IV + SR/TE from reserved
material only (plan §2): holdout names/values.

- total **96**: instance_validity 62, state_reconstruction 17,
  typed_edit 17 (17 SNMP scenarios × SR/TE pair)
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v29
  train/dev files, parts_v3–parts_v29, holdout-v3–v29, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v30_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all prior
  files, yangson re-validation of every on-disk
  instance/before/after file, independent apply-check with a
  keys-based list-selecting applier): **96 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v30.py`, `verify_v30_holdout.py`,
`verify_v30_iv.py`, `verify_v30_srte.py` and
`verify_v30_common.py` were written after the plan commit
2395808 and are committed with this batch (same as v20–v29); no
v30 generation preceded the plan commit. Two generator fixes
during this batch, both from the first holdout run (6 drops,
regenerated clean; no record label changed): (1) the expected
nodes for the two top-level qualified leaves are
`packetsize}` / `queue-length}` — yangson renders the rejection
detail with the qualified member name
(`Cisco-IOS-XE-snmp:packetsize}`), so the v28-style
`/packetsize}` string never matches; (2) the SR/TE apply-check
uses a local applier (`_apply30`): V4.apply_edit's walk
tolerates qualified keys but its final leaf assignment does
not, so set packetsize / set queue-length created an
unqualified duplicate key and failed the apply-check — the
local applier resolves the existing qualified leaf key first,
and the independent verifier's applier carries the same fix.


## Batch 2 — IV SNMP (2026-12-03)

Generator: `gen_corpus_v30.py iv_snmp`. The 19 probed range
classes plus 12 special classes (plan §1), each with matched
valid controls, two rounds over the train name/value domains
(round B bads carry a companion leaf so prompts stay distinct).

- generated **200** records: invalid 100 / valid 100
- by class: nineteen range classes (packetsize, queue-length,
  ip dscp, ip precedence, manager session-timeout, trap
  timeout, subagent cache timeout, subagent datastage timeout,
  subagent fetch count, traps atm pvc interval, traps atm pvc
  fail-interval, traps atm subif count, traps atm subif
  interval, traps errdisable notification-rate, traps
  port-security trap-rate, traps ospf max-traps, traps ospf
  window-size, traps ospfv3 max-traps, traps ospfv3
  window-size) = 152; twelve special classes (community
  permission and encryption enumerations, view inc-exl
  enumeration, file-transfer protocol enumeration, traps
  mibversion enumeration, engineID local pattern/length,
  community view length, community ipv6 length, and the
  community / view / context / file-transfer duplicate-key
  classes) 4 each = 48
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v30: 0 dropped
- splits: train 184 / dev 16 (group-ordered quota 12 — whole
  groups to dev until the quota is met; two 8-record range
  groups landed in dev)
- independent verification `verify_v30_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v30, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **200 checked, 0 errors**


## Batch 3 — SR/TE SNMP (2026-12-03)

Generator: `gen_corpus_v30.py srte_snmp`. Seventeen scenario
templates (set packetsize, set queue-length, set ip dscp, set
ip precedence, set manager session-timeout, set trap timeout,
set subagent cache timeout, set subagent fetch count, set
traps atm pvc interval, set traps errdisable notification-rate,
set traps ospf max-traps, set engineID local, set community
permission, set community encryption, add community entry,
remove community entry, add view entry) × 4 variants, each as
a state_reconstruction + typed_edit pair, apply-checked
in-generator with the v30 transparent-path applier (`_apply30`,
plan/batch-1 note).

- generated **136** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: **0 dropped** after one generator fix — the
  first run deduped 8 records: the set-community-permission
  scenarios for variants v0/v2 and v1/v3 produced identical
  prompts (both pairs shared the same community and the same
  ro→rw / rw→ro direction, and the remove-community scenarios
  inherited the same collision via the removed entry's
  permission). The v2/v3 permission pairs are now flipped
  (v2 rw→ro on COMM-CORE, v3 ro→rw on COMM-EDGE), making every
  prompt distinct by construction; regenerated with --force,
  no record label changed (the holdout's own scenarios,
  generated before the fix, are untouched and remain valid)
- final **136**: state_reconstruction 68 / typed_edit 68;
  splits train 126 / dev 10 (group-ordered quota 10)
- independent verification `verify_v30_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v30 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **136 checked, 0 errors**; holdout-v30 re-verified in the
  same session: **96 checked, 0 errors**


## Drops summary (whole build)

- yangson drops: 0 in the final parts (holdout 0, IV 0, SR/TE
  0 — every intended label confirmed by yangson; intended
  labels are dropped, never relabeled, when yangson disagrees
  — none did). The first holdout run's 6 drops were
  generator-side defects (expected-node strings for the two
  qualified top-level leaves, and the v4 applier's qualified
  leaf assignment), fixed and regenerated before any train
  batch — see Batch 1.
- prompt-collision dedupes: 0 in the final parts (the SR/TE
  first run's 8 in-batch collisions were fixed generator-side
  and regenerated, see Batch 3; holdout generated first, every
  train prompt distinct by construction — companion leaves and
  per-variant values)
- ambiguous-schema exclusions: none new; the probe NO-GO
  classes (unqualified members, integer-form numeric
  enumerations, traps bgp suboptions, allow/vrf must-gate)
  were excluded at plan time, never generated. Both ATM
  load-interval paths remain excluded by construction in the
  PM generators (not touched by this depth tranche).
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — depth-only
  scope per plan (PV NO_RENDERER; RS deferred to v31, needs
  new declarative predicate design over SNMP instances)

## Finalize (2026-12-03)

`gen_corpus_v30.py finalize` assembled the IV part (200) and
the SR/TE part (136) into `train_v30_additions.jsonl` (**310**)
and `dev_v30_additions.jsonl` (**26**) and wrote
`manifest_v30_addendum.json`. By family: train = IV 184, SR 63,
TE 63; dev = IV 16, SR 5, TE 5.

Strict coverage (v3_coverage.py accounting, file set = v29
set + v30 train/dev additions): **74,945 → 74,950 raw** and
**39,609 → 39,614 normalized** (of 154,052 / 68,248 eligible;
74,950 raw = 97.3% of the 77,026-path 50% goal). The plan
expected coverage to stay ~flat (the SNMP leaves were already
PM-evidenced); strict accounting in fact credits +5 raw / +5
normalized — leaves whose first direct evidence is an
IV/SR/TE record rather than a PM record (the v24/v28 pattern).
The tranche's gain is depth, not breadth, either way.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v30 (gated in-generator; independently verified by
verify_v30_iv.py / verify_v30_srte.py / verify_v30_holdout.py).
Git freeze check: since the v29 coverage commit ad29d5b, only
v30 files were created — no v1–v29 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v30: **train 79,691 + 310 = 80,001**;
dev (incl. base) 3,400 + 26 = 3,426; holdouts 3,114 + 96
(v30) = 3,210.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. Remaining frontiers for later tranches: RS
profiles over SNMP (deferred from this tranche),
IV/SR/TE/RS depth for AAA (new yangson probes per family,
plan-first), the 20,220 interface facts at the reserved lists
(holdout-only by design), and the 2,300 non-interface facts
in the v5/v6 reserved hash slices (same caveat). Token counts
not computed (tokenizer file absent on this VM, same as
v4–v29).
