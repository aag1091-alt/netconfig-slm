# Corpus v5 plan — BREADTH tranche 3

Status: written 2026-11-30 BEFORE any v5 generation. Direction:
Avinash, in chat 2026-11-30 — stop waiting on Codex's review, focus
only on generating the dataset. No Codex gate, no training, no
publishing, $0 spend. Corpus v1–v4 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v5 work lands as new files: `gen_corpus_v5.py`,
`corpus/parts_v5/`, `corpus/instances_v5/`,
`corpus/train_v5_additions.jsonl`, `corpus/dev_v5_additions.jsonl`,
`corpus/holdout_v5.jsonl`, `corpus/BUILD_V5_LOG.md`,
`corpus/manifest_v5_addendum.json`.

Method is v3/v4's, unchanged: facts ONLY from pyang (wide load via
`coverage/generate_coverage.load_schema`); verdicts ONLY from yangson
1.7.9 against the scoped library (`yang-learn/scoped-library.json`,
64 modules, UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip are
absent, so BGP/RIP stay PM-only; the library is NOT extended).
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v5_*.py`), not the generator's own logic.

Baseline (re-verified 2026-11-30 by line count and a fresh
`v3_coverage.py` run): corpus total **9,413 train** (v1 1,047 + v2
371 + v3 2,782 + v4 5,213), dev additions 599, holdout-v3 250,
holdout-v4 223. Coverage (v4 finalize file set: train_v3_combined +
train_v4_additions + dev_v4_additions): **4,874 raw / 4,053
normalized** of 154,052 / 68,248 eligible (goal 77,026 raw = 50%).

## 1. Inventory (measured 2026-11-30, pre-generation)

Constrained leaf facts (pyang wide load, eligible only): 99,210
total, **94,284 not used by any v1–v4 PM record**. Largest remaining
buckets (facts remaining / normalized facts):

| bucket | remaining | normalized |
|---|---|---|
| interface/*/storm-control | 21,677 | 409 |
| router/bgp (PM-only, B1) | 9,970 | 9,970 |
| interface/*/ip (lists beyond v4's 2/fact) | 6,905 | 447 total |
| interface/*/ospfv3 | 4,818 | 219 |
| interface/*/ipv6 (lists beyond v4's 2/fact) | 4,299 | 273 total |
| interface/*/isis | 1,801 | 106 |
| interface/*/l2protocol-tunnel | 1,786 | 44 |
| policy | 1,784 | 1,784 |
| interface/*/service | 1,755 | 100 |
| interface/*/standby | 1,696 | 32 |
| interface/Port-channel children | 1,598 | 1,647 |
| router/nhrp | 1,497 | 1,497 |
| router/router-eigrp | 1,297 | 1,297 |
| router/lisp + lisp-list | 2,329 | 2,329 |
| ip/sla | 887 | 887 |
| crypto | 880 | 880 |
| template | 862 | 862 |
| interface/*/ethernet, plim, redundancy, vrrp, backup, … | ~4,400 | small |
| voice | 659 | 659 |
| router/ospfv3 (613 = 963 − v4's 350 cap) | 613 | 963 total |
| router/isis + isis-container | 1,152 | 1,152 |
| ip/nat 443, ip/pim 150, ip/nbar 139, other ip/* ≈ 490 | ~1,222 | same |
| aaa (604 − v4 cap 200) | 404 | 604 total |
| ipv6 top-level (850 − v4 cap 200) | 650 | 850 total |
| route-map 96, line 90, logging 95, spanning-tree 37, platform 64, system 11 | 393 | same |
| long tail (dozens of buckets ≤ ~300 each) | ~8,000 | same |

All of `/native/ip` other than route/access-list/dhcp (already
complete) sums to ≈2,234 remaining facts — task priority 1.
snmp-server, ntp, vrf, ip/route, ip/access-list, router/router-ospf
are already complete (0 remaining).

## 2. Yangson arbitration probes (run pre-generation, 2026-11-30)

Scoped library contains Cisco-IOS-XE-ospfv3 (+ deviation). Probes
(verdicts are yangson's):

- **OSPFv3 router** (`/native/router/ospfv3`): a LIST keyed by `id`,
  container must be qualified `Cisco-IOS-XE-ospfv3:ospfv3`.
  `{id: 1}` validates. **GO** for IV/SR/TE/PM.
- id range: id 0 → YangTypeError at `/id}` (uint16 1..65535). GO.
- area union: area-id `"0.0.0.300"` → RawTypeError (union) at
  `/area-id}`; areas 1 and `"0.0.0.1"` validate. GO.
- default-cost range 0..16777214 (area ≠ 0): 16777215 →
  YangTypeError at `/default-cost}`; 16777214 validates. GO.
- packet-size range 576..10000: 100 → YangTypeError at
  `/packet-size}`; 1500 validates. GO.
- AREA0_COST_WHEN: `default-cost` under area 0 → SchemaError
  "config member-not-allowed" at the area-config node (the leaf is
  when-gated to stub/nssa areas). Usable as an invalid class with
  expected node at area-config. GO.
- Unqualified `ospfv3` → RawMemberError (qualification required,
  same discipline as v4 OSPF).

## 3. Reservations (fixed BEFORE any train generation)

Holdout-v5 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: FiveGigabitEthernet + TwoGigabitEthernet stay
  holdout-only for ALL interface families (v4 reservation, extended
  to the new child segments); TwentyFiveGigE + HundredGigE stay
  excluded from all v5 train.
- **Non-interface PM facts**: facts in v5 classes whose
  sha256(path) mod 17 == 0 are holdout-reserved. Train PM excludes
  them; holdout PM is drawn only from them.
- **OSPFv3 instances**: holdout process id 65000, areas 50 /
  0.0.0.50. Train pids {1, 10, 100, 200}; train areas {1, 2, 3,
  0.0.0.1, 0.0.0.2} (area 0 appears only in the AREA0_COST_WHEN
  pair, in train and in holdout with its own reserved values).
- **RS profiles**: train P23–P28; holdout P29–P30. P1–P22 (bench,
  v3, holdout-v3, v4, holdout-v4) are never reused.
- Holdout-v5 is verified zero prompt overlap against every v1–v5
  train/dev file, holdout-v3, holdout-v4, bench v1 and test, in the
  generator AND by independent checker code, before it is committed.

## 4. Batch order

0. This plan + probes (commit before generating).
1. **Holdout-v5** — PM from reserved facts/lists (new classes),
   OSPFv3 IV/SR/TE on reserved pid/areas, RS P29/P30.
2. **PM breadth** — the main tranche:
   - Interface facts: grouped by (child-segment, normalized
     transparent path, type); up to **2 NEW concrete lists** per
     normalized fact (PM-used paths from v1–v4 excluded, reserved
     lists excluded). ALL child segments eligible: storm-control,
     ospfv3, isis, l2protocol-tunnel, service, standby, ethernet,
     plim, redundancy, vrrp, switchport-config, authentication,
     service-policy, access-session, ntp, tunnel, dampening,
     l2protocol, backup, uplink-extension, ip, ipv6, direct
     children, and any other segment the inventory holds.
   - Non-interface facts, priority order within class
     (when/must → pattern → union → range/enumeration → other):
     - ALL remaining: ip_other (every `/native/ip/*` bucket except
       route/access-list/dhcp families), router/ospfv3, aaa,
       route-map, line, ipv6 top-level, logging, spanning-tree,
       platform, system, and every other bucket with ≤120
       remaining facts.
     - Capped: bgp_other (BGP subtrees beyond v4's basics) 700,
       policy 400, router/nhrp 300, router/router-eigrp 300,
       router/lisp + lisp-list 300 combined, crypto 250,
       template 250, voice 200, dial-peer 300, router/isis +
       isis-container 300 combined; any other bucket with >120
       remaining facts: cap 150.
   - Expected ≈6,500–8,000 records.
3. **IV OSPFv3** — classes probed in §2 (id range, area union,
   default-cost range, packet-size range, AREA0_COST_WHEN), each
   with matched valid controls, train pids/areas only.
4. **SR/TE OSPFv3** — set_default_cost, add_area, remove_area,
   set_packet_size, add_process (SR) / mirrored TE edits, with the
   v4 transparent-path applier as apply-check.
5. **RS P23–P28** — declarative profiles over the new subtrees
   (OSPFv3 design, storm-control policy, IP SLA / NAT basics, AAA
   completion set, policy/route-map basics, interface services).
   Verdicts from in-generator predicates, rule cited verbatim
   (v3/v4 RS discipline).
6. **Finalize** — additions assembly, manifest_v5_addendum with
   strict coverage before/after (same file-set convention as v4
   finalize, extended with v5 train+dev additions), BUILD_V5_LOG
   completion, git freeze check on v1–v4 files.

PV is skipped for the new families — reason code NO_RENDERER (no
deterministic CLI renderer exists for OSPFv3 / storm-control /
ip-other; v4 precedent: OSPF PV was skipped on the same ground).

Every batch: generate → yangson validate where applicable (drops
reported, never relabeled) → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker per
batch) → BUILD_V5_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit.

## 5. Blockers

- **B1 (library)** stands: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip are
  absent from the scoped yangson library, so no BGP/RIP instance
  can be arbitrated. BGP proceeds PM-only in v5 (expanded beyond
  v4's basics cap). Library extension NOT done (requires
  re-validating all prior verdicts — a parent/Avinash decision).
- **VRF_DEF_MUST** (carried from v4): VRF static routes need a full
  /native/vrf definition subtree in-state; unchanged, out of scope.
- Subtrees whose shapes fail probing during generation get a reason
  code in BUILD_V5_LOG.md and are skipped, never stalled on.
