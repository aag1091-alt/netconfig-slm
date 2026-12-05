# Corpus v78 build log — DEPTH tranche 76 (IV + SR/TE, domain + hw-module + redundancy trees)

Plan: `yang-learn/CORPUS_V78_PLAN.md` (commit 6527b34e, committed
BEFORE any v78 generation). New arbitrable ground: fresh inventory
probe of every never-depth-covered `/native` subtree (333
candidates, 285 GO / 48 NO-GO); chosen trees domain + hw-module +
redundancy (58 candidates, 51 GO / 7 NO-GO, 27 SR/TE-eligible).
Method: pyang facts only, yangson verdicts only against the
unmodified scoped library, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 108,398 / dev 4,970 / holdouts 11,936; coverage
75,085 raw / 39,749 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v78 (2026-12-05)

Generator: `gen_corpus_v78.py holdout`. Reservations only (plan
§2: HOLD78DM, pid 7800, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part.

- generated **156**: IV 102 + SR/TE 54 (27 pairs)
- yangson drops **3**: IV 1 (V78-HIV-081, node-mismatch — the
  redundancy group/vpn holdout bad value −2 was rejected by
  yangson without the target leaf in the citation, so the record
  was dropped, never relabeled) + SR/TE 2 (the V78-HSR-045 /
  V78-HTE-046 pair for the same class, redundancy group/vpn
  "add" scenario, apply-mismatch in validate4's apply-check;
  dropped as a pair, never relabeled)
- final **153**: instance_validity 101, state_reconstruction 26,
  typed_edit 26; prompt-overlap dedupes **0** — zero-overlap gate
  inside the generator (against all v1–v77 train/dev files,
  parts, holdouts, bench v1) passed before writing
- independent verification: `verify_v78_holdout.py` (fresh code:
  split field, reservation tokens, zero overlap vs all other
  files, yangson re-validation of every instance file, SR/TE
  apply-check): **153 checked, 0 errors** (first run clean)

Note: `gen_corpus_v78.py`, `verify_v78_holdout.py`,
`verify_v78_iv.py`, `verify_v78_srte.py` and
`verify_v78_common.py` were written after the plan commit
6527b34e and are committed with this batch (same as v20–v77
practice); no v78 generation preceded the plan commit. One
generator bring-up fix, disclosed: the first holdout invocation
ran with the v76-template holdout pid 7600 still in HOLDOUT_CTX;
the constant was corrected to the plan's pid 7800 and the holdout
was regenerated from scratch before any train part existed — the
superseded 7600-pid holdout file was deleted, never committed,
and no record from it survives (the regenerated holdout's drops
and counts above are the final ones; they are identical in shape
because the pid only enters key-dummy contexts).

## Batch 2 — IV domain+hw-module+redundancy (2026-12-05)

Generator: `gen_corpus_v78.py iv_dhr`. The 51 §1 GO classes, each
with matched train-context cases (plan §3 batch 2).

- generated **398** records
- yangson drops **4** (all node-mismatch, all one class:
  `/native/redundancy/application/redundancy/group/vpn` bad
  values −1 and 65536 in both train contexts — vpn is a leaf-list
  and yangson's rejection does not cite the target leaf in the
  form validate4 requires; dropped, never relabeled. The class's
  valid cases survive, and the same class produced the batch-1
  holdout drops — it is the one class where yangson's citation
  shape, not the intended verdict, fails the gate)
- prompt dedupes **43** (the context-invariant classes — most
  hw-module key-target classes and the single-member enumeration
  classes — produce identical prompts across the two train
  contexts for repeated values; duplicates removed by the gate,
  reported, never padded)
- final **351**: invalid 138 / valid 213; splits train 319 /
  dev 32
- independent verification `verify_v78_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v78, no holdout marker,
  yangson re-validation of every instance file): **351 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE domain+hw-module+redundancy (2026-12-05)

Generator: `gen_corpus_v78.py srte_dhr`. Paired SR/TE over the
27 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **216** records (108 pairs)
- yangson/apply drops **8** (4 pairs, all apply-mismatch, all
  one class: `/native/redundancy/application/redundancy/group/
  vpn`, "add" op, all 4 variants — vpn is a leaf-list and the
  transparent applier's reconstruction of the add edit does not
  reproduce the after-state; dropped as pairs, never relabeled.
  Together with batches 1–2, the vpn class keeps only its valid
  IV records; every invalid-IV and SR/TE record for it was
  dropped by the gates, disclosed here, not padded around)
- prompt dedupes **16** (single-member enumeration classes —
  domain mitigation-mode {aggressive} and hw-module uplink mode
  {shared-backplane} — produce degenerate set variants whose
  prompts collide across contexts; removed by the gate)
- final **192**: state_reconstruction 96 / typed_edit 96;
  splits train 166 / dev 26
- independent verification `verify_v78_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v78, no holdout marker,
  yangson re-validation + independent apply-check): **192
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: 153 checked, 0 errors

