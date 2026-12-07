# conflict-order batch1 — first skill-tranche artifact

Generated 2026-12-06 under the reservation committed in
`44e6f440` (see `../../RESERVATION.md`, `../../DESIGN.md`).
Data preparation only; no training; neither trained snapshot
was modified; no NetConfEval material was used as a source.

## Contents

| split | records | families | conflict true/false |
|---|---|---|---|
| train | 180 | CO-1, CO-2, CO-3 (42 contrast groups = 168) + CO-7/CO-8 controls (12) | 84 / 96 |
| dev | 52 | CO-5 (12 groups = 48) + controls (4) | 24 / 28 |
| holdout | 52 | CO-4 (12 groups = 48) + controls (4) | 24 / 28 |
| **total** | **284** | 66 contrast groups + 20 controls | 132 / 152 |

Each contrast group is one planted scenario rendered as four
matched variants — base, order-swap (winner flips),
action-flip (contradiction removed), prefix-disjoint
(overlap removed). Dev and holdout cases come only from the
rule/template/entity families reserved for those splits.
Files: `{split}.jsonl` (chat format, same shape as the
trained snapshots) and `{split}_meta.jsonl` (formal policy,
label, family/variant/template ids per record).

## Labels and verification

Labels were assigned by `../checker.py` (checker 1, interval
algebra over the formal policy) before any English was
rendered. Independent verification (`../verify_batch.py`,
`VERIFY_REPORT.json`): **284/284 records pass** —

- the rendered English parses back to exactly the formal
  policy under strict per-template regexes;
- an atomization-based second checker re-derives every label
  from both the formal and the parsed-back policy;
- split discipline (locations, prefix blocks, families,
  templates) matches `reservation.json`;
- contrast-group structure checks pass for all 66 groups
  (swap preserves the statement multiset and flips the
  winner; each toggle changes exactly one field and clears
  the conflict).

## Overlap (`../overlap_check.py`, `OVERLAP_REPORT.json`)

Tranche texts (568 user+assistant contents) vs NetConfEval
step-1 items (6,690 texts incl. bench prompts) and both
training snapshots (210,812 and 236,650 texts):

| reference | sha256 exact | normalized exact | shared 8-gram texts | substring | max Jaccard | pairs ≥ 0.50 |
|---|---|---|---|---|---|---|
| NetConfEval step-1 | 0 | 0 | 0 | 0 | 0.04 | 0 |
| snapshot v71 | 0 | 0 | 0 | 0 | 0.20 | 0 |
| snapshot candidate v98 | 0 | 0 | 0 | 0 | 0.20 | 0 |

## Notes

- Skill (b), requirements reconciliation, is reserved only
  (see `../../reservation.json`); no cases built yet.
- The batch is deliberately small: it proves the reservation
  → generation → independent-verification pipeline end to
  end. Scaling, and any use in a training run, are separate
  board decisions.
