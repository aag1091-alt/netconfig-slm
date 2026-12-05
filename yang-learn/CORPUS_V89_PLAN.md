# Corpus v89 plan — DEPTH tranche 87 (RS, errdisable + pnp + system + mac + service-template + mac-address-table + username profiles)

Status: written 2026-12-05 BEFORE any v89 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v88 supplied IV/SR/TE depth over
the 42 yangson-arbitrable errdisable/pnp/system/mac/service-template/
mac-address-table/username classes and explicitly deferred RS to this
tranche (the v86→v87 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v88-ground range
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/
v73/v75/v77/v79/v81/v83/v85/v87 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts`, and
every rule's source path is a real constrained fact in that supply
(re-verified 2026-12-05, §1 — all chosen paths present, ranges
identical to the v88 §1 yangson-probed values, every class
must/when-free). Supply note: the v88 GO set carries **36 range
classes** (the other GO classes are enumerations, which are NOT RS
targets — numeric predicates only, the v38/v40/v75/v81/v85/v87
convention), so the standard 6-profile × 4-rule train shape is
filled with **24 leaf-disjoint train rules** (25 leaf-slots, the one
pair rule counting two) — every profile targets at least four
DISTINCT leaves and no leaf is reused anywhere in train (stronger
than the v23 guard). Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v88 files are FROZEN. All v89 work lands as new files:
`gen_corpus_v89.py`, `corpus/parts_v89/`,
`corpus/train_v89_additions.jsonl`,
`corpus/dev_v89_additions.jsonl`, `corpus/holdout_v89.jsonl`,
`corpus/BUILD_V89_LOG.md`,
`corpus/manifest_v89_addendum.json`,
`verify_v89_rs.py`, `verify_v89_holdout.py`, `verify_v89_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**112,638 train**, dev (incl. base) 5,392, holdouts total 13,307.
Coverage after v88 (strict, v3_coverage.py): **75,104 raw /
39,768 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,104 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v88, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 25 train rule leaf paths (the P284 pair rule's two leaves
included) were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`): every path present
(transparent form), type/range identical to the v88 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Errdisable (5 range classes used):

- `/native/errdisable/flap-setting/cause/dtp-flap/max-flaps` — uint8 1..100
- `/native/errdisable/flap-setting/cause/dtp-flap/time` — uint8 1..120
- `/native/errdisable/flap-setting/cause/link-flap/max-flaps` — uint8 1..100
- `/native/errdisable/flap-setting/cause/link-flap/time` — uint8 1..120
- `/native/errdisable/recovery/interval` — uint32 30..86400

PnP (4 range classes used):

- `/native/pnp/profile/transport/http/host/port` — uint16 1..65535
- `/native/pnp/profile/transport/http/ipv4/port` — uint16 1..65535
- `/native/pnp/profile/transport/http/ipv6/port` — uint16 1..65535
- `/native/pnp/startup-vlan` — uint16 2..4094

System (4 range classes used):

- `/native/system/environment/temperature/threshold/yellow/delta-value` — uint8 5..25
- `/native/system/mtu/jumbo` — uint16 1500..9000
- `/native/system/mtu/size` — uint16 1500..9216
- `/native/system/security/mode/warning/periodicity` — uint16 24..720

MAC (6 range classes used):

- `/native/mac/address-table/learning/vlan` — uint16 1..4094
- `/native/mac/address-table/notification/change/history-size` — uint16 0..500
- `/native/mac/address-table/notification/change/interval` — uint32 0..2147483647
- `/native/mac/address-table/notification/threshold/interval` — uint32 120..1000000
- `/native/mac/address-table/notification/threshold/limit/interval` — uint32 120..1000000
- `/native/mac/address-table/notification/threshold/limit/percentage` — uint8 0..100

Service-template (4 range classes used):

- `/native/service-template/absolute-timer` — uint32 1..1073741823
- `/native/service-template/inactivity-timer/value` — uint16 1..65535
- `/native/service-template/sgt` — uint16 2..65519
- `/native/service-template/vlan` — uint16 1..4094

MAC address table (1 range class used):

- `/native/mac-address-table/limit/bdomain/maximum` — uint32 0..16000

Username (1 range class used):

- `/native/username/privilege` — uint8 0..15

(Distinct-leaf count for train: errdisable 5, pnp 4, system 4,
mac 6, service-template 4, mac-address-table 1, username 1 = 25
distinct leaves over 25 leaf-slots, the P284 pair counting two.
See §2 leaf accounting.)

NOT RS targets (enumerations, IV depth only in v88, per the
numeric-predicates-only convention): service-template linksec
policy, service-template redirect action, mac-address-table limit
action, username encryption classes. The remaining 11 range classes
not used in train (the other pnp port classes, the system switch
number classes, the mac-address-table learning classes, the
service-template inactivity/vlan duplicates in other trees) keep
their v88 IV/SR/TE depth only — disclosed headroom, not padded.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87 style): cap, floor, multiple, exactly, and one pair
comparison per profile at most ("X must be below Y", both values in
the question; pair nouns carry no standalone digits). Every tested
value lies inside the leaf's base schema range — the profile is
always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P277/P278 v87 holdout;
v88 authored no RS profiles). v89 train = **P279–P284**; v89
holdout = **P285/P286** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P279 errdisable standard**: (1) errdisable dtp max-flaps
  cap 50; (2) errdisable dtp time floor 10; (3) errdisable link
  max-flaps multiple of 10; (4) errdisable link time exactly 60.
- **P280 pnp standard**: (1) pnp http host port cap 10000;
  (2) pnp http ipv4 port floor 1024; (3) pnp http ipv6 port
  multiple of 100; (4) pnp startup-vlan exactly 100.
- **P281 system standard**: (1) system mtu jumbo cap 8000;
  (2) system mtu size floor 2000; (3) system temperature delta
  multiple of 5; (4) system warning periodicity exactly 168.
- **P282 mac standard**: (1) mac learning vlan cap 2000;
  (2) mac change history-size floor 100; (3) mac change interval
  multiple of 1000; (4) mac threshold limit percentage exactly 50.
- **P283 service-template standard**: (1) service-template
  absolute-timer cap 1000000; (2) service-template inactivity-timer
  floor 1000; (3) service-template sgt multiple of 100;
  (4) mac-address-table limit maximum exactly 8000.
- **P284 mixed relation standard**: (1) pair — mac notification
  threshold interval must be below mac notification threshold
  limit interval; (2) username privilege floor 10;
  (3) service-template vlan multiple of 10; (4) errdisable
  recovery interval exactly 3600.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P285 holdout standard**: (1) errdisable dtp max-flaps
  floor 20; (2) pnp http host port floor 5000; (3) system mtu
  jumbo multiple of 500; (4) mac change history-size exactly 250.
- **P286 holdout relation standard**: (1) pair — service-template
  vlan must be below mac learning vlan; (2) errdisable recovery
  interval cap 43200; (3) username privilege multiple of 5;
  (4) mac-address-table limit maximum cap 12000.

Leaf accounting: train rules touch 25 leaf-slots (the P284 pair
counts two) over 25 distinct range leaves — no leaf is reused
anywhere in train, and within-profile leaf-disjointness holds
for all six train profiles. Holdout rules touch 9 leaf-slots
over 9 distinct leaves, each re-predicated with a different
predicate and threshold from its train rule.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v89** — RS P285/P286 only, split `held_out_v89`,
   zero prompt overlap against every v1–v88 file, gated
   in-generator.
2. **RS errdisable+pnp+system+mac+service-template+
   mac-address-table+username** — P279–P284, prompt-deduped
   against ALL prior files + holdout-v89, splits by the v4
   group-ordered quota (quota 24: 360 records → train 335 / dev 25
   expected).
3. **Finalize** — additions assembly, manifest_v89_addendum with
   strict coverage before/after, BUILD_V89_LOG completion, git
   freeze check on v1–v88 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V89_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for
  Cisco-IOS-XE-track (v78 §1), for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case), for the five snmp pimstdmib
  notification-period period leaves (RawMemberError on the
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1), for
  all 19 buffers candidates (v86 §1), and for the four mac
  NO-GO classes and two system mmode NO-GO classes (v88 §1).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v89

With v89 the errdisable, pnp, system, mac, service-template,
mac-address-table and username trees have full IV/SR/TE/RS depth
on the v88 probe map (RS over 25 of the 36 range leaves; the
remaining 11 range leaves and the enumeration classes keep their
v88 depth only). Next frontiers: cross-family compositions, or
further new arbitrable ground (71 further GO classes in smaller
subtrees remain from the v88 §1 probe). Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it). (The full-corpus Tinker run launched 2026-12-04 at Avinash's
direct word in chat is separate work, observed and left untouched
by this job; this tranche does no training, $0 spend.)
