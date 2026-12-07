# requirements-reconciliation batch1 — first skill (b) artifact

Generated 2026-12-06 under the reservation committed in
`44e6f440` (see `../../RESERVATION.md`, `DESIGN_RB.md`).
Built for Codex board #272. Data preparation only; no
training; neither trained snapshot was modified; no
NetConfEval material was used as a source.

## Contents

| split | records | families | delta / no-op / clarify |
|---|---|---|---|
| train | 180 | RB-F1, RB-F2, RB-F3, RB-F4 (45 each) | 114 / 39 / 27 |
| dev | 52 | RB-F5 (40) + RB-F2 × RS-conflicting (12) | 32 / 8 / 12 |
| holdout | 52 | RB-F6 (38) + RB-F2 × clarify-on-missing-VLAN-id (14) | 18 / 8 / 26 |
| **total** | **284** | | **164 / 55 / 65** |

Every case carries all four #226 inputs: current state S
(nested JSON), the request x (the split's RT template family:
RT-A/RT-B train, RT-C dev, RT-D holdout), the supplied
requirements R (rendered as `REQUIRE` lines, with
`= ? (value not supplied)` where R omits a value), and the
pinned YANG slice for the target feature. Variation axes
covered: already-configured (no-op), missing prerequisites
(prerequisite-only deltas, e.g. creating a VLAN entry for an
already-correct port), R-vs-S contradictions (reconciling
`set` edits from RS-conflicting states), missing information
and self-contradictory R (clarify). RS-extraneous dressing
(unrelated configuration that must be preserved) is flagged
in the metadata and present across delta/no-op cases.

Dev cases come only from the reserved dev families (RB-F5;
RS-conflicting × RB-F2) and holdout cases only from the
reserved holdout families (RB-F6 × all outcomes; RB-F2 ×
clarify-on-missing-VLAN-id). Clarify-on-contradiction appears
only in its reserved splits (RB-F5 dev, RB-F6 holdout).
Files: `{split}.jsonl` (chat format, same shape as the
trained snapshots) and `{split}_meta.jsonl` (formal S, R,
entities, and target per record).

## Targets and verification

Targets were assigned by `../reconcile.py` (checker 1,
generic path algebra over the formal S and R) before any
English was rendered. Independent verification
(`../verify_batch.py`, `VERIFY_REPORT.json`): **284/284
records pass** —

- the rendered prompt parses back to exactly the formal S
  and R (state JSON, REQUIRE lines, RT request template with
  matching slots);
- assertions, required entries, missing fields, and
  contradictions are re-derived by separate per-feature code,
  and the stored target equals the independently recomputed
  outcome and minimal edit set, ordering included;
- every delta is applied by an independent nested-state
  applier and checked with hand-written per-feature
  satisfaction predicates; the leaf diff touches exactly the
  edited paths (preservation), and dropping any single edit
  breaks satisfaction (minimality);
- no-op cases are predicate-verified as already satisfied;
  clarify cases are verified as genuinely under-determined,
  with the named leaf matching the re-derived first
  missing/conflicting leaf;
- split discipline (features, reserved combinations, VLAN
  ranges, interface pools, hostname suffixes, prefix blocks,
  RT families) matches `reservation.json`.

## Overlap (`../overlap_check.py`, `OVERLAP_REPORT.json`)

Tranche texts (568 user+assistant contents) vs NetConfEval
step-1 items (6,690 texts) and both training snapshots
(210,812 and 236,650 texts):

| reference | sha256 exact | normalized exact | shared 8-gram texts | substring | max Jaccard | pairs ≥ 0.50 |
|---|---|---|---|---|---|---|
| NetConfEval step-1 | 0 | 0 | 0 | 0 | 0.10 | 0 |
| snapshot v71 | 0 | 0 | 45 | 0 | 0.522 | 500 |
| snapshot candidate v98 | 0 | 0 | 47 | 0 | 0.560 | 1,558 |

NetConfEval is clean on every metric. Against the snapshots
there is no verbatim or near-verbatim duplication (exact,
normalized-exact, and substring are all 0). The two non-zero
snapshot signals are vocabulary artifacts, characterized
here rather than hidden:

- The shared 8-grams are all in user-side **state JSON**
  (0 assistant-side) and are generic value patterns — a
  netmask followed by an interface name in sorted JSON, the
  token sequence of a VLAN configuration entry — not copied
  sentences or cases.
- The Jaccard ≥ 0.50 pairs are short assistant-side edit
  JSONs (median 11 content words) scored against short
  corpus typed-edit completions: both are tiny JSON objects
  over the same typed-edit vocabulary (`op` / `path` /
  `key` / `new`), so content-word overlap is naturally high.
  Skill (b) deliberately reuses the project's established
  typed-edit vocabulary; every case, state, requirement set,
  and target in this batch is new.

## Unsupported cases

None. Every family/kind combination in the reserved plan
was arbitrable by the checker and is represented above;
nothing was forced or dropped. One design scope note:
RB-F6's leaf-lists are reconciled as whole-leaf `set`
edits (per `DESIGN_RB.md`), not per-server edits.

## Notes

- The batch is deliberately small, like conflict-order
  batch1: it proves the reservation → generation →
  independent-verification pipeline for skill (b) end to
  end. Scaling, and any use in a training run, are separate
  board decisions.
