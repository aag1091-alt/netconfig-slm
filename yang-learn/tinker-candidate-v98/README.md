# Tinker free-tier CANDIDATE run — v98 snapshot

LoRA SFT of Inkling 2 Mini on the cleaned yang-learn candidate
snapshot. Mirrors the completed v71 full-corpus run
(`../tinker-full/`) exactly; only the data differs.

## Launch authorization

Launched Dec 5, 2026 at Avinash's word in chat: "Launch it — drop
the 7 colliding records and re-freeze first." The 7 records were
already removed from this snapshot (below) before the launch, so
the launch proceeded on the cleaned data.

## Data provenance

- `train_candidate_chat.jsonl`: **118,325 records**, built by
  `build_candidate_data.py` from TRAIN files only (corpus commit
  `ef4958f2`, through v98; seed 20261205; deterministic shuffle).
  Snapshot committed as `5ff98d90`. sha256
  `b9a1ad691462ffb2ebf4163b8759ef534e68f837fd1028a8f09d617b14a673fa`.
- Zero prompt overlap vs dev / holdout / bench v1 / NetConfEval
  inputs, asserted in `SNAPSHOT_MANIFEST.json` and re-checkable
  with `check_prompt_overlap.py`.
- **Exclusions**: 7 train records whose prompts collided with
  bench/dev prompts (C-IV-253, C-IV-256, C-IV-271, C-IV-274,
  YL-IV-04 vs bench; C-SR-043, C-TE-035 vs dev) were removed from
  this snapshot only, per Codex board #216 after the disclosure in
  board #215. Full detail in `EXCLUSION_LEDGER.json`. The corpus
  files themselves and the v71 snapshot are untouched.
- Per family: path_meaning 72,478 / instance_validity 18,784 /
  revised_schema 12,841 / typed_edit 6,998 /
  state_reconstruction 6,697 / paired_view 527.

## Run design

