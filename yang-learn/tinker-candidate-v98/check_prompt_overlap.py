#!/usr/bin/env python3
"""Stricter prompt-only overlap re-check for the v98 candidate snapshot.

Compares the prompts in train_candidate_chat.jsonl (the exact artifact a
training run would consume) against every eval set, using sha256 of the
raw prompt string — the same prompt-only key as the board #215 check.
Reports, per set, how many eval records were checked and how many
collide. Run after the board #216 exclusion cleanup; expected result is
zero collisions everywhere.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE.parent / "corpus"
BENCH = HERE.parent / "tinker-bench"


def key_prompt(prompt: str) -> str:
    return hashlib.sha256(prompt.encode()).hexdigest()


def load_prompts(path: Path):
    for line in path.read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            if "prompt" in rec:
                yield rec["prompt"]


def check(label: str, paths: list[Path], cand: set[str]) -> int:
    n = hits = 0
    for p in paths:
        for prompt in load_prompts(p):
            n += 1
            if key_prompt(prompt) in cand:
                hits += 1
    print(f"{label}: {n} eval records checked, {hits} prompt collisions")
    return hits


def main() -> int:
    cand: set[str] = set()
    n_cand = 0
    for line in (HERE / "train_candidate_chat.jsonl").read_text().splitlines():
        if line.strip():
            n_cand += 1
            cand.add(key_prompt(json.loads(line)["messages"][0]["content"]))
    print(f"candidate: {n_cand} records, {len(cand)} distinct prompts")

    holdouts = [p for p in sorted(CORPUS.glob("holdout*.jsonl"))
                if "combined" not in p.name]
    dev = [p for p in sorted(CORPUS.glob("dev*.jsonl"))
           if "combined" not in p.name]
    total = 0
    total += check("holdouts (all)", holdouts, cand)
    total += check("holdout_v98 only (v98 workflow/composition holdout)",
                   [CORPUS / "holdout_v98.jsonl"], cand)
    total += check("NetConfEval translation", [BENCH / "nce_trans_input.jsonl"], cand)
    total += check("NetConfEval conflict", [BENCH / "nce_conf_input.jsonl"], cand)
    total += check("bench v1 (benchmark.jsonl + held_out.jsonl)",
                   [CORPUS / "benchmark.jsonl", HERE.parent / "held_out.jsonl"], cand)
    total += check("dev (all)", dev, cand)
    print(f"TOTAL collisions: {total}")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
