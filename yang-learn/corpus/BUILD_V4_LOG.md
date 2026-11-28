# Corpus v4 build log — BREADTH tranches

Plan: `yang-learn/CORPUS_V4_PLAN.md`. Corpus v3 is a frozen checkpoint;
nothing below modifies a v3 file. Accounting by `v3_coverage.py`
(baseline v3 combined: 305 raw / 183 normalized of 154,052 eligible;
goal 77,026 raw).

## Batch 0 — inventory + arbitration probes (2026-11-28)

No records generated. Eligible-leaf inventory from the calibrated
coverage cache; PM supply from a pyang wide load (277 bundle files,
0 load errors): 99,491 constrained leaf facts in the pinned tree.
Per-subtree counts are in CORPUS_V4_PLAN.md §1.

Yangson arbitration probes (scoped library, unmodified) — verdicts:

| subtree | probe result |
|---|---|
| ip/route | GO — valid shapes validate; bad prefix rejected (YangTypeError/pattern) at the expected node; VRF variant + fwd-list interface-next-hop validate |
| interface ip | GO — requires `switchport-conf/switchport=false`; primary/secondary/unnumbered validate; address+unnumbered → SchemaError (choice); switchport=true+address → SemanticError (must) at the expected node |
| router-ospf | GO — container must be qualified `Cisco-IOS-XE-ospf:router-ospf`; area-id accepts uint32 and dotted forms; bad router-id rejected |
| access-list | GO — lists qualified `Cisco-IOS-XE-acl:extended`/`:standard`; sequence is uint64 (JSON string); range ports are `dst-range1/dst-range2` leaf pairs; bad port → RawTypeError (union) at expected node |
| router/bgp | BLOCKED (B1) — RawMemberError qualified and unqualified; Cisco-IOS-XE-bgp absent from the scoped library. PM-only in v4; library extension NOT done (requires re-validation of all prior verdicts) |

Reservations fixed before generation (plan §4): interface lists
FiveGigabitEthernet + TwoGigabitEthernet holdout-only; TwentyFiveGigE
+ HundredGigE excluded from all v4 train; holdout value domains
198.51.100.0/24, 203.0.113.0/24, 2001:db8::/32; OSPF holdout pid
65100 / areas 51, 0.0.0.51; route holdout VRF HO-VRF + topology
holdout-topo; ACL holdout names HOLDOUT-ACL, EVAL-EDGE; RS profiles
P15–P20 train / P21–P22 holdout.

Running coverage: 305 raw / 183 normalized (unchanged).

## Batch 1 — PM breadth (2026-11-28)

Generator: `gen_corpus_v4.py pm`. Type-form records only (v1 format),
facts from the pyang wide load; interface facts at up to 2 concrete
lists per normalized fact (GigabitEthernet preferred, then
Port-channel/Vlan/Tunnel + hash rotation, reserved lists excluded);
non-interface facts at their concrete path with per-subtree caps
(ospfv3 350, bgp-basics 300, aaa/route-map/line/ipv6-top 200).

- generated 4,534 · deduped 0 · final **4,534** (train 4,414 / dev 120)
- by subtree: ospf 809, iface-ip 809, iface-ipv6 534, ospfv3 350,
  bgp-basics 300, acl 287, snmp 165, vrf 122, route 95, ntp 94,
  dhcp 91, iface-admin 78, aaa 200, route-map 200, line 200,
  ipv6-top 200
- independent verification: `verify_v4_pm.py` (fresh pyang load,
  facts re-derived, completions/prompts/reservations re-checked) —
  **4,534 checked, 0 errors**
- coverage (v3_coverage.py, strict rule): **+4,533 raw / +3,864
  normalized** → running **4,838 raw / 4,047 normalized** of 154,052 /
  68,248 (6.3% of the 77,026 raw goal). One PM path resolved to an
  already-covered or duplicate transparent leaf.

## Batch 2 — IV interface IP (2026-11-28)

Generator: `gen_corpus_v4.py iv_ip`. Nine classes over routed-port
states (GigabitEthernet/TenGigabitEthernet/FortyGigabitEthernet/
FastEthernet): addr_pattern, mask_pattern, sec_pattern, mtu_range
(68..18000), helper_pattern, must_switchport (SemanticError class,
accepted per plan), choice_address (SchemaError), v6_prefix_pattern,
v6_linklocal_pattern — each with matched valid controls.

- generated 192 · yangson drops 0 · deduped 0 · final **192**
  (108 invalid / 84 valid)
- independent verification: `verify_v4_iv.py` (raw yangson,
  re-checked verdicts/classes/nodes/prompts) — **291 IV records
  (batches 2+3), 0 errors**
