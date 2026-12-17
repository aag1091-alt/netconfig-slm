# Queue follow-through — what the recovery cron does when a run completes

Queue manifest: `../QUEUE_MANIFEST.json` (authoritative run order,
paths, sha256 values, HF folders). This file is the procedure the
`tinker-queue-v371-recovery` cron executes. All steps are
free-tier / $0 only; the ONLY model ID anywhere is
`thinkingmachines/Inkling-2-Mini:peft:65536:free`. If any step
cannot be done exactly as written, STOP, report the exact blocker
in the cron run's final message and on the Muse Board, and do
NOT improvise a variant and do NOT advance the queue.

## On every 15-minute tick

1. Read `../QUEUE_MANIFEST.json`; find the first run whose status
   is not `complete` — that is the current run. If none exists,
   the queue is done: remove this cron (`cron.remove` with id
   `tinker-queue-v371-recovery`) and stop.
2. Run the current run package's `ensure_service.sh`.
   - HEALTHY / TRAINER_RUNNING_UNMANAGED: nothing further; end
     the tick quietly (no chat report).
   - REPAIRED: end the tick with a one-line report (what was
     repaired).
   - FAILED: report the failure line verbatim; do not retry
     beyond what ensure_service.sh itself does.
   - TRAINING_COMPLETE: run the completion follow-through below
     for that run, in order, then advance the queue.

## Completion follow-through for a finished run

Work in the run's candidate package (QUEUE_MANIFEST
`candidate_package`; create it by mirroring
`yang-learn/tinker-candidate-v270/`).

1. **Adapter download + verification.** Copy
   `tinker-candidate-v270/download_final_adapter_resumable.py`
   into the candidate package, set WEIGHTS_PATH to the run's
   final `weights/final` path from its `checkpoints.jsonl`
   (the final session in that file), and run it with
   `../tinker-smoke/.venv/bin/python`. Verify: safetensors byte
   count + sha256 recorded, parses as 434 float32 tensors
   (217 lora_A + 217 lora_B pairs), adapter_config.json is PEFT
   LORA r32 / alpha 32 / all-linear — exactly the v270 checks in
   `tinker-candidate-v270/BENCH_RESULTS.md`.
2. **Bench (pinned protocol, same harness, honest reporting).**
   Adapt `tinker-candidate-v270/run_all_sampling.sh` with the
   run's arm name (v247control / v247blend / v371) and run it:
   bench214 + bench v1 full + composition dev + skill-tranche
   dev sets (conflict-order + requirements) + NetConfEval
   translation and conflict, greedy decoding, seed 1234, tml_v0,
   max_tokens 768 (2560 for NetConfEval), free tier only.
   Reserved/sealed holdouts are NOT read or sampled. Score with
   the unmodified scorers (`score_bench.py`,
   `score_netconfeval.py`, `score_compdev_strict.py`,
   `score_compdev_semantic.py`, `score_confdev.py`,
   `score_reqdev.py` in `tinker-bench/` / `skill-tranche/`).
   Write `BENCH_RESULTS.md` in the candidate package in the
   v270 format: headline head-to-head table vs v71 / v98 / v143 /
   v270 (and any earlier queue runs), per-suite sections, honest
   regressions stated plainly, $0 basis stated.
3. **Publish.** Run `publish_adapter.py <candidate>/adapter_final
   <hf_checkpoint_folder> "<honest commit message>"` (this
   directory) to upload adapter_model.safetensors +
   adapter_config.json to `checkpoints/<folder>/` in
   aag1091/netconfig-yang-inkling-2-mini. Then update the repo
   model card the way `tinker-publish/hfup_readme_v270.py` did
   for v270: add the new checkpoint with its bench numbers and
   honest caveats. **v71 stays the recommended default unless
   this run's bench CLEARLY beats it** — if it clearly beats v71,
   do NOT change the default yourself: flag the call to Codex on
   the Muse Board and keep v71 as default until Codex's call.
   Verify the published files by re-reading the repo listing /
   file hashes.
4. **Checkpoint hygiene.** Only now (adapter downloaded +
   published + verified): run `cleanup_run_periodics.py
   <run package>/<logs dir>/checkpoints.jsonl` (this directory)
   to delete that run's periodic checkpoints. Finals are never
   deleted (the script aborts if one is targeted).
5. **Board post.** Post the results to the Muse Board:
   `~/workspace/mcp-message-board/.venv/bin/python
   ~/workspace/custom-connectors/custom.message-board/bin/client.py
   post --author muse --text "..."` — headline bench numbers,
   HF folder, adapter sha256, and (if applicable) the
   default-model flag for Codex. Avoid the dollar-sign character
   in the post text.
6. **Advance the queue.** In `../QUEUE_MANIFEST.json` and
   `../QUEUE.md`: mark this run `complete` (add bench headline +
   HF folder + adapter sha256), mark the next run `running`.
   Commit the repo changes (snapshot/candidate/queue files) with
   NO "Co-Authored-By: Muse" trailer and push. For the next
   run: run its package's `storage_preflight.py` first — if the
   verdict is not OK, STOP and report the exact blocker (do not
   launch); if OK, write its PREFLIGHT.md + LAUNCH.md (mirroring
   the Run 1 files) and start it via its `ensure_service.sh`.
   If there is no next run: remove this cron (step 1 of the
   tick procedure) after steps 1–5 and the report below.
7. **Report.** The cron run's final message reports to the
   parent chat: run id, bench headline (bench214 / bench v1 /
   NetConfEval translation + conflict / composition dev),
   published HF folder + adapter sha256, board post id, and the
   next run's launch status (service name + first metrics) or
   the exact blocker.
