#!/usr/bin/env python3
"""Verify the Part A premise of the board #259 paired comparison:
NEITHER checkpoint trained on the reserved v98 workflow holdout
(yang-learn/corpus/holdout_v98.jsonl, 120 records).

Three independent checks:
  1. Manifest audit -- every source file of both training snapshots
     (tinker-full/DATA_MANIFEST.json for the published v71 arm,
     tinker-candidate-v98/SNAPSHOT_MANIFEST.json for the candidate)
     is a corpus/train*.jsonl file; no holdout/dev/test/benchmark
     file, and specifically not corpus/holdout_v98.jsonl.
  2. Prompt-hash check -- sha256 of each holdout prompt against the
     set of user-message prompts in each snapshot's exact training
     artifact (train_full_chat.jsonl / train_candidate_chat.jsonl).
  3. Completion-hash check -- same for the holdout completions
     against the snapshots' assistant messages (a record could in
     principle leak via its answer text even with a reworded
     prompt).

Expected: 0 collisions everywhere.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

YL = Path(__file__).resolve().parent.parent
HOLDOUT = YL / "corpus" / "holdout_v98.jsonl"

SNAPSHOTS = {
    "published (v71)": (
        YL / "tinker-full" / "DATA_MANIFEST.json",
        YL / "tinker-full" / "train_full_chat.jsonl"),
    "candidate (v98)": (
        YL / "tinker-candidate-v98" / "SNAPSHOT_MANIFEST.json",
        YL / "tinker-candidate-v98" / "train_candidate_chat.jsonl"),
}


def h(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def main() -> int:
    hold = [json.loads(l) for l in HOLDOUT.read_text().splitlines()
            if l.strip()]
    hold_prompts = {h(r["prompt"]) for r in hold}
    hold_completions = {h(r["completion"]) for r in hold}
    print(f"holdout_v98: {len(hold)} records, "
          f"{len(hold_prompts)} distinct prompts")

    failures = 0
    for arm, (manifest_path, chat_path) in SNAPSHOTS.items():
        man = json.loads(manifest_path.read_text())
        srcs = man["source_files"]
        bad = [s for s in srcs
               if not s.startswith("corpus/train")
               or "holdout_v98" in s]
        print(f"\n[{arm}] manifest: {man['records_written']} records, "
              f"{len(srcs)} source files, non-train sources: {bad}")
        if bad or man["records_written"] == 0:
            failures += 1
        prompts, completions = set(), set()
        n = 0
        for line in chat_path.read_text().splitlines():
            if not line.strip():
                continue
            n += 1
            msgs = json.loads(line)["messages"]
            prompts.add(h(msgs[0]["content"]))
            completions.add(h(msgs[1]["content"]))
        p_hit = len(hold_prompts & prompts)
        c_hit = len(hold_completions & completions)
        print(f"[{arm}] chat artifact: {n} records; "
              f"holdout prompt collisions: {p_hit}; "
              f"holdout completion collisions: {c_hit}")
        if p_hit or c_hit:
            failures += 1
    verdict = ("PASS -- neither checkpoint trained on holdout_v98"
               if failures == 0 else "FAIL")
    print(f"\nVERDICT: {verdict}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
