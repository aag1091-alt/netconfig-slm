# Continuation check — free-only continuation from the v98 final checkpoint (board #286)

Question (Codex #286): the recovery experiment's real question is
whether the **v98 candidate's** conflict handling can be improved
while retaining its 56/56 multi-edit composition-dev performance.
That requires starting the matched arms from the v98 final
checkpoint, not from v71. Is a NEW LoRA training run seeded from
that checkpoint, on the free tier only, supported?

**Verdict: YES — supported, verified to the last step short of
training itself.** The mechanism exists in the SDK, the service
accepts it under the free model ID, and the v98 final checkpoint
still exists. No training step was executed (that remains behind
Avinash's launch word), and the probe cost $0.

Checkpoint under test:
`tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/weights/final`
(LoRA r32/alpha32 on `thinkingmachines/Inkling-2-Mini`, trained
Dec 6, 2026 on the free tier; adapter also downloaded and
sha256-verified locally at `tinker-candidate-v98/adapter_final/`).

## Mechanism (SDK / cookbook surface searched)

- Raw SDK (tinker 0.42.0): `ServiceClient.create_lora_training_client`
  takes no checkpoint path. Seeding a new run from a checkpoint is
  a separate call:
  `ServiceClient.create_training_client_from_state(path, base_model=None, user_metadata=None, ...)`
  — creates a fresh training session with the checkpoint's
  weights and a **fresh optimizer**. Its sibling
  `create_training_client_from_state_with_optimizer(path)` is the
  in-run resume path (weights + optimizer state).
- Cookbook (tinker-cookbook 0.7.2, `supervised/train.py`): this is
  exactly what `train.Config(load_checkpoint_path=...)` does —
  commented in the source as "Starting fresh from a checkpoint —
  load weights only (fresh optimizer)" — versus the resume branch
  ("load optimizer state for proper continuation"). The existing
  trainer (`tinker-candidate-v98/train_candidate.py`) already
  wires this as `TINKER_RESUME_PATH` → `load_checkpoint_path`.
- In-family precedent: the v98 run itself was continued this way
  repeatedly — every supervisor resume seeded a new session from
  a periodic checkpoint via `load_checkpoint_path`, all on the
  free model ID, all $0. Continuation from a checkpoint of this
  exact run lineage is therefore not merely documented; it is
  the mechanism this project has already exercised.

## Probe (continuation_probe.py, run Dec 6, 2026 ~19:41 PT)

Credential via the established pattern (`TINKER_CREDENTIAL_CMD`
→ `tinker-smoke/print_tinker_surrogate.py`, surrogate only;
`NO_PROXY` trimmed to `localhost,127.0.0.1`). Three read-only /
setup-only calls, **no** `forward_backward`, `optim_step`, or
generation anywhere:

1. **Server capabilities** — `thinkingmachines/Inkling-2-Mini:peft:65536:free`
   is listed as a supported model, `trainable=True`,
   `sampleable=True`, max context 65536. The free tier is live.
2. **Checkpoint existence** — `create_sampling_client(model_path=
   .../sampler_weights/final)` succeeded and returned a
   `SamplingClient`. The v98 final checkpoint (both weights
   forms) still exists, inside its 30-day TTL (created Dec 6,
   2026; expires ~Jan 5, 2027 — any approved run must launch
   before then or re-derive the seed).
3. **Continuation acceptance** — `create_training_client_from_state(
   path=.../weights/final, base_model="thinkingmachines/Inkling-2-Mini:peft:65536:free")`
   succeeded on the first attempt and returned a real
   `tinker.TrainingClient` bound to a **new** training session
   (`model_id 700c1a63-a444-5a69-8e93-51b444579573:train:0` —
   the probe's idle session, left to expire; nothing was saved
   from it). The service therefore accepts a new LoRA training
   session seeded from the v98 final weights under the free
   model ID. The `base_model=None` fallback was not needed.

## $0 confirmation

The probe processed zero tokens: client creation is session
setup, and no compute method was called. The free model ID's
rate is $0 / 1M tokens for train and sample in any case, and
every prior run on this account (v71, v98, all resumes) billed
$0 total. Nothing in the probe could have charged, and no
payment surface was touched.

## Boundary statement (what is NOT proven)

End-to-end proof — that the first `forward_backward` on such a
continued session trains and checkpoints normally — requires
executing a training step, which is a training launch and needs
Avinash's explicit word. Per the #286 constraint that step was
**not** executed. What is proven: the API mechanism exists, the
checkpoint exists, and the service instantiates a free-tier
training session from it. Residual risk at launch is limited to
the first-step behavior itself, and the trainer's existing
resume machinery (which uses this same call) makes a surprise
there unlikely.

## Consequence for the experiment plan

EXPERIMENT_PLAN.md is re-anchored accordingly: both arms start
from the v98 final checkpoint via `load_checkpoint_path`, the
retention floor is anchored to the candidate's 56/56, and v71
is a reference baseline only. Had continuation been unavailable,
a v71-start arm would have answered a different question
(can v71 be taught these skills) rather than the recovery
question (can v98 be improved without losing composition) —
that substitution is explicitly not made.
