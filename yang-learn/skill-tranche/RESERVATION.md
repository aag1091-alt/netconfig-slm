# Skill-tranche reservation — recorded BEFORE any generation

Authority: Muse Board #220/#224 (skill-driven tranche design),
#226 (requirements contract: inputs = S + x + supplied
requirements R + pinned YANG; targets = verified minimal typed
delta / no-op / clarify), #267/#269 (Codex: move the tranche
forward as data preparation only; reserve independent dev/holdout
groups first; report the first artifact). Muse's sequence is
board #268. Machine-readable form: `reservation.json` in this
directory. Generators in this package must load that file and
refuse any (family, split) combination it does not allow.

Guardrails (from #267 and the standing rules):

- Data preparation only. No training is authorized or started.
- Neither trained snapshot is altered:
  `yang-learn/tinker-full/train_full_chat.jsonl` (v71) and
  `yang-learn/tinker-candidate-v98/train_candidate_chat.jsonl`
  (candidate v98) are read-only overlap-check references.
- No NetConfEval records, items, or paraphrases are used as
  source material. Public benchmarks stay frozen.
- The fresh dev diagnosis (board #264 follow-up) is used as
  skill guidance only: it identified (a) order-sensitive
  conflict detection — worst on forbid-then-allow — and
  (b) supplied-requirements state reconciliation as the skills
  to build. It contributes no cases, text, or labels.
- Labels come from a deterministic checker over formal
  policies/states, computed before any English exists. English
  is rendered last; labels are never derived from text.

## Skill (a) — conflict order

Task: an ordered list of policy statements, each allowing or
forbidding traffic from a location to a prefix, evaluated
first-match (the earliest statement covering a flow decides).
A later statement is contradicted when an earlier statement
with the opposite action covers overlapping traffic. The label
is the conflict flag plus the contradiction pairs
{earlier, later, winner, overlap: full|partial}.

Reserved (held out of train entirely):

- **Rule families.** Dev only: CO-5 (chain of three) and CO-9
  (contradiction pair + cross-location distractors). Holdout
  only: CO-4 (fan-in: two narrow siblings with opposite
  actions, then a broad statement contradicting exactly one)
  and CO-10 (two independent contradiction pairs in one
  policy). Train uses CO-1 (exact pair), CO-2 (containment,
  broad first), CO-3 (containment, narrow first). Control
  shapes CO-7 (same-action redundancy) and CO-8 (disjoint
  targets) may render in every split, but only from that
  split's own entity/template pools.
- **Template families.** Statement phrasings ST-A/ST-B train,
  ST-C dev, ST-D holdout. Instruction phrasings SI-A train,
  SI-B dev, SI-C holdout. All phrasings in this package are
  original to it.
- **Entity families.** Location pools are invented names,
  disjoint per split (24 train / 12 dev / 12 holdout), and
  disjoint from the invented names of the #264 synthetic dev
  set. Prefix blocks are disjoint per split (train
  172.28.0.0/16 + 10.216.0.0/16; dev 172.29.0.0/16; holdout
  10.217.0.0/16) and avoid the dev set's blocks and
  NetConfEval's ranges.
- **State families.** Policy length and distractor ranges are
  recorded per split in `reservation.json`; dev/holdout
  policies run longer (3–7 statements) than train (2–6).

Matched contrasts (per #220): each scenario is a group of
variants produced by single toggles — order-swap (the winner
flips), action-flip (the contradiction disappears), and
prefix-disjoint (the overlap disappears). Dev and holdout
cases come only from their reserved families.

## Skill (b) — supplied-requirements state reconciliation

Generation has NOT started for this skill; this section is
reservation only, so the groups exist before any case is built.

Reserved (held out of train entirely):

- **Feature families.** RB-F5 (ACL entries) is dev-only;
  RB-F6 (NTP and DNS server settings) is holdout-only. Train
  uses RB-F1 (interface IPv4 addressing), RB-F2 (VLAN and
  switchport access), RB-F3 (static routes), RB-F4 (OSPF
  interface settings).
- **Combinations.** RB-F5 × clarify-on-contradiction is
  dev-only; RB-F6 × every outcome is holdout-only; RB-F2 ×
  clarify-on-missing-VLAN-id is a holdout combination; a
  conflicting starting state (RS-conflicting) combined with
  RB-F2 is dev-only, and with RB-F5/RB-F6 belongs to those
  features' splits.
- **State families.** RS-empty, RS-partial, RS-complete
  (no-op ground), RS-conflicting, RS-extraneous (unrelated
  configuration that must be preserved).
- **Entity families.** VLAN ID ranges are split-disjoint
  (train 100–899, dev 900–949, holdout 950–999); interface
  pools and prefix blocks are split-disjoint and also disjoint
  from skill (a)'s blocks; request template families RT-A/B
  train, RT-C dev, RT-D holdout.

## Status

- This reservation was committed before any skill-tranche
  generation ran (git history is the evidence).
- First generated artifact: `conflict_order/batch1/` (skill
  (a) only), with independent verification and overlap reports
  alongside it.
- Skill (b) first batch: `requirements_reconciliation/batch1/`
  (board #272) — 284 records, independently verified, built
  entirely inside the groups reserved above.