- coverage: +0 new leaves (the classes' leaves were already
  PM-evidenced in batch 1; this batch teaches the judgment form)

## Batch 3 — IV routing + ACL (2026-11-28)

Generator: `gen_corpus_v4.py iv_route`. Classes: route prefix/mask/
metric/tag patterns+ranges, OSPF pid/rid/network/wildcard/area-union,
ACL sequence/action/protocol/port/mask/choice, standard-ACL mask.

- generated 99 · yangson drops 0 · deduped 0 · final **99**
  (78 invalid / 21 valid)
- arbitration findings (intended labels yangson rejected were
  dropped during development, never relabeled):
  - `VRF_DEF_MUST`: route entries under `ip/route/vrf` fire a
    cross-tree must ("create ipv4 vrf first") unless a full
    /native/vrf definition subtree is present — VRF route variants
    dropped from IV/SR/TE scope.
  - `UNCONSTRAINED_UNION`: `fwd-list/fwd` is union {Null0 enum,
    ipv4-address, string} — the free string branch accepts any
    value, so no invalid next-hop case exists; class converted to
    valid-only records (incl. the Null0 form).
  - `NO_RANGE_ORDER_RULE`: dst-range1 > dst-range2 is schema-legal
    (yangson accepts); the class was removed.
  - std-ace prefix form corrected to `ipv4-address-prefix` + `mask`
    (the `ipv4-prefix`+`mask` form fires a must, "Ipv4 address
    missing", at the mask node).
- coverage: +0 new leaves (same reasoning as batch 2)

Running coverage: **4,838 raw / 4,047 normalized** (unchanged).

## Batch 4 — SR/TE interface IP + static routes (2026-11-28)

Generator: `gen_corpus_v4.py srte_ip`. Thirteen templates × 4
variants × (SR+TE): set_primary_addr, set_mask, add_secondary,
remove_secondary, set_mtu, add_helper, add_v6_prefix, set_v6_prefix,
add_route, remove_route, set_metric, set_next_hop, set_tag. States
carry a bystander entry whose preservation is accounted in
fact.preserved_paths. TE edits carry a v4 `keys` extension (key
values for every list on the edit path — needed for multi-list
paths; `target` still names the deepest list as in v1).

- generated 104 · yangson/apply drops 0 · deduped 0 · final **104**
  (52 SR + 52 TE)
- independent verification: `verify_v4_srte.py` (raw yangson +
  separately implemented applier + changed/preserved recomputation)
  — **200 SR/TE records (batches 4+5), 0 errors**

## Batch 5 — SR/TE OSPF + ACL (2026-11-28)

Generator: `gen_corpus_v4.py srte_acl_ospf`. Twelve templates × 4
variants × (SR+TE): ospf_add_network, ospf_set_area, ospf_set_rid,
ospf_remove_network, ospf_add_area, ospf_set_area_cost,
acl_add_rule, acl_set_action, acl_set_port, acl_remove_rule,
acl_add_remark, acl_std_add_rule.

- generated 96 · drops 0 (after one development fix: add_entry
  appends, so the remark scenario's after-state is append-ordered)
  · final **96** (48 SR + 48 TE)
- coverage (batches 4+5): **+16 raw / +0 normalized** → running
  **4,854 raw / 4,047 normalized**. The new raw leaves are edited
  leaves at interface lists PM's two-per-fact picks did not choose.

## Batch 6 — RS profiles P15–P20 (2026-11-28)

Generator: `gen_corpus_v4.py rs`. Six authored profiles × 4 rules ×
15 questions over the new subtrees: P15 routed-port standard, P16
static-route policy, P17 OSPF design standard, P18 ACL change
policy, P19 addressing plan, P20 change-control basics. Verdicts
from in-generator predicates with the rule cited verbatim in every
completion (v3 RS discipline); P13/P14 (holdout-v3) and P1–P12 are
not reused; P21/P22 are reserved for holdout-v4.

- generated 360 · deduped 0 · final **360** (202 allowed /
  158 not_allowed)
- independent verification: `verify_v4_rs.py` re-parses every
  tested value from the question text and re-evaluates all 24
  rules with separately implemented predicates — **360 checked,
  0 errors**. The verifier caught a real generator bug in
  development (presence rules used `startswith("with")`, which
  also matches "without…"; 14 records were mislabeled before the
  fix — labels corrected at the source and the batch regenerated;
  RS labels are generator predicates, not yangson verdicts).
- coverage: +0 new leaves (rule source paths were already
  PM-evidenced)

Running coverage: **4,854 raw / 4,047 normalized** (unchanged).

## Batch 7 — PV paired views (2026-11-28)

Generator: `gen_corpus_v4.py pv`. Deterministic CLI renderers +
strict ciscoconfparse2 parsers for three families: routed-interface
addressing (`no switchport`, ip address/secondary/mtu/helper, ipv6
address), static routes (metric/tag forms), extended + standard
ACLs (any/host/prefix sources and destinations, eq/range ports,
established/log flags, remarks). Every state passes both
round-trips (parse∘render = identity, render∘parse = identity)
before a record is written; yangson validates every instance.

- states 86 · round-trip drops 0 · generated 115 · yangson drops 0
  · deduped 0 · final **115** (86 cli_to_yang + 29 yang_to_cli)
- independent verification: `verify_v4_pv.py` (separately written
  line/token parser + renderer, raw yangson, subject-path
  eligibility) — **115 checked, 0 errors**
- note: the companion `host`/`dst-host` leaves are status
  obsolete, so CLI host tokens evidence `host-address` /
  `dst-host-address` only (subject paths adjusted accordingly)
- coverage: **+16 raw / +6 normalized** → running **4,870 raw /
  4,053 normalized** (switchport-conf/switchport, the secondary
  marker leaf, ACL name leaves at new positions)

Running coverage: **4,870 raw / 4,053 normalized**.

## Batch 8 — holdout-v4 (2026-11-28)

Generator: `gen_corpus_v4.py holdout`. Built ONLY from the plan §4
reservations: PM at FiveGigabitEthernet + TwoGigabitEthernet
(45 normalized facts per list); IV/SR/TE/PV on TEST-NET-2/3 +
2001:db8 values, OSPF pid 65100 / areas 51 + 0.0.0.51, ACL names
HOLDOUT-ACL + EVAL-EDGE; RS profiles P21/P22. All instance records
yangson-arbitrated by the same validate4 path as train.

- total **223**: PM 90, IV 43, SR 14, TE 14, RS 48, PV 14
- validation drops: 0 (development fixes: a 5-octet bystander
  address, the PV parser's interface-list alternation extended to
  the holdout lists, RS question contexts made unique)
- zero-overlap gate inside the generator (against all v1–v4
  train/dev, holdout-v3, bench) passed before writing
- independent verification: `verify_v4_holdout.py` — zero prompt
  overlap re-checked, PM facts re-derived from pyang, IV/SR/TE/PV
  re-validated and re-applied/re-parsed independently, RS P21/P22
  verdicts re-evaluated, and every v4 train/dev part scanned for
  reserved markers — **223 checked, 0 errors**

## Batch 9 — stretch: SR/TE interface description (2026-11-28)

Generator: `gen_corpus_v4.py srte_admin`. set_description /
change_description / remove_description (unset op) × 4 lists.

- generated 24 · drops 0 · final **24** (12 SR + 12 TE)
- independent verification: `verify_v4_srte.py srte_admin` —
  **24 checked, 0 errors**
- coverage: +4 raw (description at the four lists)

## Finalize — v4 additions assembled (2026-11-28)

- `corpus/train_v4_additions.jsonl`: **5,213** records
  (PM 4,414 · IV 208 · RS 335 · PV 94 · SR 81 · TE 81)
- `corpus/dev_v4_additions.jsonl`: **311** records
- `corpus/holdout_v4.jsonl`: **223** records (batch 8)
- `corpus/manifest_v4_addendum.json`: splits, holdout, coverage,
  validation summary, blockers. No new combined file (per plan);
  token counts not computed — the Qwen tokenizer file used for
  the v3 counts no longer exists on this VM.
- FINAL COVERAGE (v3_coverage.py, v3 combined + v4 additions):
  **4,874 raw / 4,053 normalized** of 154,052 / 68,248 eligible —
  up from the v3 baseline 305 / 183; 6.3% of the 77,026 raw
  50%-goal. Per-family newly evidenced: PM +4,533 raw / +3,864
  normalized; SR/TE +16 raw; PV +16 raw / +6 normalized;
  SR/TE-admin +4 raw; IV/RS re-evidenced already-covered leaves
  in the judgment/profile forms.
- v3 freeze verified by git: no v1/v2/v3 corpus file, part,
  manifest or the combined train file was modified by this
  build (only new v4 files were added).

## Blockers carried forward

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → BGP instance families
  unarbitrable; BGP is PM-only in v4. A library extension needs
  re-validation of all prior verdicts — parent/Avinash decision.
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; left for a later tranche.
- Unarbitrable-by-design classes found and excluded with reason
  codes: UNCONSTRAINED_UNION (fwd-list/fwd free-string union),
  NO_RANGE_ORDER_RULE (ACL port-range order is schema-legal).







