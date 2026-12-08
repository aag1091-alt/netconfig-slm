#!/usr/bin/env python3
"""Pick the resume point for the supervised v143 full-corpus run.

Reads checkpoints.jsonl (append-ordered by save time) and prints
one line:

  final 0 -                      a final checkpoint exists; done
  resume <batch> <state_path>    newest periodic checkpoint
  fresh 0 -                      no checkpoints yet

Used by supervise_candidate.sh; kept separate so it is testable.
"""
import json
import sys


def main() -> int:
    path = sys.argv[1]
    final = None
    newest = None
    try:
        lines = open(path).read().splitlines()
    except FileNotFoundError:
        lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        entry = json.loads(line)
        if entry.get("name") == "final":
            final = entry
        else:
            newest = entry
    if final is not None:
        print("final 0 -")
    elif newest is not None:
        print(f"resume {newest['batch']} {newest['state_path']}")
    else:
        print("fresh 0 -")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
