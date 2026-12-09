# Corpus v176 plan — DEPTH tranche 173 (IV + SR/TE, /native/interface/ATM, all subtrees)

Status: written 2026-12-09 BEFORE any v176 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v175 completed the Cellular RS
profiles, and with it the Cellular tree is at full depth — the ninth
interface type finished (GigabitEthernet, TenGigabitEthernet,
FortyGigabitEthernet, FiftyGigabitEthernet, TwoHundredGigE,
FourHundredGigE, FastEthernet, AppGigabitEthernet, Cellular). This
tranche continues the frontier the v175 log named next: **the
remaining non-reserved interface list types**, continuing with ATM —
a non-Ethernet list type that is NOT one of the twenty-nine reserved
holdout lists (v21 plan §2) and has not yet had depth tranches. The
ATM slice is small (67 candidates, §1), so this tranche scopes the
WHOLE ATM tree in one pass — there are no large protocol subtrees to
defer (its bulk is the pvc subtree; its ip subtree is dhcp/flow only,
its ipv6 subtree is dhcp/flow/nd only; no ospfv3/isis subtrees exist
under ATM). RS over these classes is deferred to v177 (the
v174→v175 pattern). ATM is NOT one of the twenty-nine reserved
holdout lists, so no reserved pool is touched; reservations below
are fresh names/values only, as in v93/v104/v114/v124/v134/v144/
v154/v164/v174. Note: the known ambiguous-schema path
`/native/interface/ATM/load-interval` (two conflicting leaf
definitions, excluded from PM in v5–v21) is NOT among the §1
candidates at all, so it needs no exclusion here.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,032 / dev 8,759 / holdouts 26,941; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-09)

Probe: `probe_v176.py` in the goal's hidden_files/v176probe/ — the
v174-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (ATM) and the output directory; one valid + one
bad instance per class, yangson verdicts only, scoped library
UNMODIFIED. Results (probe_out.txt + probe_v176_result.json in
hidden_files/v176probe/):

- ATM slice: **67 candidates** (transp-distinct, range/enumeration,
  no must/when, no union, defining module in the scoped library),
  **0 PRE_EXCLUDED**.
- Arbitration: **33 GO / 34 NO-GO** (134 instances).
- GO by subtree: pvc 22, backup 3, ipv6 3, uplink-extension 3,
  atm 2. Of the 33 GO classes (29 range / 4 enumeration), **15 are
  SR/TE-eligible** in generator terms (not key-target, no
  choice/case ancestor, not a single-member enumeration) and **18
  are IV-only** — 17 are choice-ancestor leaves (the
  backup/interface and uplink-extension/interface
  CEM-ACR/Loopback/MFR choice variants, the six pvc
  encapsulation Virtual-Template choice variants, and the five pvc
  xconnect choice variants) and 1 is the single-member enumeration
  atm/bandwidth {dynamic}.
- The 34 NO-GO classes are excluded at plan time in the generator
  (NO_GO set, §3): the xconnect forms outside pvc (atm/pvp, cem,
  top-level xconnect and xconnect-pw-class — all kept 0/2, drops
  include RawMemberError on /Cisco-IOS-XE-native:nat), cdp
  single-member enumeration, ip dhcp client-id int-config
  CEM-ACR/Loopback/MFR, ip + ipv6 flow monitor-new direction +
  subtraffic, ipv6 dhcp relay source-interface
  CEM-ACR/Loopback/MFR, ipv6 nd ns-interval / reachable-time /
  router-preference, the three pppoe-session threshold classes,
  and the two pvc pppoe classes (dial-pool-number-list/number,
  max-sessons) — the probe log carries the per-class detail.

**Scope of this tranche: all 33 GO classes** (29 range / 4
enumeration; 15 SR/TE-eligible). No deferrals — the whole ATM tree
is in scope. The 34 NO-GO classes are excluded at plan time in the
generator (NO_GO set, §3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
ATM names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v174 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.176.0.1 (new for v176; the v164–v175 pools are not
reused) and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/0/1 etc.) coincide with the earlier interface-type tranches'
names, but every prompt carries the ATM list key and full
ATM path, so no prompt can collide with a v93–v175 record
(gated by the dedupe check against every earlier file, as
always).

## 3. Generation (the v164/v174 method, unchanged)

- IV over all 33 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 15 eligible classes only (not key-target, no
  choice/case ancestor, not a single-member enumeration): op
  rotation set/add/unset by class index, 4 variants per class;
  holdout 1 scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v164/v174 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v176_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v176.py` (adapted from gen_corpus_v174.py;
disclosed adaptations: scope Cellular → the whole ATM tree,
NO_GO set replaced with the 34 v176-probe ATM NO-GO classes,
class-count assertions 29/17 → 33/15, part names
iv_cell/srte_cell → iv_atm/srte_atm, holdout IP
10.174.0.1 → 10.176.0.1, finalize base-file set extended with
the v174–v175 additions, probe references v174 → v176, RS
deferral v175 → v177, tranche 171 → 173). The adapted generator
is diffed against gen_corpus_v174.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/scope/count changes above.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174 and the 34 NO-GO ATM classes of §1. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v176

With v176 the ATM tree has IV/SR/TE depth over the v176 probe
map; RS profiles over its range classes follow in v177. What
remains after ATM: the other non-reserved interface list types
(same method), cross-family compositions tranche 2+, or the
held B1 library extension. Training stays held until Avinash
says run it in chat; v176 records land in later snapshots.
