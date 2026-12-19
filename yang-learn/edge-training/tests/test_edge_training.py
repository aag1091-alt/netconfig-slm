"""Tests for the edge-training harness (offline VLAN study contract).

Runnable two ways:
  pytest tests/test_edge_training.py
  python tests/test_edge_training.py     (plain runner, no pytest needed)

The masking/truncation tests use a deterministic stub tokenizer so they
run anywhere with no downloads. One optional test at the bottom uses the
real SmolLM2 tokenizer and is skipped when it cannot be downloaded.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from common import (  # noqa: E402
    DataFormatError,
    Record,
    ScoredCase,
    classify_output,
    load_jsonl,
    score_generation,
    serialize_target,
    summarize,
    validate_plan_target,
    validate_record,
)
from data_pipeline import (  # noqa: E402
    IGNORE_INDEX,
    TruncationError,
    build_dataset,
    render_model_input,
)


class StubTokenizer:
    """Word-level stub: each whitespace-separated word is one token.

    ids are assigned deterministically (crc32 of the word), so 'encode'
    is stable across runs and processes.
    """

    eos_token_id = 0
    bos_token_id = None
    add_bos = False

    def encode(self, text: str) -> list[int]:
        import zlib

        return [2 + (zlib.crc32(word.encode("utf-8")) % 50000) for word in text.split()]


# ------------------------------------------------- record schema (contract)

def test_validate_record_ok_all_plan_values():
    for n in range(0, 9):
        rec = validate_record({"id": f"a{n}", "prompt": "do x", "target": {"plan": n}})
        assert rec.plan == n


def test_validate_record_rejects_missing_field():
    for bad in ({"prompt": "p", "target": {"plan": 1}},
                {"id": "a", "target": {"plan": 1}},
                {"id": "a", "prompt": "p"}):
        try:
            validate_record(bad)
        except DataFormatError:
            continue
        raise AssertionError(f"accepted bad record: {bad}")


def test_validate_plan_target_rejects_bad_values():
    bad_targets = [
        {"plan": 9},          # out of range (high)
        {"plan": -1},         # out of range (low)
        {"plan": 1.5},        # float
        {"plan": 3.0},        # integral float is still not an int
        {"plan": "3"},        # string
        {"plan": True},       # bool is not an acceptable int
        {"plan": None},
        {},                   # missing key
        {"plan": 3, "extra": 1},  # extra key
        {"plans": 3},         # wrong key
        "plan=3",             # not an object
        [3],                  # not an object
        3,                    # not an object
    ]
    for bad in bad_targets:
        try:
            validate_plan_target(bad)
        except DataFormatError:
            continue
        raise AssertionError(f"accepted bad target: {bad!r}")


def test_validate_record_rejects_empty_prompt_and_id():
    for bad in ({"id": "", "prompt": "p", "target": {"plan": 1}},
                {"id": "a", "prompt": "", "target": {"plan": 1}},
                {"id": "a", "prompt": 5, "target": {"plan": 1}}):
        try:
            validate_record(bad)
        except DataFormatError:
            continue
        raise AssertionError(f"accepted bad record: {bad}")


def test_load_jsonl_toy_files_and_plan_coverage():
    train = load_jsonl(ROOT / "data" / "toy_train.jsonl")
    dev = load_jsonl(ROOT / "data" / "toy_dev.jsonl")
    assert len(train) == 10 and len(dev) == 5
    # train covers every plan value 0..8; dev includes 0 and 8
    assert {r.plan for r in train} == set(range(0, 9))
    assert {0, 8} <= {r.plan for r in dev}


def test_load_jsonl_rejects_duplicate_ids():
    import tempfile

    path = Path(tempfile.mkdtemp()) / "dup.jsonl"
    path.write_text(
        '{"id": "x", "prompt": "p", "target": {"plan": 1}}\n'
        '{"id": "x", "prompt": "q", "target": {"plan": 2}}\n',
        encoding="utf-8",
    )
    try:
        load_jsonl(path)
    except DataFormatError:
        return
    raise AssertionError("duplicate ids accepted")


# ---------------------------------------------------------- serialization

def test_serialize_target_deterministic():
    assert serialize_target({"plan": 3}) == '{"plan":3}'
    assert serialize_target({"plan": 0}) == '{"plan":0}'
    assert serialize_target({"plan": 8}) == '{"plan":8}'


def test_serialize_target_rejects_off_contract():
    for bad in ({"plan": 9}, {"plan": "3"}, {"plan": 3, "x": 1}, {"k": "v"}, [1]):
        try:
            serialize_target(bad)
        except DataFormatError:
            continue
        raise AssertionError(f"serialize_target accepted: {bad!r}")


# ------------------------------------------- model input contains no gold

def test_rendered_input_is_prompt_only():
    for path in ("toy_train.jsonl", "toy_dev.jsonl"):
        for rec in load_jsonl(ROOT / "data" / path):
            rendered = render_model_input(rec)
            assert rendered == rec.prompt
            assert rec.id not in rendered, f"id leaked into input for {rec.id}"
            assert '"plan"' not in rendered, f"target key leaked into input for {rec.id}"
            assert serialize_target(rec.target) not in rendered


# --------------------------------------------------------------- masking

def test_masking_prompt_masked_target_supervised():
    tok = StubTokenizer()
    rec = Record(id="m1", prompt="alpha beta gamma", target={"plan": 3})
    examples, stats = build_dataset([rec], tok, max_len=1024, policy="drop")
    assert stats.kept == 1
    ex = examples[0]
    prompt_len = len(tok.encode(rec.prompt))
    target_ids = tok.encode(serialize_target(rec.target))
    assert ex["input_ids"][:prompt_len] == tok.encode(rec.prompt)
    assert ex["labels"][:prompt_len] == [IGNORE_INDEX] * prompt_len
    assert ex["labels"][prompt_len:] == target_ids + [tok.eos_token_id]
    assert ex["input_ids"][prompt_len:] == target_ids + [tok.eos_token_id]
    assert all(x != IGNORE_INDEX for x in ex["labels"][prompt_len:])


# ------------------------------------------------------------ truncation

def test_truncation_drop_is_counted():
    tok = StubTokenizer()
    short = Record(id="short", prompt="one two", target={"plan": 1})
    long = Record(id="too-long", prompt=" ".join(["word"] * 200), target={"plan": 1})
    examples, stats = build_dataset([short, long], tok, max_len=16, policy="drop")
    assert stats.total == 2 and stats.kept == 1
    assert stats.dropped_too_long == ["too-long"]
    assert examples[0]["id"] == "short"
    d = stats.to_dict()
    assert d["dropped_count"] == 1 and d["kept"] == 1


def test_truncation_error_policy_raises():
    tok = StubTokenizer()
    long = Record(id="too-long", prompt=" ".join(["word"] * 200), target={"plan": 1})
    try:
        build_dataset([long], tok, max_len=16, policy="error")
    except TruncationError:
        return
    raise AssertionError("error policy did not raise")


def test_truncation_unknown_policy_rejected():
    try:
        build_dataset([], StubTokenizer(), max_len=16, policy="shred")
    except ValueError:
        return
    raise AssertionError("unknown policy accepted")


# -------------------------------------------- output validation (contract)

def test_classify_output_rejections():
    cases = [
        ('{"plan": 9}', "out_of_range"),
        ('{"plan": -1}', "out_of_range"),
        ('{"plan": 1.5}', "wrong_shape"),
        ('{"plan": "3"}', "wrong_shape"),
        ('{"plan": true}', "wrong_shape"),
        ('{}', "wrong_shape"),
        ('{"plan": 3, "extra": 1}', "extra_keys"),
        ('The plan is 3.', "unparseable"),
        ('', "unparseable"),
        ('   ', "unparseable"),
        ('[3]', "wrong_shape"),
    ]
    for text, expected_reason in cases:
        parsed, reason = classify_output(text)
        assert parsed is None and reason == expected_reason, (
            f"{text!r}: got ({parsed}, {reason}), expected reason {expected_reason}"
        )


def test_classify_output_accepts_valid():
    for n in (0, 1, 5, 8):
        parsed, reason = classify_output('{"plan": %d}' % n)
        assert reason is None and parsed == {"plan": n}
    # whitespace / key spacing variants of the same JSON are fine
    parsed, reason = classify_output('  { "plan" : 3 } ')
    assert reason is None and parsed == {"plan": 3}


def test_score_generation():
    target = {"plan": 3}
    parsed, reason, exact = score_generation('{"plan": 3}', target)
    assert reason is None and exact and parsed == target
    parsed, reason, exact = score_generation('{"plan": 4}', target)
    assert reason is None and not exact  # valid plan, wrong value
    _, reason, exact = score_generation('{"plan": 9}', target)
    assert reason == "out_of_range" and not exact


def test_eval_results_schema_and_rejection_counts():
    cases = [
        ScoredCase(id="c1", latency_s=1.0, peak_rss_mb=500.0,
                   generated_text='{"plan": 3}', parsed={"plan": 3},
                   contract_valid=True, rejection_reason=None, exact_match=True),
        ScoredCase(id="c2", latency_s=3.0, peak_rss_mb=640.0,
                   generated_text='{"plan": 9}', parsed=None,
                   contract_valid=False, rejection_reason="out_of_range",
                   exact_match=False),
        ScoredCase(id="c3", latency_s=2.0, peak_rss_mb=600.0,
                   generated_text="hello", parsed=None,
                   contract_valid=False, rejection_reason="unparseable",
                   exact_match=False),
    ]
    d = summarize(cases).to_dict()
    for key in ("n", "contract_valid", "exact_match", "contract_valid_rate",
                "exact_match_rate", "rejections", "mean_latency_s",
                "p50_latency_s", "p95_latency_s", "peak_rss_mb", "cases"):
        assert key in d, f"missing key {key}"
    assert d["n"] == 3 and d["contract_valid"] == 1 and d["exact_match"] == 1
    assert d["rejections"]["out_of_range"] == 1
    assert d["rejections"]["unparseable"] == 1
    assert d["rejections"]["wrong_shape"] == 0
    assert d["rejections"]["extra_keys"] == 0
    assert d["mean_latency_s"] == 2.0 and d["peak_rss_mb"] == 640.0
    json.dumps(d)  # must be JSON-serializable as-is


# ------------------------------------------------- optional: real tokenizer

def test_real_smollm2_tokenizer_masking():
    try:
        from data_pipeline import load_hf_tokenizer

        tok = load_hf_tokenizer("HuggingFaceTB/SmolLM2-135M-Instruct")
    except Exception as exc:  # offline / not downloaded -> skip, don't fail
        print(f"SKIP real-tokenizer test: {exc}")
        return
    rec = Record(id="rt", prompt="Change the data VLAN to 30.", target={"plan": 1})
    examples, stats = build_dataset([rec], tok, max_len=1024, policy="drop")
    assert stats.kept == 1
    ex = examples[0]
    assert ex["labels"][: ex["prompt_len"]] == [IGNORE_INDEX] * ex["prompt_len"]
    assert ex["labels"][ex["prompt_len"]:] == ex["input_ids"][ex["prompt_len"]:]


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS {name}")
        except Exception as exc:  # noqa: BLE001
            failures += 1
            print(f"FAIL {name}: {type(exc).__name__}: {exc}")
    print(f"\n{len(tests) - failures}/{len(tests)} passed")
    raise SystemExit(1 if failures else 0)
