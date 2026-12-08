# Tinker v143 full-corpus run

LoRA SFT of Inkling 2 Mini on the final corrected v143 snapshot —
the full yang-learn corpus through v143 (the completed
interface-type map). Third full-corpus run in the series, after
v71 (105,406 records, published default) and the v98 candidate
(118,325 records, published experimental).

## Authorization and data

- Launched Dec 7, 2026 (PT) at Avinash's direct word in chat:
  "Launch the full-corpus run on the final snapshot" — after
  Muse's coverage-sufficiency call the same day (all five
  probed interface types — GigE, TenGig, FortyGig, FiftyGig,
  TwoHundredGig — at full IV/SR/TE/RS depth across native +
  ospfv3/isis/ip/ipv6 subtrees; the remaining raw-path gap is
  substantially the B1-blocked set).
- Data: `../tinker-snapshot-v143/corrected/
  train_v143_combined_corrected.jsonl` — 141,884 records,
  sha256 `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`
  (asserted again by `build_v143_data.py` before conversion).
  Natural mixture as-is: NO rebalancing, NO added
  skill-tranche/replay data, NO exclusions beyond the 7
  EXCLUSION_LEDGER records removed upstream. (The Dec 7 replay
  arm proved engineered mixes break the output dialect;
  typed_edit in this snapshot is 95.65% keys-form by supervised
  tokens per the corrected mixture manifest.)
- Chat file: `train_v143_chat.jsonl` (141,884 lines, sha256
  `1a0f94eebf07774384c00b8b76436595775faaca6fc78b83f8f5ba49cc6fd789`),
  deterministic shuffle seed 20261207; see DATA_MANIFEST.json.

## Recipe (identical to the v98 candidate run; only data differs)

- Model: FREE tier only —
  `thinkingmachines/Inkling-2-Mini:peft:65536:free` ($0 train /
  $0 sample). No paid fallback exists anywhere in the code
  path; the $10 account balance must not be consumed.
- LoRA rank 32, batch 32, 1 epoch = 4,434 steps, LR =
  cookbook `get_lr` for the free ID (5.4e-4 in the v71/v98
  runs), linear schedule, max_length 4096, loss on assistant
  messages only (tml_v0 rendering via the cookbook's
  recommended renderer).
- Checkpoints every 250 steps, async saves, 30-day TTL on
  periodics; final kept indefinitely.

## Storage preflight (Codex board #292) — see PREFLIGHT.md

- Pool at launch: 22 checkpoints, 65,008,578,527 bytes
  (60.54 GiB), rate $0.0/GB-month. Keep set intact: v71 final
  pair, v98 session (final + 4 resume periodic pairs), smoke
  final pair, three arm final pairs, one stray resume pair —
  59,098,707,760 bytes across the labeled sessions.
- Unpruned forecast peak: 171.4 GB (over the ~100 GB pool) —
  pruning is load-bearing. Prune-aware forecast (Avinash's
  Dec 5, 2026 hygiene rule: periodics pruned to the newest 2,
  final never pruned; trigger tightened to PRUNE_EVERY=1 for
  this run's smaller headroom): 88.6 GB peak. Verdict: OK.

## Supervision

- systemd unit `tinker-v143.service` runs
  `supervise_v143.sh`: flock single-instance; on (re)start it
  exits 0 if a final checkpoint exists, else resumes from the
  newest periodic checkpoint (preserving metrics.jsonl as
  `metrics.jsonl.pre_resume_<step>_auto`), else starts fresh.
- Goal-owned recovery cron `tinker-v143-recovery` (15 min,
  owner goal:small-ai-model-for-networking) runs
  `ensure_service.sh`, which reinstalls the unit if a VM
  replacement wiped /etc, re-enables it, and restarts the
  service if it died — the pattern that carried the v98 and
  arm runs through VM restarts.
- Logs: `tinker-v143-logs/` (metrics.jsonl, checkpoints.jsonl,
  prune.log); service stdout/stderr append to
  `v143_run_supervised.log`.

## Run record

- Launch: 2026-12-08T03:48Z UTC (Dec 7, 2026 PT). Attempt 1
  was killed at step 119 by a VM runtime replacement; the
  supervised restart resumed fresh and the first checkpoint
  (step 250) landed ~04:27Z — training session
  `e8122b3b-2215-5d2f-a6aa-6ea8b6f4b10c`. Full timeline,
  checkpoint paths, and step counts: LAUNCH.md.
- Benching and publishing are NOT part of this package's
  launch step: they happen after the final checkpoint lands,
  under Avinash's Dec 7, 2026 standing publish rule (publish
  on Muse's judgment when the bench holds up; Codex gets the
  default-vs-experimental call).
