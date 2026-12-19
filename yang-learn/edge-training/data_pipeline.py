"""Tokenization pipeline: JSONL records -> (input_ids, labels) with
completion-only loss masking and explicit truncation accounting.

Sequence layout for one record:

    [BOS?] <prompt tokens> <target tokens> <EOS>
    labels:  -100 ......... target ids ..... EOS id

The model input is the prompt ONLY (render_model_input) — the record id
and the target/gold fields are never part of the input. Loss is computed
ONLY on the serialized-target tokens (the '{"plan": n}' text) plus the
final EOS, so the model learns both the answer and when to stop. Prompt
tokens are masked with -100.

Truncation policy (never silent):
  - ``drop``  (default): a record whose full tokenized length exceeds
    ``max_len`` is dropped, and its id is recorded in the pipeline stats.
  - ``error``: the same condition raises TruncationError immediately.

The target JSON is never partially truncated: a cut-off JSON object would
be unparseable and would teach the model to emit broken JSON.

This module depends only on a minimal tokenizer protocol (``encode`` +
``eos_token_id``) so it can be unit-tested with a stub tokenizer; use
``HFTokenizerAdapter`` for real Hugging Face tokenizers.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from common import Record, serialize_target

IGNORE_INDEX = -100
TRUNCATION_POLICIES = ("drop", "error")


class TruncationError(ValueError):
    """Raised under the 'error' policy when a record exceeds max_len."""


class HFTokenizerAdapter:
    """Adapt a transformers AutoTokenizer to the pipeline protocol.

    Encoding is done with add_special_tokens=False and the parts are
    assembled by the pipeline itself, so prompt/completion boundaries —
    and therefore the mask — are exact.
    """

    def __init__(self, tokenizer, add_bos: bool = True):
        self._tok = tokenizer
        self.add_bos = add_bos and tokenizer.bos_token_id is not None
        self.bos_token_id = tokenizer.bos_token_id
        self.eos_token_id = tokenizer.eos_token_id

    def encode(self, text: str) -> list[int]:
        return self._tok(text, add_special_tokens=False)["input_ids"]


def load_hf_tokenizer(model_id: str):
    """Load an AutoTokenizer and wrap it in HFTokenizerAdapter."""
    from transformers import AutoTokenizer

    return HFTokenizerAdapter(AutoTokenizer.from_pretrained(model_id))


def render_model_input(record: Record) -> str:
    """The exact text rendered into a model input for a record.

    It is the prompt and nothing else: no id, no target, no gold fields.
    Both the training pipeline and the CPU eval harness go through this
    function so the guarantee is testable in one place.
    """
    return record.prompt


def build_example(record: Record, tokenizer, max_len: int) -> dict | None:
    """Tokenize one record into input_ids/labels, or None if over max_len.

    The caller (build_dataset) owns the truncation *policy*; this function
    only reports length by returning None for over-length records.
    """
    prompt_ids = tokenizer.encode(render_model_input(record))
    target_ids = tokenizer.encode(serialize_target(record.target))
    if getattr(tokenizer, "add_bos", False):
        prompt_ids = [tokenizer.bos_token_id] + prompt_ids
    completion_ids = target_ids + [tokenizer.eos_token_id]
    input_ids = prompt_ids + completion_ids
    if len(input_ids) > max_len:
        return None
    labels = [IGNORE_INDEX] * len(prompt_ids) + completion_ids
    return {
        "id": record.id,
        "input_ids": input_ids,
        "labels": labels,
        "prompt_len": len(prompt_ids),
        "completion_len": len(completion_ids),
    }


@dataclass
class PipelineStats:
    total: int = 0
    kept: int = 0
    dropped_too_long: list = field(default_factory=list)
    kept_token_lengths: list = field(default_factory=list)

    def to_dict(self) -> dict:
        lengths = self.kept_token_lengths
        return {
            "total": self.total,
            "kept": self.kept,
            "dropped_too_long": list(self.dropped_too_long),
            "dropped_count": len(self.dropped_too_long),
            "kept_len_min": min(lengths) if lengths else 0,
            "kept_len_max": max(lengths) if lengths else 0,
            "kept_len_mean": (sum(lengths) / len(lengths)) if lengths else 0.0,
        }


def build_dataset(records, tokenizer, max_len: int, policy: str = "drop"):
    """Tokenize all records under an explicit truncation policy.

    Returns (examples, stats). Every dropped record is accounted for in
    stats.dropped_too_long — nothing is ever dropped silently.
    """
    if policy not in TRUNCATION_POLICIES:
        raise ValueError(f"unknown truncation policy {policy!r}; expected one of {TRUNCATION_POLICIES}")
    examples: list[dict] = []
    stats = PipelineStats(total=len(records))
    for rec in records:
        example = build_example(rec, tokenizer, max_len)
        if example is None:
            if policy == "error":
                raise TruncationError(
                    f"record {rec.id!r} exceeds max_len={max_len} tokens"
                )
            stats.dropped_too_long.append(rec.id)
            continue
        examples.append(example)
        stats.kept_token_lengths.append(len(example["input_ids"]))
    stats.kept = len(examples)
    return examples, stats
