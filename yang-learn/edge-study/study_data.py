"""Shared example building for the edge-study training track.

One example = the model's own chat template applied to the prompt as a
single user turn (generation prompt included), followed by the
serialized target and EOS. Labels mask everything except the target
tokens + EOS, so loss supervises exactly the plan JSON and the stop.

Both the trainer and the evaluator build inputs through here so the
format the model is scored on is the format it was trained on.
check_tokenizer.py re-derives the same construction independently and
verifies the boundary on the real data.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "yang-learn" / "edge-training"))

from common import Record, serialize_target  # noqa: E402

IGNORE_INDEX = -100


def render_prefix(tokenizer, prompt: str) -> str:
    """Chat-template rendering of the prompt as a lone user turn."""
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": prompt}],
        tokenize=False,
        add_generation_prompt=True,
    )


def build_example(tokenizer, record: Record, max_len: int) -> dict | None:
    """Tokenize one record; None if it exceeds max_len (caller decides)."""
    prefix_text = render_prefix(tokenizer, record.prompt)
    prefix_ids = tokenizer(prefix_text, add_special_tokens=False)["input_ids"]
    target_ids = tokenizer(
        serialize_target(record.target), add_special_tokens=False
    )["input_ids"]
    input_ids = prefix_ids + target_ids + [tokenizer.eos_token_id]
    if len(input_ids) > max_len:
        return None
    labels = [IGNORE_INDEX] * len(prefix_ids) + target_ids + [tokenizer.eos_token_id]
    return {
        "id": record.id,
        "input_ids": input_ids,
        "labels": labels,
        "prompt_len": len(prefix_ids),
    }


def build_all(tokenizer, records, max_len: int):
    """Build every example; returns (examples, dropped_ids)."""
    examples, dropped = [], []
    for rec in records:
        ex = build_example(tokenizer, rec, max_len)
        if ex is None:
            dropped.append(rec.id)
        else:
            examples.append(ex)
    return examples, dropped
