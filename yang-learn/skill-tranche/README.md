# skill-tranche — skill-driven synthetic data (data preparation only)

A new data line, separate from the yang-learn corpus tranches
and from both frozen training snapshots. It builds targeted
contrast data for two skills identified from aggregate failure
categories (board #220/#224 design, #226 requirements
contract, #267/#269 execution):

- **conflict order** — detecting contradictions in ordered
  policy statements, where which statement wins depends on
  order (the dev diagnosis found forbid-then-allow
  contradictions are missed most).
- **requirements reconciliation** — mapping supplied feature
  requirements R onto a current state S as a verified minimal
  typed delta, a no-op, or a clarify (first batch built:
  `requirements_reconciliation/batch1/`).

Method, per the approved design:

1. Independent dev/holdout groups are reserved BEFORE
   generation — whole rule, template, state, and entity
   families held out (`RESERVATION.md`, `reservation.json`).
2. Formal cases are generated from policy semantics with
   invented entities; labels are computed by a deterministic
   checker before any English is written.
3. Matched contrasts: within a scenario group, a single toggle
   (order, action, prefix) flips the label.
4. Labels are re-derived by a second, independent checker
   path, and the rendered English is parsed back and compared
   against the formal case.
5. Every batch ships with overlap checks (exact / normalized /
   8-gram / substring / Jaccard) against NetConfEval and both
   training snapshots.

Hard rules: no training from this package is authorized here;
neither trained snapshot is modified; no NetConfEval records
or paraphrases are source material; benchmarks stay frozen.
