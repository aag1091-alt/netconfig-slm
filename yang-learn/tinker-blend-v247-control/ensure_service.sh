#!/bin/bash
# Boot/recovery ensure for the v98 candidate training service.
#
# Why this exists: the systemd unit lives in /etc/systemd/system,
# which does NOT survive a VM runtime replacement -- the restart
# at ~16:20 UTC on 2026-12-06 wiped it and the service had to be
# reinstalled by hand (see README run record, board #247). The
# runtime restores saved Muse cron jobs after a replacement but
# not /etc, so a goal-owned cron job
# (tinker-blend-v247-control-recovery, every 15m) runs this script;
# this script is the actual mechanism and is idempotent.
#
# What it does, in order:
#   1. If checkpoints.jsonl already has a `final` entry, the run
#      is complete: print TRAINING_COMPLETE and exit 0. The boot
#      path never resurrects a finished run (the supervisor
#      wrapper also exits 0 on `final`; this check keeps the
#      service from even being (re)installed/started).
#   2. If the installed unit is missing or differs from the
#      package copy, install it verbatim and daemon-reload.
#   3. If the unit is not enabled (the default.target.wants
#      symlink lives in /etc too), enable it.
#   4. If the service is active, done. If a trainer process is
#      running outside systemd's tracking (possible when a unit
#      file is removed under a live cgroup -- systemd keeps the
#      cgroup but a fresh boot has no process at all), do NOT
#      start a second one: the supervisor's flock would refuse
#      it anyway; report and exit 0.
#   5. Otherwise start the service and verify it became active.
#      supervise_blend_control.sh then resumes from the newest
#      checkpoint in checkpoints.jsonl on its own.
#
# Output: exactly one status line on stdout, prefixed with one of
#   HEALTHY / REPAIRED / TRAINER_RUNNING_UNMANAGED /
#   TRAINING_COMPLETE / FAILED
# Exit code 0 for every non-FAILED outcome, 1 for FAILED.
set -u
PKG="/home/hatch/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-blend-v247-control"
LOGS="$PKG/tinker-blend-v247-control-logs"
PY="$PKG/../tinker-smoke/.venv/bin/python"
UNIT_SRC="$PKG/tinker-blend-v247-control.service"
UNIT_DST="/etc/systemd/system/tinker-blend-v247-control.service"
SVC="tinker-blend-v247-control.service"

fail() { echo "FAILED $*"; exit 1; }

# 1. Completion gate -- checked before touching systemd at all.
read -r STATUS _ < <("$PY" "$PKG/supervisor_pick_checkpoint.py" "$LOGS/checkpoints.jsonl" 2>/dev/null) || STATUS="unknown"
if [ "$STATUS" = "final" ]; then
  echo "TRAINING_COMPLETE final checkpoint present in checkpoints.jsonl; service left down"
  exit 0
fi

actions=""

# 2. Unit file present and identical to the package copy?
if ! cmp -s "$UNIT_SRC" "$UNIT_DST" 2>/dev/null; then
  install -m 0644 "$UNIT_SRC" "$UNIT_DST" || fail "could not install unit file"
  systemctl daemon-reload || fail "daemon-reload failed after unit install"
  actions="${actions}unit-installed "
fi

# 3. Enabled at the guest's boot target (default.target)?
if [ "$(systemctl is-enabled "$SVC" 2>/dev/null)" != "enabled" ]; then
  systemctl enable "$SVC" >/dev/null 2>&1 || fail "systemctl enable failed"
  actions="${actions}unit-enabled "
fi

# 4. Already running under systemd?
if systemctl is-active --quiet "$SVC"; then
  if [ -n "$actions" ]; then
    echo "REPAIRED ${actions}(service already active, trainer untouched)"
  else
    echo "HEALTHY service active"
  fi
  exit 0
fi

# 4b. Trainer alive outside systemd tracking? Never double-run.
if pgrep -f "run_blend_control.py" >/dev/null 2>&1; then
  echo "TRAINER_RUNNING_UNMANAGED ${actions}trainer process present but service not active; not starting a second trainer"
  exit 0
fi

# 5. Start it and verify.
systemctl start "$SVC" || fail "systemctl start failed"
for _ in 1 2 3 4 5 6; do
  systemctl is-active --quiet "$SVC" && break
  sleep 5
done
systemctl is-active --quiet "$SVC" || fail "service did not become active after start"
echo "REPAIRED ${actions}service-started"
exit 0
