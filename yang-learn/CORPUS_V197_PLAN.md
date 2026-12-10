# Corpus v197 plan — DEPTH tranche 194 (RS, Tunnel interface-native profiles)

Status: written 2026-12-10 BEFORE any v197 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v196 supplied IV/SR/TE depth over
the 40 interface-native GO classes of the v196 fresh probe over
Tunnel and explicitly deferred RS to this tranche (the v186→v187
pattern). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one v196-ground range leaf, 15 questions per rule,
verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt.
RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/
v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/
v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/v129/
v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/v155/
v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/v181/
v183/v185/v187/v189/v191/v193/v195 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v196 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-10, §1 —
the v196 derivation re-run this run: exactly 40 classes, 36 range /
4 enumeration; all 25 chosen paths present in the v196 train/dev/
holdout records, ranges identical to the v196 §1 values, every class
must/when-free by the v196 class filter; derive_v197.py +
derive_out.txt in hidden_files/v197probe/).
Supply note: the v196 GO set carries **36 range classes** (the
other 4 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v101/v103 convention).
One range class (/native/interface/Tunnel/lisp/mobility/
dynamic-eid/nbr-proxy-reply/requests, uint8 0..5) contributes NO
v196 records — yangson dropped it in full in every v196 batch (21
drops, never relabeled, BUILD_V196_LOG) — so it is NOT RS-targeted
here either (the v187 precedent for the identical Port-channel
class); 35 range leaves carry v196 IV/SR/TE depth. This tranche
follows the standard 6-profile × 4-rule train shape over **25 of
the 35 range leaves** (the v40/v187 pattern: RS over a subset, the
rest keep their IV/SR/TE depth only). Every profile targets at
least four DISTINCT leaves and no profile reuses the same leaf in
two of its rules (the v23 guard, held in full); with 25 distinct
leaves available for 25 leaf-slots, no leaf is reused across train
profiles at all. Train rules touch 25 leaf-slots over 25 distinct
range leaves (the P708 pair counts two slots). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v196 files are FROZEN. All v197 work lands as new files:
`gen_corpus_v197.py`, `corpus/parts_v197/`,
`corpus/train_v197_additions.jsonl`,
`corpus/dev_v197_additions.jsonl`, `corpus/holdout_v197.jsonl`,
`corpus/BUILD_V197_LOG.md`, `corpus/manifest_v197_addendum.json`,
`verify_v197_rs.py`, `verify_v197_holdout.py`,
`verify_v197_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **168,512 train**, dev 9,591, holdouts total 29,773.
Coverage after v196 (strict, v3_coverage.py): **75,168 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,168 = 97.6% of the goal). This is a DEPTH tranche over
leaves already evidenced in v196, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 25 RS-targeted range classes of the v196 `classes()` table
(derived 2026-12-10 with the repo venv python by running the v196
generator's `classes()` derivation: exactly 40 classes, 36 range /
4 enumeration — matching the v196 plan §1 counts; every path
present in the v196 records, type/range identical to the v196 §1
values, `must=[]` / `when=[]` on every leaf by the v196 class
filter). All paths under `/native/interface/Tunnel/`:

Backup / CTS:

- `backup/interface/CEM-ACR` — uint8 0..255
- `backup/interface/Loopback` — uint32 0..2147483647
- `backup/interface/MFR` — uint32 0..2147483647
- `cts/role-based/sgt-map/sgt` — uint16 2..65519
- `cts/role-based/sgt-map/vlanid/id` — uint16 1..4094
- `cts/role-based/sgt-map/vlanid/sgt` — uint16 2..65521

LISP / MPLS / NHRP:

- `lisp/mobility/liveness/ttl` — uint8 2..255
- `lisp/silent-host/pre-auth/vlan` — uint16 1..4094
- `mpls/ldp/igp/sync/delay` — uint8 5..60
- `mpls/traffic-eng/administrative-weight` — uint32 0..4294967295
- `mpls/traffic-eng/backup-path/Tunnel/name` — uint32 0..2147483647
- `nhrp/event-publisher/max-event-timeout` — uint8 1..22

Tunnel core / protection / misc:

- `tunnel/bandwidth/receive` — uint32 1..10000000
- `tunnel/bandwidth/transmit` — uint32 1..10000000
- `tunnel/path-mtu-discovery/min-mtu` — uint16 92..65535
- `tunnel/tos` — uint8 0..255
- `tunnel/ttl` — uint8 1..255
- `tunnel/protection/dike/profile/local` — uint16 1..65535
- `tunnel/protection/dike/profile/remote` — uint16 1..65535
- `tunnel/protection/ipsec/local-address/CEM-ACR` — uint8 0..255
- `tunnel/raw-packet-interface-config/CEM-ACR` — uint8 0..255
- `tunnel/raw-packet-interface-config/Loopback` — uint32 0..2147483647
- `tunnel/udlr-config/receive-only/CEM-ACR` — uint8 0..255
- `tunnel/udlr-config/send-only/Loopback` — uint32 0..2147483647
- `uplink-extension/interface/CEM-ACR` — uint8 0..255

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163/v177/v179/v183/v187 style): cap, floor, multiple,
exactly, and one pair comparison per profile at most ("X must be
below Y", both values in the question; pair nouns carry no
standalone digits). Every tested value lies inside the leaf's base
schema range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P701/P702 v195 holdout;
v196 authored no RS profiles — verified by a corpus-wide profile-id
scan this run, highest in use = P702). v197 train = **P703–P708**;
v197 holdout = **P709/P710** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules × 15 =
60 each, 360 total):

- **P703 tunnel backup and cts standard**: (1) tunnel backup
  cem-acr cap 200; (2) tunnel backup loopback floor 1000; (3)
  tunnel cts sgt-map sgt cap 60000; (4) tunnel cts vlan id
  multiple of 10.
- **P704 tunnel lisp and mpls standard**: (1) tunnel lisp liveness
  ttl multiple of 5; (2) tunnel lisp silent-host vlan exactly 100;
  (3) tunnel mpls ldp sync delay cap 30; (4) tunnel mpls
  administrative-weight multiple of 1000.
- **P705 tunnel bandwidth standard**: (1) tunnel bandwidth receive
  cap 5000000; (2) tunnel bandwidth transmit floor 1000; (3)
  tunnel min-mtu floor 1000; (4) tunnel nhrp max-event-timeout
  exactly 10.
- **P706 tunnel tos ttl and protection standard**: (1) tunnel tos
  cap 200; (2) tunnel ttl floor 10; (3) tunnel dike local multiple
  of 10; (4) tunnel ipsec local cem-acr exactly 100.
- **P707 tunnel raw udlr and uplink standard**: (1) tunnel
  raw-packet cem-acr cap 200; (2) tunnel udlr receive cem-acr
  floor 100; (3) tunnel uplink cem-acr multiple of 10; (4) tunnel
  udlr send loopback floor 1000.
- **P708 tunnel relation standard**: (1) pair — tunnel backup mfr
  must be below tunnel mpls backup-path tunnel name; (2) tunnel
  dike remote exactly 1500; (3) tunnel cts vlan sgt floor 100;
  (4) tunnel raw-packet loopback multiple of 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P709 tunnel holdout standard**: (1) tunnel backup cem-acr
  multiple of 15; (2) tunnel cts sgt-map sgt floor 500; (3) tunnel
  lisp liveness ttl cap 200; (4) tunnel tos exactly 60.
- **P710 tunnel holdout relation standard**: (1) pair — tunnel
  bandwidth receive must be below tunnel bandwidth transmit; (2)
  tunnel ttl cap 60; (3) tunnel min-mtu multiple of 8; (4) tunnel
  mpls administrative-weight floor 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 25
distinct range leaves (the P708 pair counts two slots); no leaf is
reused within or across train profiles. Holdout rules touch 9
further leaf-slots over 9 leaves (the P710 pair counts two slots),
each with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P703–P707, P709 4 distinct each, P708 5 counting the pair's two
leaves, P710 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v197** — RS from P709/P710 only, split
   `held_out_v197`, zero prompt overlap against every v1–v196
   file, gated in-generator.
2. **RS Tunnel** — profiles P703–P708 (part `rs_tunnel`).
3. **Finalize** — additions assembly, manifest_v197_addendum with
   strict coverage before/after, BUILD_V197_LOG completion, git
   freeze check on v1–v196 files.

Split quota: RS tranches v23–v195 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V197_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 81 NO-GO Tunnel classes of the v196 plan §1. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v197

With v197 the Tunnel interface-native subtrees have full
IV/SR/TE/RS depth over the v196 probe map (RS over 25 of the 35
evidenced range classes; the lisp nbr-proxy-reply range class
dropped in full by yangson in v196 keeps no depth in any family).
What remains: the deferred Tunnel protocol subtrees (ospfv3 first,
then isis/ip/ipv6 — 190 GO classes), the other non-reserved
interface list types, cross-family compositions tranche 2+, or the
held B1 library extension. Training stays held until Avinash says
run it in chat; v197 records land in later snapshots.
