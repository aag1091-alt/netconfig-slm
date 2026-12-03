# Corpus v25 build log — DEPTH tranche 23 (RS, router LISP profiles)

Plan: `yang-learn/CORPUS_V25_PLAN.md` (commit dd4a895, before any
v25 generation). Direction: Avinash's standing dataset-only
direction (2026-11-30), clarified 2026-12-02 — generation runs
freely; LISP RS is the next depth frontier after IS-IS RS (v23)
and LISP IV/SR/TE (v24). Method: pyang facts only; RS verdicts
via in-generator declarative predicates, independently
re-evaluated from prompt text by fresh checker code (v23
precedent); scoped library unmodified (B1 stands, BGP/RIP
PM-only). $0 spend, no training. Publishing: push + coverage
Pages refresh authorized (2026-12-02); the slm.aag1091.com
public-log clone is not touched (v23 run's execution-risk
check; its v23–v25 rows stay pending).

Baseline (line-counted 2026-12-02): train 77,963 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24
192); dev (incl. base) 3,281; holdouts 250 (v3) + 223 (v4) +
307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) +
90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) + 90 (v16)
+ 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) + 90 (v21) + 43
(v22) + 120 (v23) + 69 (v24) = 2,524.
Coverage after v24: 74,936 raw / 39,600 normalized of 154,052 /
68,248 eligible (97.3% of the 77,026-path 50% goal). This is a
depth tranche over leaves already PM/IV/SR/TE-evidenced in
v5/v6/v24, so coverage is expected to stay flat; the gain is RS
depth on a previously RS-uncovered family.

Probes (plan §1, run pre-generation 2026-12-02): all ten
rule-target leaves are constrained facts in the wide pyang
supply via `gen_corpus_v4.wide_facts` (module Cisco-IOS-XE-lisp,
revision 2026-08-01 for every one) — control-packet mtu, ddt
cache-limit, domain-id, multihoming-id, other-xtr-probe period,
publication-delete-timer, site-registration warning-threshold,
ipv4 path-mtu-discovery max, service ipv4 encapsulation, site
address-family. Ranges/enumerations are the v24 §1
yangson-probed values. NO-GO: none.

Reservations (plan §2, fixed before generation): holdout
profiles P45/P46 are reserved — never in any train/dev record
(the generator asserts no train/dev prompt or completion
contains "profile P45" or "profile P46"); train profiles are
P39–P44. Holdout-v25 is generated FIRST. Design guard (v23
lesson): every profile targets four DISTINCT leaves, so no
in-profile prompt can collide across rules.


## Batch 1 — Holdout-v25 (2026-12-02)

Generator: `gen_corpus_v25.py holdout`. RS from reserved
profiles only (plan §2): P45/P46.

- total **120**: revised_schema 120 (2 profiles × 4 rules × 15
  questions)
- prompt-collision dedupes: 0 (zero-overlap gate inside the
  generator against all v1–v24 train/dev files, parts_v3–v24,
  holdout-v3–v24, bench v1 passed before writing)
- independent verification: `verify_v25_holdout.py` (fresh code:
  split field, reservation — P45/P46 only, zero overlap vs all
  prior files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **120 checked,
  0 errors** (first run reported 15 "could not re-evaluate" on
  the P46 pair rule — the fresh checker's value extraction
  counted the digit inside "ipv4" as a third value; the checker
  now matches values on word boundaries only, data untouched,
  re-verified clean — the v23 verifier-bug precedent)

Note: `gen_corpus_v25.py`, `verify_v25_holdout.py`,
`verify_v25_rs.py` and `verify_v25_common.py` were written after
the plan commit dd4a895 and are committed with this batch (same
as v23/v24); no v25 generation preceded the plan commit.


## Batch 2 — RS LISP (2026-12-02)

Generator: `gen_corpus_v25.py rs_lisp`. Profiles P39–P44
(plan §2), each 4 rules × 15 questions over four distinct
leaves.

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v25: **0 dropped** (the plan's distinct-leaf guard
  removed the v23 P32-style in-profile collision by
  construction)
- final **360**: revised_schema 360; verdicts allowed 219 /
  not_allowed 141; splits train 335 / dev 25 (group-ordered
  quota 24, v23 precedent)
- independent verification `verify_v25_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v25, holdout-profile
  exclusion, verdict re-evaluation from prompt text):
  **360 checked, 0 errors**; holdout-v25 re-verified in the
  same run: **120 checked, 0 errors**
