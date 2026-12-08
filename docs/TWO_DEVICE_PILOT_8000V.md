# Two-device pilot — Catalyst 9000 (switch) × Catalyst 8000V (router)

Drafted 2026-12-08 as prep only, per board #331/#332/#335/#336/#362.
No generation or training for the new target is launched by this draft.
The v143 snapshot, its benchmark, benchmark v0.1, and all sealed
holdouts are untouched by this pilot.

## Targets

| ID | Device role | Platform | Release | Lab target |
|----|-------------|----------|---------|------------|
| T1 | Switch (existing corpus target) | Catalyst 9000 / 9000v | IOS XE 26.2.1 | existing pinned 26.2.1 schemas |
| T2 | Edge router (new, second device role) | Catalyst 8000V | IOS XE 26.2.1 (CML 2.11 image 26.02.01) | CML node — **PENDING** (see inventory pin below) |

Same-release pairing is deliberate (#335): it isolates the platform /
device-role variable from the release variable. The second cat9k
release from #331 remains a small compatibility control, not part of
this minimal matrix.

## Router YANG inventory pin — status and what's still needed

**Status: NOT pinned. Candidate only.**

- Candidate source already on disk: the published 26.2.1 bundle at
  `bundles/xe-2621/`, which ships `yang-set-c8000v.xml` (the sample
  ietf-yang-library module list for C8000v/ISRv) and
  `capability-c8000v.xml` (sample NETCONF hello). These are Cisco's
  published samples for the release, **not** a capture from an actual
  lab node, so they do not pin the inventory.
- Still needed to pin, in order:
  1. A running CML 2.11 node with the Catalyst 8000V 26.02.01 image
     actually accessible. This is license-gated (Avinash's CML
     license) — **device-dependent, PENDING**.
  2. The live node's NETCONF hello capabilities.
  3. The live node's ietf-yang-library modules-state, diffed against
     `yang-set-c8000v.xml`; every module whose on-device revision,
     feature set, or deviation list differs from the published sample
     is recorded as a delta.
  4. `get-schema` retrieval for any module whose on-device content
     differs from the bundle copy in `bundles/xe-2621/`.
  5. The enabled-feature set (from `Cisco-IOS-XE-features` /
     yang-library feature lists) for the router, since feature-gated
     subtrees decide which corpus paths transfer.
- Until steps 1–5 are done, no router example is generated and no
  transfer rate is quoted: reuse / revalidate / regenerate rates are
  measured from this pilot, not extrapolated from path counts (#331).

## Minimal two-device case matrix

One shared intent, one platform-specific workflow per side,
preservation, clarification, and unsupported cases. Expected state
diffs are authored independently of any model output (#331/#332).

| # | Case | T1 switch | T2 router | Checks |
|---|------|-----------|-----------|--------|
| 1 | **Shared intent:** configure an IPv4 address on an existing routed interface; preserve all unrelated settings | supported | supported | intent, preservation, render, expected state diff on both targets — the transfer measurement |
| 2 | Access-port provisioning: data VLAN + voice VLAN on an access port | supported | **unsupported** — must not render switchport config; refuse/clarify | render (T1), unsupported handling (T2) |
| 3 | Trunk VLAN list: add one VLAN vs replace the whole list (add-vs-replace semantics) | supported | n/a (platform-specific) | intent, render, expected diff distinguishes add from replace |
| 4 | Routed-interface edit with a missing prerequisite (no prefix length supplied) | clarify | clarify | clarification scored separately; no guessed value rendered |
| 5 | Unchanged control: request restates the interface's current state | no-op | no-op | expected diff is empty on both targets |
| 6 | Preservation probe: edit one leaf on an interface that also carries description, MTU, and an ACL reference | supported | supported | preservation — every unrelated leaf byte-identical in the resulting state |

## Scoring and validation rules

- Phase-2 axes scored **separately** (#331): intent, preservation,
  clarification, render, lab readback. No single blended score.
- Schema-validator results and actual device acceptance are reported
  as different things. Lab readback, when it exists, is from a CML
  virtual node and is labelled **virtual**; real-hardware evidence is
  kept separate and none exists yet.
- Fresh cross-device task groups for this pilot are reserved as the
  portability track's holdouts and stay out of all training.
  Benchmark v0.1 stays immutable; the portability track is versioned
  separately.
- No fleet or on-switch claims without readback plus device resource
  measurements (#331).

## Device-dependent checks — all PENDING

- [ ] CML 8000V node reachable under Avinash's CML license
- [ ] NETCONF hello + ietf-yang-library captured from the live node
- [ ] Router module inventory pinned (deltas vs published yang-set recorded)
- [ ] Case 1 and Case 6 lab readback on the router (virtual)
- [ ] Case 2 unsupported-behaviour verified against the real router schema
