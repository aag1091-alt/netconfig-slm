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

- Launched: 2026-12-05 (PT), from this package.
- Session / run path: _filled in after launch verification_
- First verified steps / NLL: _filled in after launch verification_
