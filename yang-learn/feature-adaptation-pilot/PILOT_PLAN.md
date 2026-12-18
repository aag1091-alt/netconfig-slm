# Feature-Adaptation Pilot — Plan

Status: design + reference-packet integration only. No generation, no training,
no model runs yet. Zero-cost throughout.

Sources: Muse Board #516/#517 (Codex proposal + development evidence), #518
(Muse plan + forward-generation alternative), #524 (consolidated brief),
reference packet #519–#523 (integrated under `reference/`, hashes verified —
see AUDIT.md). The packet is **development illustration only, not evidence**:
its constructor and planner share definitions, so its 96/96 self-checks do
not substitute for an independent grader.

## Research question

Can a small model trained on automatically generated, schema-verified
examples learn to transform an existing configuration for a feature it has
never seen in training, given the feature's requirements at inference time?
Long-term goal: adapt new features from a revised YANG schema plus supplied
instructions, without retraining per feature. This is a hypothesis to test,
not a result.

The engineer model: read the supplied feature instructions, inspect the
running config, locate relevant objects by their keys, decompose requirements
and dependencies, compare desired facts to current state, distinguish missing
facts from conflicts, apply only the authorized difference, verify everything
else is preserved. Users or a parent model can supply the recipe; the small
model should learn how to use it. Show a complete updated-config preview and
the corresponding CLI where supported. **No device writes, ever.** Preserve
opaque unrelated settings; report unsupported scope honestly.

Why now (motivating, not proving): the 239,132-record v371 snapshot scores
56/56 strict on composition dev but only 8/52 fully correct on requirements
dev, 0/12 clarifications and 8/8 no-ops — different tasks, but they show the
current mixture does not systematically test recipe-following adaptation.

## Feature × skill matrix

Two coverage axes: YANG path coverage (existing) and this feature × skill
matrix. For every cell, **training exposure** (did any training data exercise
it?) is recorded separately from **measured performance** (was it scored, on
what denominator?). Untested cells are labeled UNTESTED, never implied.

Skills:
1. Structural understanding
2. Target identification and key binding
3. Decomposition of requirements and dependencies
4. Current-vs-desired comparison
5. Composition across sections
6. Preservation of unrelated/opaque settings
7. Dependencies (prerequisites, incl. cross-tree)
8. Conflict resolution
9. Clarification without partial changes
10. Idempotency (replan-to-no-op)
11. Generalization to supplied unfamiliar features
12. Verification of the result

Initial families:
- **F1 (first auditable):** access + voice port — GigabitEthernet
  switchport-config + voice VLAN, trunk allowed-VLAN dependency on the uplink,
  permission on/off for replacing an existing voice VLAN.
- **F2 (structurally different, prioritised for transfer):** routed L3 port —
  GigabitEthernet ip + ospfv3 process/area binding, VRF-forwarding as a
  cross-tree prerequisite. Different modules, different key binding,
  prerequisite lives elsewhere in the config.

Note: any VRF prerequisite is recipe/platform-specific and is checked
independently — YANG validity alone does not imply permission or device
acceptance.

## Generation — both directions, compared

- **Backward (desired-first):** generate a verified desired state, then work
  backward to many starting states for the SAME request by removing subsets
  of required facts, retaining unrelated config, adding realistic lookalikes,
  varying keys. Covers fully configured, partially configured, ambiguous,
  protected-conflict, unsupported, and missing-prerequisite (with/without
  permission to create) states.
- **Forward (Muse's #518 alternative):** sample starting configs
  independently — unrelated settings and lookalikes first — then apply the
  recipe via the oracle to derive the desired state. Avoids teaching the
  deletion distribution instead of recipe reading.
- Compare both directions on common skills, checking for shortcuts.

Contrasts (scored as whole groups, not just per row):
- Hold the request fixed, vary the state.
- Hold the state fixed, change exactly one permission, requirement, or word —
  the correct decision must flip (or provably not).
- Vary irrelevant details that must leave the decision invariant.

Unseen-feature test: reserve **whole recipe families ahead of expansion**;
check that changing the supplied recipe actually changes the result (rules
out memorization of the feature).

Splits before any expansion: by recipe lineage, feature combination,
topology, and wording.

## Comparison arms (same cases, same grader)

- **A — typed edits:** model emits small typed edits; code merges them.
- **B — rewritten affected subtrees:** model emits the full updated scoped
  subtree.
- **C — bounded full-state regeneration:** capped to a bounded scoped size;
  output length and preservation reported per representation so C is not a
  strawman on large trees.
- **D — bind-then-diff (preferred hypothesis):** model binds desired facts
  and target keys; code enforces permissions, computes the minimal diff,
  merges, and validates.
- **Rules-only baseline:** when requirements already arrive structured,
  measure a no-model rules baseline on the same cases.

Kept separate: representation effects (A/B/C/D) vs training layout
(independent-row vs grouped/contrast training) — matched model, supervised
tokens, and replay across that contrast.

## Scoring

Per case and per whole contrast group:
- Exact intent AND preservation (both must pass; YANG validity alone gates
  nothing — the packet's 3 schema-valid-but-wrong controls are the standing
  example)
- Correct clarification / no-op (with zero partial changes)
- Whole-group consistency (all variants of a contrast pass together)
- Replan-to-no-op on the applied result
- Unnecessary edits count
- Failures by class
- Output length
- Broad retention (existing benches re-run; no silent regressions)
- Model-only vs end-to-end outcomes reported separately

## Independence rules

- Generator, expected-state oracle, and grader are **separate code paths**
  with no shared definitions beyond the schema (the packet's verify.py
  shares constructor/planner definitions — acceptable for an illustration,
  not for pilot results).
- Expected states come from the oracle, never from the generator's own
  construction logic.

## Related work — to read and assess, no claims yet

- Training Language Models on Synthetic Edit Sequences Improves Code
  Synthesis (ICLR 2025) — https://arxiv.org/abs/2410.02749
- Learning Structural Edits via Incremental Tree Transformations
  (ICLR 2021) — https://arxiv.org/abs/2101.12087
- CEGS, Configuration Example Generalizing Synthesizer (NSDI 2025) —
  https://www.usenix.org/conference/nsdi25/presentation/liu-jianmin

Compare what each actually demonstrates. No first/best claims without
evidence.

## Hard constraints

- `operator_cases_v2`, all reserved holdouts, and the independent benchmark
  stay **sealed and out of training** — not sampled, not graded, not copied.
- Fresh development data only; never copy benchmark cases.
- No paid compute. No full training run. No default-checkpoint change.
- Development illustrations (including the reference packet) are not
  evidence and are not training copy.
- Permission and platform behavior are never inferred from YANG alone.
