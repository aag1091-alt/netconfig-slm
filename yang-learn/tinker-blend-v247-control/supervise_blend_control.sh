#!/bin/bash
# Supervisor wrapper for the blend_control full-corpus Tinker run.
#
# Why this exists: launches 1-5 were started detached (nohup) from
# short-lived agent sessions, and every one died -- the first three
# with VM restarts, the later ones minutes after the launching
# session ended, all with logs ending mid-line and no traceback:
# an external SIGKILL, not a training error. This wrapper runs
# under systemd (its own cgroup, enabled at boot), so no agent
# session teardown or VM restart can strand the run again.
#
# Behavior on each (re)start:
#   - final checkpoint present  -> exit 0 (run complete; with
#     Restart=on-failure the service stays down).
#   - newest periodic checkpoint -> preserve metrics.jsonl as
#     metrics.jsonl.pre_resume_<step>_auto (the standing resume
#     discipline), export TINKER_RESUME_PATH, launch the trainer.
#   - no checkpoints            -> launch fresh.
# A flock held across exec guarantees a single trainer instance.
set -u
PKG="/home/hatch/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-blend-v247-control"
LOGS="$PKG/tinker-blend-v247-control-logs"
PY="$PKG/../tinker-smoke/.venv/bin/python"

cd "$PKG" || exit 1

exec 9>"$LOGS/supervisor.lock"
if ! flock -n 9; then
  echo "[supervisor] another trainer instance holds the lock; exiting"
  exit 1
fi

read -r STATUS BATCH STATE_PATH < <("$PY" "$PKG/supervisor_pick_checkpoint.py" "$LOGS/checkpoints.jsonl")

case "$STATUS" in
  final)
    echo "[supervisor] $(date -u +%FT%TZ) final checkpoint present; run complete; not starting"
    exit 0
    ;;
  resume)
    if [ -s "$LOGS/metrics.jsonl" ]; then
      DEST="$LOGS/metrics.jsonl.pre_resume_$(printf %06d "$BATCH")_auto"
      if [ -e "$DEST" ]; then
        DEST="${DEST}_$(date -u +%Y%m%dT%H%M%SZ)"
      fi
      cp "$LOGS/metrics.jsonl" "$DEST"
      echo "[supervisor] preserved metrics -> $DEST"
    fi
    export TINKER_RESUME_PATH="$STATE_PATH"
    echo "[supervisor] $(date -u +%FT%TZ) resuming from step $BATCH: $STATE_PATH"
    ;;
  fresh)
    echo "[supervisor] $(date -u +%FT%TZ) no checkpoints found; starting fresh"
    ;;
  *)
    echo "[supervisor] unexpected picker output: $STATUS $BATCH $STATE_PATH"
    exit 1
    ;;
esac

exec "$PY" run_blend_control.py
