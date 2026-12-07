# Design — requirements-reconciliation semantics and checkers

Skill (b) of the skill-tranche (board #226 requirements
contract, #272 execution). Inputs = current state S + request
x + supplied feature requirements R + pinned YANG slice.
Targets = verified minimal typed delta / no-op / clarify.
Reservation: `../reservation.json` (feature families RB-F1..F6,
state families RS-*, split-disjoint entity pools).

## Formal model

**State S** is a nested JSON object in a simplified
IOS-XE-native shape. Flattened, it is a set of facts:

- entry facts: `interface/GigabitEthernet[1/0/5]` exists;
- leaf facts: `interface/GigabitEthernet[1/0/5]/ip-address =
  10.218.5.1`.

List paths and keys: `interface/GigabitEthernet` and
`interface/TenGigabitEthernet` (key `name`),
`vlan/configuration-entry` (key `vlan-id`), `ip/route` (keys
`prefix`, `mask`), `ip/access-list/extended` (key `name`) with
nested `rule` (key `seq`). Leaf-lists `ntp/servers` and
`ip/name-servers` are single set-valued leaf facts.

**Requirements R** is a list of requirement objects, one per
feature instance. Each object deterministically expands to
leaf assertions (path = value) plus entry requirements:

| feature | object fields | assertions |
|---|---|---|
| RB-F1 interface IPv4 | interface, address, mask | entry; `ip-address`, `ip-mask` |
| RB-F2 VLAN/switchport | interface, vlan | entry; `switchport/mode = access`, `switchport/access-vlan`; entry `vlan/configuration-entry[vlan]` |
| RB-F3 static route | prefix, mask, next_hop | entry `ip/route[prefix,mask]`; `next-hop` |
| RB-F4 OSPF interface | interface, process, area | entry; `ospf/process-id`, `ospf/area` |
| RB-F5 ACL entries | acl, rules[{seq, action, source, destination}] | ACL entry; per rule: rule entry + 3 leaves |
| RB-F6 NTP/DNS | ntp and/or dns server lists | `ntp/servers`, `ip/name-servers` (set-valued) |

A field may be **absent-valued** (`null` in the formal object):
the requirement names the setting but supplies no value
(e.g. RB-F1 without a netmask, RB-F2 without a VLAN id,
RB-F6 `ntp: null`). R is rendered as `REQUIRE` lines, one per
assertion, with `= ? (value not supplied)` for absent values,
so the rendered R carries exactly the formal R.

## Reconciliation semantics (deterministic)

Applied in this precedence order:

1. **Missing information.** If any required field is
   absent-valued, the target is
   `{"outcome": "clarify", "reason": "missing-information",
   "detail": <leaf path>}` — no guessing, regardless of S.
2. **Contradictory requirements.** If two assertions in R
   demand different values for the same leaf path, the target
   is `{"outcome": "clarify", "reason":
   "contradictory-requirements", "detail": <leaf path>}`.
3. **Delta / no-op.** Otherwise let F be the assertion set.
   The minimal delta is: an `add_entry` edit for every
   required entry absent from S (including prerequisite
   entries: an entry that owns an asserted leaf, and the VLAN
   entry behind an access-VLAN assignment), then a `set` edit
   for every asserted leaf whose value in S differs. Edits
   are ordered: `add_entry` edits first (sorted by path),
   then `set` edits (sorted by path). `add_entry`'s `new`
   carries key fields only; all non-key values arrive via
   `set`. If the delta is empty, the target is
   `{"outcome": "no-op", "edits": []}`; else
   `{"outcome": "delta", "edits": [...]}`.

Facts of S that R does not mention are never touched
(preservation), including RS-extraneous dressing.

## Checker 1 — labeler (`reconcile.py`)

Generic path algebra: per-feature declarative expansion of
requirement objects to assertion/entry sets, set operations
against the flattened S, prerequisite closure over entry
ancestors plus the declared VLAN dependency. This is the
only component allowed to assign targets during generation.

## Checker 2 — independent verifier (`verify_batch.py`)

Shares no logic with checker 1 beyond JSON/CIDR parsing:

1. **Parse-back.** The state JSON and the `REQUIRE` lines are
   parsed out of the rendered prompt and must reproduce the
   metadata's formal S and R exactly; the request line must
   match the split's RT template for the feature, with slots
   equal to the metadata entities.
2. **Per-feature predicates.** Satisfaction of R by a state
   is re-derived by hand-written per-feature predicates over
   the nested state (find the entry, compare its fields) —
   not by the labeler's path algebra.
3. **Delta audit.** The stored delta is applied to the
   parsed S with an independent applier; the result must
   satisfy the predicates; the leaf-level diff between S and
   the result must touch exactly the delta's paths;
   minimality is proven by dropping each edit in turn and
   requiring satisfaction to fail.
4. **No-op audit.** S itself must satisfy the predicates and
   R must be complete and self-consistent.
5. **Clarify audit.** The missing field or contradictory
   leaf is re-derived from the formal R by separate code and
   must match the target's `detail`; a clarify is only valid
   when R is genuinely under-determined (checks 1–2 of the
   semantics), never as an escape from a computable delta.
6. **Split discipline** against `../reservation.json`:
   feature/split assignment, reserved combinations
   (RS-conflicting × RB-F2 dev-only; clarify-on-contradiction
   only RB-F5-dev / RB-F6-holdout; clarify-on-missing-VLAN-id
   only RB-F2-holdout), VLAN ranges, interface pools,
   hostname suffix ranges, prefix blocks, RT families.

## Scenario construction (`gen_reconcile.py`)

The generator loads `../reservation.json` and refuses any
(feature, kind, split) combination it does not allow. Each
scenario constructs S and R so an intended outcome arises,
then asserts checker 1's target has that outcome (resampling
otherwise). State families: RS-empty (target feature absent),
RS-partial (a proper subset of the required leaves present
and correct), RS-complete (S satisfies R), RS-conflicting
(S contradicts R on target leaves), RS-extraneous (unrelated
configuration from other features present; recorded as a
flag, combined with the primary family). English — frame,
request sentence, REQUIRE lines — is rendered last from the
split's RT family; targets are never derived from text.