## Drops summary (whole build)

- yangson drops: holdout 3 (IV 1 node-mismatch + 1 SR/TE pair
  apply-mismatch), IV 4 (node-mismatch), SR/TE 8 (4 pairs
  apply-mismatch) — **every drop is the single class
  `/native/redundancy/application/redundancy/group/vpn`** (a
  leaf-list: yangson's invalid citations do not name the target
  leaf in the required form, and the transparent applier cannot
  reconstruct its add edits). The class's 5 valid IV train
  records and 1 valid IV holdout record survive; it has no
  invalid-IV and no SR/TE records. No relabels anywhere.
- prompt-collision dedupes: holdout 0, IV 43, SR/TE 16 (all
  context-invariant / single-member-enumeration duplicates,
  reported per batch, never padded)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS profiles over
  this ground are deferred to v79; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v78.py finalize` assembled the IV + SR/TE parts
(351 + 192 = 543) into `train_v78_additions.jsonl` (**485**) and
`dev_v78_additions.jsonl` (**58**) and wrote
`manifest_v78_addendum.json`. By family: train = IV 319 +
SR 83 + TE 83; dev = IV 32 + SR 13 + TE 13 (per-part split
counts in the manifest).

Strict coverage (v3_coverage.py accounting, file set = v77 set +
v78 train/dev additions): **75,092 raw / 39,756 normalized**
(of 154,052 / 68,248 eligible; 75,092 raw = 97.5% of the
77,026-path 50% goal) — **+7/+7 vs v77**: seven leaves first
directly evidenced by IV/SR/TE records in the new trees; the
rest of the tranche is depth over already-evidenced leaves, as
planned.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v78 (gated in-generator; independently verified by
verify_v78_holdout.py / verify_v78_iv.py / verify_v78_srte.py,
all 0 errors; holdout re-verified after the train parts landed:
153 checked, 0 errors).
Git freeze check: since the v77 coverage commit aca7d165, only
the v78 plan, generator, verifiers and v78 files were created —
no v1–v77 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v78: **train 108,398 + 485 = 108,883**;
dev (incl. base) 4,970 + 58 = 5,028; holdouts 11,936 + 153
(v78) = 12,089.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, and in the v78 plan
§1 for Cisco-IOS-XE-track), VRF_DEF_MUST, NO_RENDERER for PV on
the new families.
MILESTONE: with v78 the domain, hw-module and redundancy trees
have IV/SR/TE depth over all 51 yangson-arbitrable classes from
the fresh §1 probe (the redundancy group/vpn leaf-list class
keeps valid-IV records only, per the drops summary). The §1
inventory also leaves 234 further GO classes in smaller
never-covered subtrees (radius-server 14, clock 14, login 13,
identity 12, snmp 11, access-session 10, user-name 10, ldap 9
and others) probed and inventoried for later tranches.
Next frontier: RS profiles over the v78 ground in v79 (the
v76→v77 pattern), then cross-family compositions or further
new arbitrable ground from the §1 inventory. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v77).
