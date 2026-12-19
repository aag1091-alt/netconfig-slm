# Increment 2 — F2 family, both directions, splits + leakage (2026-12-18)

## F2 contrast group (`data/f2_group.jsonl`, runner `run_e2e_f2.py`)

12 hand-specified cases for the routed family (routed L3 port in
VRF BLUE + OSPFv3 process 1 area 0, bystander routed port in VRF RED
and an L2 printer port in every scene). Decisions: 8 edit / 3 clarify
/ 1 no-op. Coverage: full build from nothing (6 edits incl. both
global prerequisite creations), prerequisites pre-met (4 edits),
missing-prerequisite without permission (clarify), partial interface
(1 edit), no-op, VRF/IP conflict pair (clarify vs 2-edit replace),
prerequisite partially met (5 edits), area conflict pair, L2-to-routed
conversion (4 edits), VRF definition present but missing its IPv4
address family (6 edits).

Results: oracle-perfect candidates **12/12 PASS**. Deliberate
negatives, all CAUGHT:
- prerequisite-skip (interface facts set, global creations omitted):
  applied state breaks the schema's must chain — **invalid_state**,
  yangson_valid=false;
- wrong-area (area 9 for 0): **preservation** class, schema-valid;
- edit where clarify is required: **wrong_decision**.
Oracle negative controls for the group: 16.

The prerequisite chain is enforced by the scoped schema itself
(probed before coding): interface OSPFv3 area requires the router
OSPFv3 IPv4 address-family entry for the port's VRF; that entry
requires the VRF definition with IPv4 address family; routed facts
require `switchport-conf {switchport: false}`. One generator bug was
found and fixed by this enforcement (a global-table area binding
needs the unicast address-family entry; the first F2 group draft
omitted the bystander's own VRF definition).

## Generation directions and splits

Both directions implemented per the plan:
- backward: satisfied configuration minus a dependency-closed subset
  of required facts, plus conflict variants (different voice VLAN /
  VRF / IP / area values);
- forward: independently composed starting states with unrelated
  settings and lookalikes (seeded), outcomes derived by the oracle.
Contrasts included: hold-request-fixed/vary-state groups and
hold-state-fixed/vary-one-thing pairs (permission flips and goal
flips in both hand groups).

Splits are by lineage (disjoint ports, VLAN/VRF/IP values, wording
templates): train lineage A, dev lineage B.
- `data/cases_train.jsonl`: **161 cases** (pool 168, 7 dropped for
  prompt collisions with the hand groups / dev / themselves — dropped,
  never relabeled). Decisions: 124 edit / 27 clarify / 10 no-op.
  Directions: 82 backward / 79 forward available to the arms.
- `data/cases_dev.jsonl`: **74 cases**. Decisions: 56 edit / 13
  clarify / 5 no-op.
- Oracle negative controls: 248 (train) + 82 (dev) + 20 (F1 group)
  + 16 (F2 group).

## Leakage (`LEAKAGE.md`, `leakage_check.py`)

sha256 over prompt text (corpus convention); the reference packet is
compared at starting-state level because its prompt format differs.
Zero overlap confirmed against: corpus train (239,106 prompts
hashed), corpus dev (15,570), corpus holdouts (50,305), the corpus
benchmark file (209), bench214 (214), operator_cases_v1 (10), the
independent benchmark (366), and the 96 reference cases' starting
states (24 unique trees); pilot splits/groups are mutually disjoint.
operator_cases_v2 was NOT opened — filename-level record only
(eval_cases.jsonl, manifest_eval.json present; sealed per plan).

The first leakage pass caught a real problem: 10 lineage-A starting
states coincided with reference-packet trees. Fixed by adding a
fourth (copier) port to every F1 scene, making pilot states
structurally distinct from the packet's trees; re-check passes.