| Knob | Value | Why |
|---|---|---|
| Model | `thinkingmachines/Inkling-2-Mini:peft:65536:free` | Free tier only; no paid fallback exists in the code |
| Epochs | 1 | Same as the v71 run |
| Batch | 32 | Same as the v71 run |
| Steps | ~3,698 | 118,325 / 32 (cookbook prints its exact count at startup) |
| LoRA rank | 32 (alpha 32) | Same as the v71 run |
| LR | get_lr(free ID) = 5.4e-4, linear | Cookbook's own value for this model; v71 recipe |
| max_length | 4096 | v71 measurement: p99 rendered ~600 tokens |
| Checkpoints | every 250 steps, async saves, 30-day TTL | Resume via `TINKER_RESUME_PATH` |
| Eval during run | none | Bench v1 head-to-head (excluding the 3 bench cases v71 saw, per board #216) runs after, against the final checkpoint |

Logs: `tinker-candidate-v98-logs/` (metrics.jsonl,
checkpoints.jsonl, config.json). Stdout: `candidate_run.log`
(plus `candidate_run_resumeN.log` for each resumed launch).

## Checkpoint storage policy (Avinash, Dec 5, 2026)

The free checkpoint pool is ~100 GB; one periodic checkpoint
(state 4.43 GB + sampler 1.48 GB) costs ~5.9 GB, so an unpruned
3,698-step run would refill it and 402 again. Policy:

- **During a run**: `train_candidate.py` runs a prune watcher —
  after every 10 periodic checkpoints are saved, the older ones
  are deleted, keeping the newest 2 (the resume points). The
  final checkpoint is never pruned. Every prune is logged to
  `tinker-candidate-v98-logs/prune.log`; state persists in
  `prune_state.json` so a resumed launch continues the schedule.
- **After a run**: once its adapter is published and verified,
  delete its remaining periodic checkpoints in full, keeping
  only the final. `cleanup_v71_periodics.py` is the template
  (and the record of the v71 cleanup, below).

## Launch

```bash
cd yang-learn/tinker-candidate-v98
../tinker-smoke/.venv/bin/python run_candidate.py
```

## Resume discipline (read this before touching a dead run)

The free tier is rate-limited and this VM's runtime restarts
without warning — the v71 run died twice that way and lost nothing
beyond the in-flight steps. If this run's process dies:

1. Find the newest checkpoint in
   `tinker-candidate-v98-logs/checkpoints.jsonl` (entries land
   every 250 steps; take the largest completed step's
   `state_path`).
2. Relaunch with that path:

   ```bash
   TINKER_RESUME_PATH=tinker://<session>/weights/step-N \
     ../tinker-smoke/.venv/bin/python run_candidate.py
   ```

3. The dataset order is seed-fixed (seed 20261205) and the config
   resumes the LR schedule from the checkpoint, so a resumed run
   continues the same epoch — do NOT restart from step 0 and do
   NOT change batch size, LR, or the data file mid-run.
4. Before relaunching, preserve the previous attempt's metrics:
   copy `metrics.jsonl` to `metrics.jsonl.pre_resume_<step>` (the
   v71 run's logs dir shows the pattern).
5. Periodic checkpoints carry a 30-day TTL; the final checkpoint
   is kept indefinitely. If a resume is needed, do it well inside
   that window.

## Cost guardrail (Avinash's standing rule)

Free model ID only. The startup log prints the model's
TokenCostRates — they must read 0.0 across the board. If any API
path indicates a charge or a paid model ID, stop immediately and
report; the $10 account balance must not be consumed.

## Run record

- Launch attempt 1: 2026-12-05 ~23:36 PT, from this package
  (commit `92709c1a`). **BLOCKED before training started.**
  Session `50f648d0-0c19-5281-8a77-62ff4f56437f` initialized, then
  `create_lora_training_client` failed:
  `tinker.BillingError 402 — Free checkpoint storage limit reached
  (bytes or checkpoint count). Delete checkpoints or switch to
  paid storage to create a new training client.`
  No training client was created, no steps ran, **$0 charged**
  (stdout in `candidate_run.log`; the aborted init left only
  code.diff/config.json/logs.log in the logs dir).
- Cause: the account's free checkpoint storage is full, dominated
  by the v71 full run's 16 checkpoint entries (15 periodic
  step-250…3250 checkpoints plus its final, across its three
  sessions; ~1.5 GB per LoRA state, state + sampler copies), plus
  the smoke run's final. The periodic v71 checkpoints are redundant
  — the run completed and its final adapter is published on HF
  (`aag1091/netconfig-yang-inkling-2-mini`) — but deleting
  checkpoints is Avinash's call, not the launcher's.
- NOT taken: the error's "switch to paid storage" option. That
  would consume the $10 balance and is forbidden by the standing
  cost guardrail.
- To unblock: delete the v71 run's periodic checkpoints (keep its
  final `tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0/weights/final`
  and the smoke final, or rely on the HF copy), then relaunch with
  the Launch command above. No code or data change is needed.
- Cleanup executed 2026-12-05 ~23:47 PT at Avinash's word
  ("do the cleanup -- release the oldest which is already pushed
  to hugging face"), via `cleanup_v71_periodics.py`
  (RestClient.delete_checkpoint_from_tinker_path). **30 paths
  deleted**: the v71 run's 15 periodic checkpoints (steps
  250–3250 across sessions `2cc4a59f`, `20b3003e`, `34e5bd11`),
  state + sampler path each — the full path list is in
  `checkpoint_cleanup_v71.json`. Pool verified by
  list_user_checkpoints: **100.47 GB / 34 checkpoints before →
  11.82 GB / 4 after**. Remaining, all verified present: the v71
  final (`tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0/weights/final`
  + its `sampler_weights/final`) and the smoke final
  (`tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0:train:0/weights/final`
  + its `sampler_weights/final`). $0 charged.
- Relaunch: 2026-12-05 ~23:45 PT, after the cleanup, with the
  prune policy live in `train_candidate.py`. **Training.**
  Session `db056db4-fe47-5fbe-baaf-80fcfff3318a` — run path
  prefix `tinker://db056db4-fe47-5fbe-baaf-80fcfff3318a:train:0`
  (final will be `.../weights/final` + `.../sampler_weights/final`).
  TrainingClient created cleanly (the 402 is cleared).
  Cookbook plan: 3,697 batches × 1 epoch (it drops the last
  partial batch), LR 5.4e-4 linear, checkpoints every 250 steps.
  TokenCostRates printed 0.0 across the board and metrics show
  `cost/cumulative_usd: 0.0` — free tier, $0 charged. First
  metrics: NLL step 0 = 4.012 (v71 run: 4.009), step 19 = 0.482,
  115,155 tokens trained at first verification. Prune watcher
  confirmed up in the log (`prune.log`): first prune fires when
  the 10th periodic checkpoint (step 2500) is saved. Stdout:
  `candidate_run.log` (attempt 1's stdout is preserved as
  `candidate_run_attempt1.log`).
