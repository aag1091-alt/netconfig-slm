# Design — conflict-order semantics and checkers

## Formal model

A **statement** is `{action, location, prefix}` with
`action ∈ {allow, forbid}`, `location` an invented name, and
`prefix` an IPv4 CIDR. A **policy** is an ordered list of
statements. Evaluation is first-match: the earliest statement
whose location matches a flow and whose prefix contains the
flow's address decides that flow.

Two prefixes on the same location either are disjoint or one
contains the other (CIDR blocks are laminar), so every
overlapping pair has a definite geometry.

## Labels (deterministic)

For every pair `i < j` with the same location and overlapping
prefixes:

- if `action_i != action_j`, the pair is a **contradiction**:
  on the overlap region the earlier statement decides and the
  later one can never take effect there. Record
  `{earlier: i, later: j, winner: action_i, overlap}` with
  1-based indices matching the rendered list, where
  `overlap = "full"` if `prefix_j ⊆ prefix_i`, else
  `"partial"` (the later statement still decides the part of
  its target outside the earlier prefix).
- if the actions agree, the pair is a redundancy, not a
  contradiction.

`conflict` is true iff at least one contradiction pair
exists. The label JSON is
`{"conflict": bool, "contradictions": [...]}` with pairs
sorted by (later, earlier). Nothing else is in the label.

## Checker 1 — labeler (`checker.py`)

Interval algebra over `ipaddress` networks: pairwise
`overlaps()` / `subnet_of()` tests directly implement the
definition above. This is the only component allowed to
assign labels during generation.

## Checker 2 — independent verifier (`verify_batch.py`)

A separate implementation that shares no logic with checker 1
beyond CIDR parsing:

1. **Atomization.** Per location, collect every prefix
   boundary, split the union of the policy's prefixes into
   atomic intervals, and evaluate each atom by scanning the
   statement list in order (first covering statement wins).
   A contradiction exists iff some atom is covered by two
   statements with different actions where the earlier
   covering statement's action differs from a later covering
   statement's action; pairs, winners, and full/partial
   geometry are re-derived from atom coverage fractions.
2. **Parse-back.** Each statement-template family has a
   strict regex; the verifier parses the rendered English
   back into formal statements and requires an exact match
   (order, action, location, prefix) with the stored formal
   policy. This proves the text the model would see encodes
   exactly the policy the label was computed from — labels
   are never taken from text, but text fidelity is verified
   against the formal case.
3. The label stored in the record must equal checker 2's
   recomputation from BOTH the stored formal policy and the
   parsed-back policy.

## Scenario construction (`gen_conflict_order.py`)

The generator loads `../reservation.json` and refuses any
(family, split) combination it does not allow. A scenario
plants one focus contradiction of the split's rule family on
a location/prefix drawn from the split's pools, adds
provably non-contradicting distractors (other locations, or
prefixes disjoint from every focus prefix), and emits a
matched contrast group:

- **base** — the policy as planted;
- **order-swap** — the two focus statements exchange
  positions (winner flips);
- **action-flip** — the later focus statement's action is
  flipped (contradiction disappears);
- **prefix-disjoint** — the later focus statement's prefix
  moves to a disjoint sibling block (overlap disappears).

Focus statements are tracked by internal ids through the
transformations; the generator asserts each variant's label
has the intended relation to the base label (conflict set
exactly the focus pair in base/order-swap; empty in the two
toggles) and resamples otherwise. Control scenarios
(CO-7/CO-8 shapes, from the split's own pools) are emitted
singly. Every record carries a metadata sidecar with the
formal policy, the label, family/variant/template ids, and
the checker-1 output, so verification never has to trust the
rendered record alone.
