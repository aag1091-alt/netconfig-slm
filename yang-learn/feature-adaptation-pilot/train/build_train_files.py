#!/usr/bin/env python3
"""Build the matched direction-arm training files for the pilot.

Supervision comes from the oracle's outcomes (decision + edits +
question), rendered as the assistant completion for each training
case's prompt. The two arms are the two generation directions
(backward vs forward). Matched = equal supervised-token budget:
supervised tokens are counted with the cookbook tokenizer/renderer
(full rendered sequence minus generation prompt, the assistant span),
each arm is shuffled with a fixed seed and trimmed record-by-record
until both arms sit at the smaller arm's budget (within one record).

Run with the tinker-smoke venv python (tinker + cookbook):
  yang-learn/tinker-smoke/.venv/bin/python build_train_files.py
"""
from __future__ import annotations

import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent
DATA = PILOT / "data"
FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
SEED = 20261218


def completion_of(outcome) -> str:
    cand = {"decision": outcome["decision"], "edits": outcome["edits"]}
    if outcome["decision"] == "clarify":
        cand["question"] = outcome["question"]
    return json.dumps(cand)


def main() -> int:
    from tinker_cookbook import model_info, renderers
    from tinker_cookbook.renderers import TrainOnWhat
    from tinker_cookbook.tokenizer_utils import get_tokenizer

    renderer_name = model_info.get_recommended_renderer_name(
        FREE_MODEL_ID)
    tokenizer = get_tokenizer(FREE_MODEL_ID)
    renderer = renderers.get_renderer(renderer_name, tokenizer)

    cases = {json.loads(l)["case_id"]: json.loads(l)
             for l in open(DATA / "cases_train.jsonl") if l.strip()}
    outcomes = {json.loads(l)["case_id"]: json.loads(l)
                for l in open(DATA / "cases_train_outcomes.jsonl")
                if l.strip()}

    arms = {"bwd": [], "fwd": []}
    for case in cases.values():
        outcome = outcomes[case["case_id"]]
        completion = completion_of(outcome)
        messages = [{"role": "user", "content": case["prompt"]},
                    {"role": "assistant", "content": completion}]
        _inp, weights = renderer.build_supervised_example(
            messages, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
        sup_tokens = int((weights > 0).sum())
        arms["bwd" if case["direction"] == "backward" else "fwd"].append(
            {"case_id": case["case_id"], "messages": messages,
             "sup_tokens": sup_tokens})

    totals = {k: sum(r["sup_tokens"] for r in v) for k, v in arms.items()}
    print(f"supervised tokens available per arm: {totals}")
    # Matched arms: exactly TARGET_RECORDS records each (divisible by
    # the batch size, so both arms consume the same number of steps
    # per epoch), with supervised-token totals swapped to within
    # TOLERANCE of each other.
    TARGET_RECORDS = 64
    TOLERANCE = 0.03
    kept = {}
    for name, rows in arms.items():
        random.Random(SEED).shuffle(rows)
        kept[name] = rows[:TARGET_RECORDS]
        assert len(kept[name]) == TARGET_RECORDS, (
            f"arm {name}: only {len(rows)} records available, "
            f"need {TARGET_RECORDS}")
    def total(name):
        return sum(r["sup_tokens"] for r in kept[name])
    for _ in range(200):
        a, b = "bwd", "fwd"
        ta, tb = total(a), total(b)
        if abs(ta - tb) <= TOLERANCE * max(ta, tb):
            break
        heavy = a if ta > tb else b
        # swap within the heavy arm only (direction purity): replace
        # its largest kept record with its smallest unkept one
        pool = [r for r in arms[heavy] if r not in kept[heavy]]
        if not pool:
            break
        big = max(kept[heavy], key=lambda r: r["sup_tokens"])
        small = min(pool, key=lambda r: r["sup_tokens"])
        if small["sup_tokens"] >= big["sup_tokens"]:
            break
        kept[heavy].remove(big)
        kept[heavy].append(small)
    manifest = {"target_records_per_arm": TARGET_RECORDS, "arms": {}}
    for name, rows in kept.items():
        out = HERE / f"train_{name}_chat.jsonl"
        with open(out, "w") as fh:
            for r in rows:
                fh.write(json.dumps({"messages": r["messages"]}) + "\n")
        manifest["arms"][name] = {
            "records_available": len(arms[name]),
            "records_kept": len(rows),
            "supervised_tokens": total(name), "file": out.name}
        print(f"arm {name}: kept {len(rows)}/{len(arms[name])} "
              f"records, {total(name)} supervised tokens -> {out}")
    (HERE / "TRAIN_FILES_MANIFEST.json").write_text(
        json.dumps(manifest, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