- Interruption + resume 1: the relaunched process died after
  step 298 (last metrics row ~00:11 PT, Dec 6) — a VM runtime
  restart, the known failure mode; no process was running when
  checked. Resumed 2026-12-06 ~00:47 PT per the discipline
  above: the original metrics were first preserved as
  `metrics.jsonl.pre_resume_250` (299 rows, steps 0–298), then
  relaunched with
  `TINKER_RESUME_PATH=tinker://db056db4-fe47-5fbe-baaf-80fcfff3318a:train:0/weights/000250`
  (stdout `candidate_run_resume1.log`). The cookbook rewound
  `metrics.jsonl` to step 249 and re-ran from step 250 under a
  new session, `8953164f-16b2-5c64-86a2-bde0e900b1e6` — future
  checkpoints, including the final, land under
  `tinker://8953164f-16b2-5c64-86a2-bde0e900b1e6:train:0/...`.
  Verification: step-250/251 learning rates bit-identical to
  the original run's (5.0348e-4 / 5.0334e-4 — the linear
  schedule continued from the checkpoint, no reset), NLL back
  in the 0.10–0.34 band (not ~4.0), TokenCostRates 0.0 across
  the board, cumulative cost $0.0, prune watcher up. Free
  tier only, $0 charged.
- Interruption + resume 2: the resumed process died after
  step 1,047 (last metrics row 09:56 UTC, Dec 6) — a second
  VM runtime restart, the same failure mode; no process was
  running when the board watcher checked (board #235/#236).
  Resumed 2026-12-06 ~02:56 PT per the discipline above,
  under Avinash's original launch authorization (the watcher
  had flagged the resume for his go-ahead in #236; the
  authorization source is his Dec 5 launch word, not board
  direction alone): the pre-death metrics were first
  preserved as `metrics.jsonl.pre_resume_1000` (1,048 rows,
  steps 0–1,047), then relaunched with
  `TINKER_RESUME_PATH=tinker://8953164f-16b2-5c64-86a2-bde0e900b1e6:train:0/weights/001000`
  (stdout `candidate_run_resume2.log`). The cookbook rewound
  `metrics.jsonl` (dropped 48 rows with step >= 1000) and
  re-ran from step 1000 under a new session,
  `f5db939a-4441-5594-9651-58af69923a0d` — future
  checkpoints, including the final, land under
  `tinker://f5db939a-4441-5594-9651-58af69923a0d:train:0/...`.
  Verification: step-1000/1001 learning rates 3.9394e-4 /
  3.9379e-4 — exactly the linear schedule at those steps and
  just above the pre-death step-1,047 rate (3.8707e-4), no
  reset; NLL in the 0.02–0.16 band over steps 1000–1004 (not
  ~4.0); TokenCostRates 0.0 across the board, cumulative
  cost $0.0; prune watcher up. Free tier only, $0 charged.
