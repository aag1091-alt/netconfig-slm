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
