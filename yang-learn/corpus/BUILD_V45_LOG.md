# Corpus v45 build log — DEPTH tranche 43 (IV + SR/TE, LISP rest-of-tree)

Plan: `yang-learn/CORPUS_V45_PLAN.md` (commit 16aaaf3, committed
BEFORE any v45 generation). Baseline: corpus total **84,900
train**, dev (incl. base) 3,771, holdouts total 4,820. Coverage
after v44 (strict): **74,976 raw / 39,640 normalized** (97.3% of
the 77,026 goal). Method: pyang facts only, yangson verdicts
only, fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Probes (plan §1, pre-generation, 2026-12-03): 54 yangson
instances over 27 candidate classes drawn from the 206
must/when-free range/enumeration facts under
`/native/router/lisp/` that v24 did not use — ALL 27 GO (25
range classes incl. the site-id / RLS-weight / LS-weight
list-bearing classes, + the site service-etr address-family and
extranet service-type enumerations), 0 NO-GO. The remaining
~179 unprobed candidates (deeper list-nested / route-import
subtrees) stay unprobed headroom, never generated.

## Batch 1 — Holdout-v45 (2026-12-03)

Generator: `gen_corpus_v45.py holdout`. IV + SR/TE from
reserved material only (plan §2): NEW holdout names LS-RES45 /
RLS-RES45 / S-RES45 / EXT-RES45, addresses 10.98.0.x, SR/TE
base domain-id 9800 and per-class value pools disjoint from
the train pools and from v24's reservations.

- total **111**: instance_validity 79, state_reconstruction 16,
  typed_edit 16
- yangson drops: 0 (IV 0, SR/TE 0); prompt-overlap dedupes: 0 —
  zero-overlap gate inside the generator (against all v1–v44
  train/dev files, parts_v3–parts_v44, holdout-v3–v44,
  held_out_v3, bench v1) passed before writing
- independent verification: `verify_v45_holdout.py` (fresh code:
  split field, v24-holdout-marker exclusion, zero overlap vs all
  other files, yangson re-validation of every instance / before /
  after file, independent apply-check): **111 checked,
  0 errors** (first run clean)

## Batch 2 — IV LISP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v45.py iv_lisp_rest`. The 22 §1
plain-container range classes (two rounds: boundary bads/valids
plain, then bads with a domain-id companion + mid valids), the
3 list-bearing range classes (site-id, RLS ipv4 weight, LS
priority-and-weight weight) and the 2 enumeration classes.

- generated **202** records; yangson drops **0**; prompt
  dedupes **0**
- final **202**: instance_validity 202 (invalid 98 / valid 104);
  splits train 186 / dev 16
- independent verification `verify_v45_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v45, holdout-marker
  exclusion, yangson re-validation with expected node):
  **202 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE LISP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v45.py srte_lisp_rest`. Paired
state_reconstruction / typed_edit scenarios over the §1
plain-container range classes: 12 set classes × 4 variants,
6 add classes × 4 variants, 4 unset classes × 4 variants
(88 scenarios).

- generated **176** records; yangson drops **0**; prompt
  dedupes **0**
- final **176**: state_reconstruction 88 / typed_edit 88;
  splits train 166 / dev 10
- independent verification `verify_v45_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v45 and the IV part,
  holdout-marker exclusion, yangson validity of every
  before/after file, independent apply-check): **176 checked,
  0 errors** (first run clean)
