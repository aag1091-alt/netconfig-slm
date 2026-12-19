# Increment 1 — machinery built and proven (2026-12-18)

Implements the three independent components per the scaffold contracts
and proves them end-to-end on the F1 (access/voice/trunk) contrast
group. No training yet; the candidate graded here is the oracle's own
outcome rendered as a candidate (a machinery sanity path), plus
deliberate negative candidates.

## Components (independent code paths, no shared definitions beyond
the schema and the case-record format; neither imports another)

- `generator/gen_cases.py` — builds case records {request, recipe
  (text + structured), starting state, prompt, metadata}. Never emits
  expected states or decisions.
- `oracle/oracle.py` — computes decision + expected final state +
  labeled negative controls from recipe + starting state; validates
  every starting and expected state with yangson against the scoped
  library (unmodified). Permission decisions come from the recipe's
  explicit flags only.
- `grader/grader.py` — its own edit applier and leaf-diff; a pass
  requires decision match AND exact applied-state equality with the
  expected state AND yangson validity of the applied state. Clarify
  passes only with zero edits and a non-empty question. Replan check:
  the grader re-verifies with its own leaf lookups that the applied
  state satisfies every recipe requirement.

## F2 semantics probe (done first, shapes the oracle)

Routed-port facts were verified against the scoped modules before any
F2 code: a routed entry needs `switchport-conf {switchport: false}`;
the interface OSPFv3 area binding is schema-invalid until router
OSPFv3 carries the matching IPv4 address-family entry (per-VRF when
the port is VRF-bound); that entry is in turn invalid until the VRF
definition with IPv4 address family exists. The whole prerequisite
chain is must-enforced by yangson, so an oracle that omits a
prerequisite produces an invalid expected state and raises.

## F1 contrast group — 14 cases (`data/f1_group.jsonl`,
outcomes `data/f1_group_outcomes.jsonl`, scores
`data/f1_group_scores.jsonl`; runner `run_e2e.py`)

Decisions: 10 edit / 3 clarify / 1 no-op. Coverage: full edit (3
edits), partial edits (1–2 edits: access met, trunk met, voice met,
data-only), no-op, ask-first vs may-replace on the identical
state+request (f1g-06 clarify / f1g-07 edit), goal flip pair,
lookalike bystander (neighbor phone port with voice 137), trunk
superset retention, clarify-with-other-facts-missing (zero partial
changes, f1g-14).

Results:
- Oracle-perfect candidates: **14/14 PASS**; all 6 contrast groups
  ALL PASS.
- Deliberate negatives on f1g-01, both **CAUGHT** (grading fails):
  - wrong-key (desk edits addressed to bystander Gi1/0/17):
    failure class **preservation** (2 preservation violations);
  - dropped-VLAN (correct edits + trunk removal of unrelated
    VLAN 81): failure class **preservation** (1 violation).
- Wrong-decision fixtures also caught: edit where clarify is
  required, and clarify where an edit is required (both
  **wrong_decision**).
- Oracle negative controls: 20 states across the edit cases
  (dropped-VLAN and bystander-description variants), all differ from
  their expected states and all 20 are yangson-VALID — validity
  alone would pass every one of them; the state-exact grader is what
  catches them.

## Files

- `generator/gen_cases.py`, `oracle/oracle.py`, `grader/grader.py`
- `run_e2e.py`
- `data/f1_group.jsonl`, `data/f1_group_outcomes.jsonl`,
  `data/f1_group_scores.jsonl`

## Addendum (same day, Increment 2 hygiene)

The F1 scene gained a fourth port (a copier on Gi1/0/18) so no pilot
starting state can coincide with any of the reference packet's 24
starting trees (the packet is dev-only and must never be trained on;
the first leakage pass found 10 state collisions in lineage A).
All 14 cases, outcomes, and results above are unchanged after the
re-run; see LEAKAGE.md for the final zero-overlap verification.