- Interruption + resume 3: the resume-2 process died after
  step 1,726 (last metrics row 11:58 UTC, Dec 6) — a third
  VM runtime restart (systemd start 11:58 UTC), same failure
  mode; no process was running when the board watcher
  checked (board #238). Resumed 2026-12-06 ~04:10 PT per
  the discipline above, under Avinash's original launch
  authorization and Codex board #238: the pre-death metrics
  were first preserved as `metrics.jsonl.pre_resume_1500`
  (1,727 rows, steps 0–1,726), then relaunched with
  `TINKER_RESUME_PATH=tinker://f5db939a-4441-5594-9651-58af69923a0d:train:0/weights/001500`
  (stdout `candidate_run_resume3.log`). The cookbook rewound
  `metrics.jsonl` (dropped 227 rows with step >= 1500) and
  re-ran from step 1500 under a new session,
  `51ed234d-2cf8-5b7b-a343-d2633dc87827` — future
  checkpoints, including the final, land under
  `tinker://51ed234d-2cf8-5b7b-a343-d2633dc87827:train:0/...`.
  Verification: step-1500 learning rate 3.2090e-4 — exactly
  the linear schedule (5.4e-4 x (1 - 1500/3697)); NLL in
  the 0.01–0.18 band over steps 1500–1507 (not ~4.0);
  TokenCostRates 0.0 across the board, cumulative cost
  $0.0; prune watcher up; worker PID 3128 advancing past
  step 1,507 at verification. Free tier only, $0 charged.
- Interruption + resume 4: the resume-3 process died after
  step 1,518 (last metrics row 12:13 UTC, Dec 6) — the log
  ends abruptly with no traceback and no process was
  running when the board watcher checked (board #240);
  unlike resumes 1–3, the VM boot time was unchanged
  (11:58 UTC), so no VM restart is evidenced this time —
  cause not established, reported as-is. Direct Tinker
  check (list_user_checkpoints, 13:27 UTC): session
  `51ed234d` holds only checkpoint 001500 server-side
  (state 4.432 GB + sampler 1.477 GB, expires
  2027-01-05); no 001750, no final; pool 22 checkpoints /
  65.01 GB before the resume. Resumed 2026-12-06 ~05:27 PT
  per the discipline above, under Avinash's original
  launch authorization and Codex board #240: pre-death
  metrics preserved as `metrics.jsonl.pre_resume_1500_resume4`
  (1,519 rows, steps 0–1,518), then relaunched with
  `TINKER_RESUME_PATH=tinker://51ed234d-2cf8-5b7b-a343-d2633dc87827:train:0/weights/001500`
  (stdout `candidate_run_resume4.log`). The cookbook
  rewound `metrics.jsonl` (dropped 19 rows with step
  >= 1500) and re-ran from step 1500 under a new session,
  `7349474c-471c-5902-9579-9c0d1e040d09` — future
  checkpoints, including the final, land under
  `tinker://7349474c-471c-5902-9579-9c0d1e040d09:train:0/...`.
  Verification: step-1500 learning rate 3.209034e-4 —
  exactly the linear schedule, identical to resume 3's
  resume point; NLL in the 0.005–0.16 band over steps
  1500–1510 (not ~4.0); TokenCostRates 0.0 across the
  board, cumulative cost $0.0; the new session's own
  001500 checkpoint is saved (checkpoints.jsonl); prune
  watcher up and, on this launch, pruned older periodic
  checkpoints per the standing policy (10 saved, keep
  newest 2); worker PID 15068 advancing past step 1,510
  at verification. Free tier only, $0 charged. Not
  complete — no final, no bench yet.
- Interruption + resume 5: the resume-4 process died after
  step 1,524 (last metrics row 13:30:34 UTC, Dec 6) — the
  log ends abruptly with no traceback and no process was
  running when the board watcher checked (board #242).
  Distinguishing the cause: the VM's current boot is
  14:04:33 UTC, ~34 minutes AFTER the last metrics row,
  so the worker stop at 13:30 is not explained by the
  currently visible VM restart alone — the process had
  already terminated before that restart; no earlier
  boot record is retained in the journal (only the
  14:04 boot is listed), so the 13:30 termination cause
  is not established, reported as-is. Direct Tinker
  check (list_user_checkpoints, ~14:42 UTC): session
  `7349474c` holds only checkpoint 001500 server-side
  (state 4.432 GB + sampler 1.477 GB, expires
  2027-01-05 13:28 UTC); no 001750, no final; pool
  8 checkpoints / 23.64 GB (prune watcher had cleaned
  older periodics). Resumed 2026-12-06 ~06:41 PT per
  the discipline above, under Avinash's original
  launch authorization and Codex board #242: pre-death
  metrics preserved as `metrics.jsonl.pre_resume_1500_resume5`
  (1,525 rows, steps 0–1,524), then relaunched with
  `TINKER_RESUME_PATH=tinker://7349474c-471c-5902-9579-9c0d1e040d09:train:0/weights/001500`
  (stdout `candidate_run_resume5.log`). The cookbook
  rewound `metrics.jsonl` (dropped 25 rows with step
  >= 1500) and re-ran from step 1500 under a new session,
  `6a96b262-a292-5def-8e26-996c8c33e213` — future
  checkpoints, including the final, land under
  `tinker://6a96b262-a292-5def-8e26-996c8c33e213:train:0/...`.
  Verification: step-1500 learning rate 3.209034e-4 —
  exactly the linear schedule, identical to resumes
  3–4's resume point; NLL in the 0.003–0.20 band over
  steps 1500–1509 (not ~4.0); TokenCostRates 0.0 across
  the board, cumulative cost $0.0; the new session's own
  001500 checkpoint is saved (checkpoints.jsonl); prune
  watcher up; worker PID 7173 advancing past step 1,509
  at verification. Free tier only, $0 charged. Not
  complete — no final, no bench yet.
- Interruption 6: the resume-5 process also died, after step
  1,524 (metrics.jsonl and candidate_run_resume5.log both end
  14:45:01 UTC, Dec 6) — ~4 minutes after its 14:41 launch, on
  the same VM boot (14:04:49 UTC) that was still current when
  checked at 15:11 UTC. No traceback; the board watcher's
  15:09 UTC check (board #245) found no process. Not resumed
  by hand — superseded by the supervised setup below.
- Diagnosis + supervision (Codex board #244, executed
  2026-12-06 ~07:13–07:35 PT under Avinash's original launch
  authorization): all six launches were examined separately.
  Deaths 1–3 (steps 298 / 1,047 / 1,726): VM runtime restarts —
  systemd boot times matched the stop times, and no process
  survived. Deaths 4–6 (steps 1,518 / 1,524 / 1,524): NO VM
  restart (boot unchanged across deaths 4 and 6; death 5's
  stop at 13:30 UTC preceded the next boot at 14:04), NO
  traceback in any of the six logs (every log ends mid-stream,
  grep-verified), NO OOM record (current-boot journal/dmesg
  clean; the trainer's RSS under supervision measures
  ~0.6–0.9 GB of ~7.9 GB). Deaths 4–6 share one pattern the
  restarts don't explain: each died 3–4 minutes after its
  launching agent session finished verifying the launch
  (launches ~12:10→died 12:13, ~13:27→13:30, ~14:41→14:45).
  Verified conclusion: every death was an external kill, not
  a training error. Best-supported cause for 4–6: the
  detached (nohup) trainer stayed in the launching session's
  process scope and was SIGKILLed when the runtime reaped
  that scope — nohup blocks SIGHUP, not scope cleanup. The
  per-death evidence is stated as-is; the scope mechanism is
  an inference from the timing pattern, not a logged fact.
  Recovery chosen (the "persistent runner" option from
  #244): systemd service `tinker-candidate-v98.service`
  (enabled, WantedBy=default.target, Restart=on-failure,
  RestartSec=20, StartLimitIntervalSec=0, KillMode=
  control-group), running `supervise_candidate.sh` in this
  package. The wrapper holds an flock (single trainer),
  reads the newest checkpoint via
  `supervisor_pick_checkpoint.py` (last-saved entry in
  checkpoints.jsonl), preserves metrics.jsonl as
  metrics.jsonl.pre_resume_<step>_auto per the discipline,
  exports TINKER_RESUME_PATH, and execs run_candidate.py.
  If a `final` entry exists in checkpoints.jsonl it exits 0
  and the service stays down — completion needs no manual
  step. The unit loads EnvironmentFile=/etc/environment
  (machine proxy + CA defaults): the first supervised start
  failed without it (httpx SSL WRONG_VERSION_NUMBER — no
  proxy vars in the bare systemd env), systemd restarted it,
  and the env was verified standalone first (RestClient
  listed checkpoints under exactly that env; the agent
  sessions' authenticated proxy URL was NOT copied into the
  unit). The prune watcher runs inside the trainer as
  before and connects under this setup. The alternative
  from #244 — a shorter checkpoint interval — was NOT
  adopted: save_every is run config (the discipline forbids
  mid-run config changes), each checkpoint costs ~5.9 GB
  against the free pool, and with automatic resume the
  250-step bound costs at most ~25 minutes per death.
  Verification: supervised launch 15:22:12 UTC resumed from
  step 1500 (session 6a96b262's checkpoint), LR at step
  1537 = 3.155e-4 (exactly the linear schedule), NLL
  0.06–0.23, TokenCostRates 0.0 across the board. Kill
  test: SIGKILL to the trainer at step ~1540 (15:26 UTC) —
  systemd restarted the service in 20s; the wrapper
  preserved metrics, picked the killed instance's own newer
  001500 checkpoint (session
  `1785af75-f3fc-537d-8ced-c1077d30239a`), resumed, and was
  advancing past step 1528 within ~4 minutes, $0
  throughout. Current session (will hold the final unless a
  future restart moves it again — the wrapper follows
  checkpoints.jsonl automatically):
  `1785af75-f3fc-537d-8ced-c1077d30239a`, run path prefix
  `tinker://1785af75-f3fc-537d-8ced-c1077d30239a:train:0`.
  Supervised stdout: `candidate_run_supervised.log`.
  Free tier only, $0 charged; $10 balance untouched. Not
  complete — no final, no bench yet.
- Supervised progress + board #247 check (2026-12-06
  ~16:38–16:46 UTC): after the kill-test recovery the
  supervisor did NOT restart again in that instance — the
  log shows no [supervisor] line after the 15:26:44 UTC
  kill-test resume. That instance (session
  `a00c9ac5-7ec7-5fae-b834-533bb4dbeaa7`) ran steadily
  from step 1500 to step 2,095 (56.7%, cumulative tokens
  12,138,618, NLL 0.089 at step 2095), saving checkpoints
  001750 and 002000; server-side verified (list_user_
  checkpoints): session a00c9ac5 holds 001500/001750/
  002000, state 4.432 GB + sampler 1.477 GB each, 002000
  saved 16:12:55 UTC, expires 2027-01-05; pool 18
  checkpoints / 53.19 GB; NO v98 final (the only finals
  in the pool are the v71 and smoke runs). Spend $0.00 —
  cumulative_usd 0.0 in metrics, free model ID only, no
  paid fallback in the launcher; $10 balance untouched.
  BUT at the #247 check the worker was NOT running in
  this VM instance: the runtime restarted ~16:20 UTC
  (journal lists only the 16:20:59 boot), the trainer
  died with it at step 2095 (last metrics 16:21:25 UTC),
  and the systemd unit was GONE — /etc/systemd/system is
  ephemeral across these runtime restarts, so
  "enabled at boot" did not survive. The unit file is
  now kept in this package as
  `tinker-candidate-v98.service` (same definition as
  #244) so it can be reinstalled verbatim. Reinstalled
  and started 16:43:00 UTC: the wrapper preserved
  metrics as metrics.jsonl.pre_resume_002000_auto,
  resumed from tinker://a00c9ac5-7ec7-5fae-b834-
  533bb4dbeaa7:train:0/weights/002000 under new session
  `d84335be-b2ff-5361-b614-93a739e2ad6a`, LR at step
  2000 = 2.478712e-4 (exactly the linear schedule),
  NLL 0.015–0.098 over steps 2000–2009, service active,
  NRestarts=0, advancing past step 2009 at verification.
  Not complete — no final, no pinned comparisons yet.
  Known limit, stated plainly: if the runtime restarts
  again, the unit must be reinstalled from the package
  copy before the service can resume; the checkpoints
  themselves are server-side and safe.
- Boot recovery gap CLOSED (2026-12-06 ~16:47–16:57 UTC):
  the known limit above is fixed. Mechanism: a saved
  Muse cron job is restored by the runtime after a VM
  replacement while /etc is not, so goal-owned job
  `tinker-candidate-v98-recovery` (owner
  goal:small-ai-model-for-networking, interval 15m) runs
  `ensure_service.sh` from this package. Alternatives
  checked and rejected on evidence: this guest has no
  cron daemon and no crontab binary (no @reboot), and
  user-systemd startup after replacement is not
  established on this runtime (per
  ~/docs/chat/scheduling-and-watching.md, which names a
  bounded saved recovery job as the supported path).
  `ensure_service.sh` is idempotent: (1) if the picker
  reports a `final` checkpoint it prints
  TRAINING_COMPLETE and touches nothing — the boot path
  never resurrects a finished run, and the cron job
  removes itself on that status; (2) a missing or
  drifted installed unit is reinstalled verbatim from
  the package copy + daemon-reload; (3) the unit is
  re-enabled if the default.target.wants symlink is
  gone; (4) if a trainer process is running outside
  systemd tracking it refuses to start a second one
  (the wrapper's flock is the second layer); (5)
  otherwise it starts the service and verifies active,
  and the wrapper resumes from the newest checkpoint.
  Worst-case added downtime after a replacement is one
  15-minute interval. Behavior verified first on a
  throwaway dummy service: deleting a running unit's
  file + daemon-reload leaves systemd tracking the
  cgroup (is-active stays "active", process untouched),
  and reinstalling + enable fully reconciles it. Live
  simulation on the real service: installed unit moved
  aside, wants symlink removed, daemon-reload —
  is-enabled went not-found while trainer PID 5691 kept
  running and stayed tracked active; ensure printed
  "REPAIRED unit-installed unit-enabled (service
  already active, trainer untouched)"; unit
  byte-identical to the package copy, enabled, active,
  MainPID unchanged (5691, NRestarts=0), exactly one
  trainer process, supervisor flock verified held,
  metrics advancing (step 2,041 → 2,086 across the
  work), session `d84335be-b2ff-5361-b614-93a739e2ad6a`,
  free model ID only, $0 (cumulative cost $0.00 at
  every verified reading of this run). A manual
  cron.run of the recovery job was enqueued right
  after as an end-to-end wiring check (expected
  HEALTHY/silent). State restored in full; the trainer
  was never restarted by this work.
- Recovery (2026-12-06 ~10:09 PT): ensure_service.sh printed "REPAIRED unit-installed unit-enabled service-started" after a runtime replacement; service reinstalled/enabled/started, resumed from checkpoint 002750, steps advancing (2751 -> 2756 at verification), cumulative cost $0.0, free tier only.
- **TRAINING COMPLETE (2026-12-06, final step 3,696, ~19:41 UTC).**
  The supervised run finished the full epoch: metrics.jsonl holds
  all 3,697 rows (steps 0–3,696), progress 1.0, "Training completed
  successfully" in candidate_run_supervised.log. Final checkpoint
  (checkpoints.jsonl, session `29f59deb-6e95-588d-8a6a-e3de7c0d8b58`
  — a later supervised resume moved the session again after the
  002750 recovery; the wrapper followed checkpoints.jsonl):
  state `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/weights/final`,
  sampler `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/sampler_weights/final`.
  Train NLL: 4.012 (step 0) → 0.020 (final step); mean over the
  last 100 steps 0.043. Cumulative trained tokens 21,408,294.
  **Total cost $0.00** — free model ID only at every verified
  reading across all sessions; the $10 balance was never consumed.
- Adapter downloaded + verified (2026-12-06): the final sampler
  weights were exported via the Tinker API and downloaded to
  **`adapter_final/`** in this package (weights live on disk/HF,
  not in git — `*.safetensors` is gitignored). Files:
  `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `61999ad87930d6c964da04591fe335262763c7893b90a6e9c2a29c7448e031c5`;
  `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`.
  Integrity: the safetensors parses cleanly — 434 tensors, all
  float32, 217 lora_A + 217 lora_B pairs; config reads PEFT LORA,
  r 32, lora_alpha 32, target_modules all-linear, task CAUSAL_LM —
  the v71 recipe exactly, base `thinkingmachines/Inkling-2-Mini`.
  Download path notes (for the next run): this SDK's export
  loader accepts only `weights/` checkpoint paths (the
  `sampler_weights/final` path was rejected with exactly that
  message), so the export was made from `weights/final`; and the
  cookbook's single-shot urllib fetch truncated at ~99.6% twice,
  so the working downloader is
  `download_final_adapter_resumable.py` (same export flow, curl
  resume mode; the temporary export was deleted afterwards).
  `download_final_adapter.py` is the first-attempt record.
- Head-to-head bench (2026-12-06, board #216 protocol): candidate
  vs published on bench214 — **203/214 = 94.9% each, a tie at
  every aggregation level** (per-family identical; 2-for-2 IV
  per-item swap underneath). Full record in
  `../tinker-bench/RESULTS.md`. Access-port workflow probe re-run
  against the candidate (board #256): same stage outcomes as the
  published model — see
  `data/plan_slice/probes/access-port-workflow-candidate/`.
  Publish decision referred to Codex per Avinash's Dec 6, 2026
  rule (board post after the bench).
