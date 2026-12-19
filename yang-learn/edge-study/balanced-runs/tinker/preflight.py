#!/usr/bin/env python3
"""Tinker preflight for the edge-study balanced-variant run.

Identical to tinker-comparison/preflight.py. Run via launch.py
(credential route). Checks, in order:
  1. Live model catalog (get_server_capabilities): the free model ID
     thinkingmachines/Inkling-2-Mini:peft:65536:free must be present.
     The exact ID found is printed. Any OTHER :free IDs are printed
     too. This run uses ONLY the expected free ID; if it is absent,
     STOP -- no paid fallback exists anywhere in this study.
  2. Concurrency: list recent sessions and training runs. A session
     in status "active" that predates this preflight process, or a
     training run whose last_request_time is within the last 15
     minutes, counts as a competing job -> STOP and report.

Prints a JSON verdict line prefixed PREFLIGHT:. Exit 0 = clear to
train, 3 = blocked (reason in the verdict).
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
RECENT_RUN_SECONDS = 15 * 60


def main() -> int:
    import tinker

    started = time.time()
    verdict: dict = {"free_model_id_expected": FREE_MODEL_ID}
    service = tinker.ServiceClient()

    caps = service.get_server_capabilities()
    names = [m.model_name for m in caps.supported_models
             if m.model_name]
    verdict["catalog_count"] = len(names)
    verdict["free_ids_in_catalog"] = [n for n in names
                                      if ":free" in n]
    verdict["free_model_id_confirmed"] = FREE_MODEL_ID in names
    if FREE_MODEL_ID not in names:
        verdict["blocked"] = ("free model ID not in live catalog; "
                              "no paid fallback permitted")
        print("PREFLIGHT: " + json.dumps(verdict))
        return 3

    rest = service.create_rest_client()
    resp = rest.search_sessions(
        tinker.types.SessionSearchRequest(limit=50)).result()
    active_foreign = []
    for s in resp.sessions:
        status = getattr(s.status, "type", None)
        if status != "active":
            continue
        created = s.created_at
        if created.tzinfo is None:
            created = created.replace(tzinfo=timezone.utc)
        # Sessions created around/after this preflight started are
        # this process's own plumbing, not a competing job.
        if created.timestamp() < started - 60:
            active_foreign.append({
                "session_id": s.session_id,
                "created_at": created.isoformat(),
                "checkpoints_count": s.checkpoints_count,
            })
    verdict["active_foreign_sessions"] = active_foreign

    runs = rest.list_training_runs(limit=20).result().training_runs
    now = datetime.now(timezone.utc)
    recent_runs = []
    for r in runs:
        lrt = r.last_request_time
        if lrt.tzinfo is None:
            lrt = lrt.replace(tzinfo=timezone.utc)
        age = (now - lrt).total_seconds()
        if age < RECENT_RUN_SECONDS:
            recent_runs.append({
                "training_run_id": r.training_run_id,
                "base_model": r.base_model,
                "last_request_age_seconds": round(age),
            })
    verdict["recent_training_runs"] = recent_runs
    verdict["latest_training_run_last_request"] = (
        max((r.last_request_time.isoformat() for r in runs),
            default=None))

    if active_foreign or recent_runs:
        verdict["blocked"] = (
            "competing Tinker job detected (active session and/or "
            "training run active within the last 15 minutes)")
        print("PREFLIGHT: " + json.dumps(verdict))
        return 3

    verdict["blocked"] = None
    print("PREFLIGHT: " + json.dumps(verdict))
    return 0


if __name__ == "__main__":
    sys.exit(main())
