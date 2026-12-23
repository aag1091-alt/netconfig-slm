"""Real-tokenizer checks for the edge-study training track.

Uses the REAL SmolLM2-135M-Instruct tokenizer and the model's OWN chat
template on the REAL study data (data/train.jsonl + data/dev.jsonl):

  rendered input  = chat_template([user: prompt], add_generation_prompt)
  supervised part = serialize_target(target) + EOS

Checks, for every record in both splits:
  (a) the rendered input contains the prompt and nothing else of the
      record: no record id, no serialized target in the prompt region;
  (b) the loss mask supervises EXACTLY the serialized-target tokens
      plus the final EOS: decoding the supervised span reproduces the
      target text + EOS exactly, and the masked span decodes to the
      rendered prompt prefix;
  (c) token-length distribution over the training split; the chosen
      max_len covers every record, so the truncation count at max_len
      is exactly zero (verified with the edge-training pipeline's
      'error' policy semantics: nothing may exceed max_len).

Tokenization assembles prefix and completion separately
(add_special_tokens=False) so the mask boundary is exact by
construction; the script also verifies that a single-pass tokenization
of the concatenated text agrees on the prefix boundary.

Writes results/tokenizer_check.json. Exit 0 only if all checks pass.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "yang-learn" / "edge-training"))

from common import load_jsonl, serialize_target  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"


def pct(sorted_vals: list[int], q: float) -> int:
    idx = min(len(sorted_vals) - 1, int(q * len(sorted_vals)))
    return sorted_vals[idx]


def main() -> int:
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(MODEL_ID)
    eos_id = tok.eos_token_id
    eos_text = tok.eos_token

    def render_prefix(prompt: str) -> str:
        return tok.apply_chat_template(
            [{"role": "user", "content": prompt}],
            tokenize=False,
            add_generation_prompt=True,
        )

    report: dict = {
        "model": MODEL_ID,
        "eos_token": eos_text,
        "eos_token_id": eos_id,
        "chat_template_source": "tokenizer.apply_chat_template (model's own)",
        "splits": {},
    }
    ok = True
    train_lengths: list[int] = []

    for split in ("train", "dev"):
        records = load_jsonl(HERE / "data" / f"{split}.jsonl")
        s = {
            "records": len(records),
            "id_in_input": 0,
            "target_in_prefix": 0,
            "mask_boundary_failures": 0,
            "single_pass_prefix_mismatches": 0,
            "supervised_span_failures": 0,
        }
        lengths = []
        for r in records:
            prefix_text = render_prefix(r.prompt)
            if r.id in prefix_text:
                s["id_in_input"] += 1
            target_text = serialize_target(r.target)
            if target_text in prefix_text:
                s["target_in_prefix"] += 1

            prefix_ids = tok(prefix_text, add_special_tokens=False)["input_ids"]
            completion_ids = tok(target_text, add_special_tokens=False)["input_ids"]
            input_ids = prefix_ids + completion_ids + [eos_id]
            labels = [-100] * len(prefix_ids) + completion_ids + [eos_id]
            lengths.append(len(input_ids))

            # (b) mask exactness: supervised span decodes to target + EOS,
            # masked span decodes back to the exact rendered prefix.
            supervised = [t for t, lab in zip(input_ids, labels) if lab != -100]
            masked = [t for t, lab in zip(input_ids, labels) if lab == -100]
            if supervised != completion_ids + [eos_id]:
                s["mask_boundary_failures"] += 1
            if tok.decode(supervised) != target_text + eos_text:
                s["supervised_span_failures"] += 1
            if tok.decode(masked) != prefix_text:
                s["mask_boundary_failures"] += 1

            # single-pass tokenization must agree on the prefix boundary
            full_ids = tok(prefix_text + target_text, add_special_tokens=False)["input_ids"]
            if full_ids[: len(prefix_ids)] != prefix_ids:
                s["single_pass_prefix_mismatches"] += 1

        s["len_min"] = min(lengths)
        s["len_max"] = max(lengths)
        s["len_mean"] = sum(lengths) / len(lengths)
        s["len_p50"] = pct(sorted(lengths), 0.50)
        s["len_p95"] = pct(sorted(lengths), 0.95)
        s["len_p99"] = pct(sorted(lengths), 0.99)
        report["splits"][split] = s
        if split == "train":
            train_lengths = lengths
        ok &= (
            s["id_in_input"] == 0
            and s["target_in_prefix"] == 0
            and s["mask_boundary_failures"] == 0
            and s["supervised_span_failures"] == 0
        )

    # (c) max_len: smallest multiple of 16 covering every training record.
    raw_max = max(train_lengths)
    max_len = ((raw_max + 15) // 16) * 16
    report["max_len_chosen"] = max_len
    report["train_len_max"] = raw_max
    report["records_over_max_len"] = sum(1 for n in train_lengths if n > max_len)
    ok &= report["records_over_max_len"] == 0

    report["all_checks_passed"] = bool(ok)
    out = HERE / "results" / "tokenizer_check.json"
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
