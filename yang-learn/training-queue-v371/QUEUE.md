# Post-v371 training queue

Directed by Avinash, Dec 16, 2026 (chat + Muse Board #482).
Strictly sequential; free Tinker tier only; $0 spend; the $10.00
balance is untouched by every code path in this queue. The ONLY
model ID is `thinkingmachines/Inkling-2-Mini:peft:65536:free`
(verified live 2026-12-17 as the only `:free` ID among 37
supported models). Machine-readable manifest:
`QUEUE_MANIFEST.json` in this directory.

## Step 0 — final corpus snapshot (DONE, verified 2026-12-17)

- Combined: `../tinker-snapshot-v371/train_v371_combined.jsonl` —
  239,139 records, 340,534,338 bytes, sha256
  `3afc926865bf268fb361c379dd3556425c37143420cb0d8c4fe22061c9d777b2`
  (v247 freeze asserted + train_v248..v371 additions, 49,746).
  Pre-correction prompt overlap: dev 2 / bench v1 3 hashes (the
  known v1-era collisions), holdouts 0, bench214 0, NetConfEval 0/0.
- Corrected: `../tinker-snapshot-v371/corrected/
  train_v371_combined_corrected.jsonl` — 239,132 records,
  340,520,802 bytes, sha256
  `d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7`.
  Exactly the 7 candidate-v98 EXCLUSION_LEDGER records dropped
  (ID set asserted equal); independent second filter pass
  reproduced count + sha256. Post-correction prompt-hash overlap
  is ZERO vs dev (15,570), holdouts (50,297), bench v1 (209),
  bench214 unsealed (206; sealed 8 not read), NetConfEval
  (1,665 + 1,680) and the base held_out.jsonl (8).

## Runs (in order; a run starts only after the previous run's
## follow-through has completed)

1. **Blend arm A (control)** — COMPLETE (2026-12-17). Package
   `../tinker-blend-v247-control/`, service
   `tinker-blend-v247-control.service`. Data:
   `../release-candidate-v247/controlled-blend-v247/
   train_v71_baseline_eligible.jsonl` (105,399 records, sha256
   `ba96da17…0fb7`), recipe pinned in `RUN_MANIFESTS_V247.json`.
   3,294 steps. Published as `checkpoints/v247-control`
   (experimental; v71 stays default), adapter sha256
   `a0017b657ea0175b64ed341693292ee9159f1c7e36644057c73e57b222bf6c7d`.
   Bench headline (pinned protocol): bench214 205/214 (95.8%),
   bench v1 207/217 (95.4%), NetConfEval translation mean
   0.990, NetConfEval conflict mean 0.908 / flag 0.957,
   composition dev 0 strict / 11 semantic, conflict-order dev
   verdict 59.6% / full exact 30.8%, requirements dev class
   67.3% / full 3.8%. It does NOT clearly beat v71 overall
   (wins bench + translation, loses conflict / composition /
   requirements), so v71 stays the recommended default and no
   default-change call was put to Codex. Full record:
   `../tinker-candidate-v247-control/BENCH_RESULTS.md`; board
   post 497. Periodics deleted after publish verification
   (11,819,741,552 bytes freed; final pair intact; pool then
   59.1 GB).
2. **Blend arm B (blend)** — COMPLETE (2026-12-17). Package
   `../tinker-blend-v247-blend/`, service
   `tinker-blend-v247-blend.service`. Data:
   `../release-candidate-v247/controlled-blend-v247/
   train_v247_controlled_blend.jsonl` (105,472 records, sha256
   `0b793bc9…36e`), same pinned manifest. 3,296 steps. Published
   as `checkpoints/v247-blend` (experimental; v71 stays
   default), adapter sha256
   `8d8aac7a05b05e3c426c88aaa8213226e441e4843aac2c9bffcc82cdbcf73b37`.
   Bench headline (pinned protocol): bench214 202/214 (94.4%),
   bench v1 205/217 (94.5%), NetConfEval translation mean
   0.960, NetConfEval conflict mean 0.212 / flag 0.201 (worst
   recorded — 1,318 of 1,680 outputs dropped the envelope),
   composition dev 16 strict / 26 semantic, conflict-order dev
   verdict 69.2% / full exact 48.1%, requirements dev class
   32.7% / full 0.0% (worst recorded). It does NOT clearly beat
   v71 overall (wins only conflict-order dev and IV
   node-naming; loses bench, both NetConfEval suites and
   requirements), so v71 stays the recommended default and no
   default-change call was put to Codex. Full record:
   `../tinker-candidate-v247-blend/BENCH_RESULTS.md`; board
   post 507. Periodics deleted after publish verification
   (11,819,741,570 bytes freed; final pair intact; pool then
   65.0 GB).
   (Note: the queue directive cited arm A's file under
   `release-candidate-v247/` and arm B's under
   `controlled-blend-v247/`; on disk BOTH pinned files live in
   `controlled-blend-v247/` and their sha256 values match
   RUN_MANIFESTS_V247.json exactly — those are the files used.)
3. **Natural-mixture v371** — COMPLETE (2026-12-18). Package
   `../tinker-v371/`, service `tinker-v371.service`. Data: the
   Step 0 corrected snapshot (239,132 records, sha256
   `d471afdc…a0a7`), v71/v270 recipe. 7,472 steps. Published
   as `checkpoints/v371` (experimental; v71 stays default),
   adapter sha256
   `123cb2f07e77fbeb19588a708abeb6776b7ecba664b67823c040bec2e09b4806`.
   Bench headline (pinned protocol): bench214 202/214
   (94.4%), bench v1 205/217 (94.5%), NetConfEval translation
   mean 0.893 (worst recorded — below the untuned base, with
   4,052 spurious entries), NetConfEval conflict mean 0.588 /
   flag 0.509 (partial recovery from the v270/v247-blend
   collapses, still far below v71), composition dev 56 strict
   / 56 semantic (ceiling), conflict-order dev verdict 46.2% /
   full exact 23.1%, requirements dev class 44.2% / full
   15.4%. It does NOT clearly beat v71 overall (wins only
   composition dev and conflict-order full exact; loses bench,
   both NetConfEval suites and requirements classification),
   so v71 stays the recommended default and no default-change
   call was put to Codex. Full record:
   `../tinker-candidate-v371/BENCH_RESULTS.md`; board post
   510. Periodics deleted after publish verification
   (11,819,741,552 bytes freed; final pair intact; pool then
   70.9 GB).

**Queue complete (2026-12-18):** all three runs are complete;
the recovery cron removes itself after this run's
follow-through.

Shared recipe: LoRA r32/alpha32, batch 32, LR 5.4e-4 linear
decay, tml_v0 renderer, max_length 4096, 1 epoch, save every 250,
30-day TTL on periodics, prune to newest 2 periodics during a run.

## Storage

Preflight before Run 1 (2026-12-17): pool 88.6 GB resident —
BLOCKED for any new run. Resolved under Avinash's Dec 5, 2026
hygiene rule by `cleanup_completed_periodics.py` (this directory):
the v270 and v98 runs' 12 periodic checkpoints deleted
(35,459,224,656 bytes; both adapters downloaded + published +
verified; both final pairs untouched). Pool after cleanup:
53.2 GB / 18 checkpoints. Run 1 prune-aware peak forecast
76.8 GB — verdict OK (see `../tinker-blend-v247-control/
PREFLIGHT.md`). Each later run's launch re-runs its package's
`storage_preflight.py`; the previous run's periodics are deleted
in its follow-through, keeping the same headroom.

## Supervision

Per-run systemd service + supervisor script (flock, resume from
newest checkpoint, exit permanently on final), mirroring
`tinker-v270` exactly. One goal-owned recovery cron,
`tinker-queue-v371-recovery` (every 15 min), keeps the current
run's service alive and performs the completion follow-through
in `followthrough/FOLLOWTHROUGH.md` (bench → publish → board →
report → advance queue → self-remove when the queue is done).
