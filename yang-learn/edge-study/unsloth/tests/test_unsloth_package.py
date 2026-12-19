#!/usr/bin/env python3
"""CPU-side tests for the edge-study Unsloth package.

Run with the edge-training venv (transformers + pytest, CPU-only):
    <venv>/bin/python -m pytest tests/test_unsloth_package.py -q

Covers: the frozen study data contract, the prepared dataset (counts,
masks, prompt-only inputs, zero truncation), the train script's dry-run
and its precise no-CUDA refusal, the output-classification protocol the
eval uses, and a base-model eval smoke run (4 dev cases, real model).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
STUDY = PKG.parent
EDGE_TRAINING = PKG.parent.parent / "edge-training"
sys.path.insert(0, str(EDGE_TRAINING))
sys.path.insert(0, str(PKG))

from common import classify_output, load_jsonl  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"
PREP = PKG / "data_prepared"


@pytest.fixture(scope="module")
def tokenizer():
    from transformers import AutoTokenizer

    return AutoTokenizer.from_pretrained(MODEL_ID)


@pytest.fixture(scope="module")
def prepared_train():
    return [json.loads(line) for line in (PREP / "train_prepared.jsonl").read_text().splitlines() if line]


@pytest.fixture(scope="module")
def prep_report():
    return json.loads((PREP / "PREP_REPORT.json").read_text())


# ---------------------------------------------------------------- data

def test_source_data_contract():
    train = load_jsonl(STUDY / "data" / "train.jsonl")
    dev = load_jsonl(STUDY / "data" / "dev.jsonl")
    assert len(train) == 768
    assert len(dev) == 192
    assert not ({r.id for r in train} & {r.id for r in dev})


def test_prep_report_all_checks_passed(prep_report):
    assert prep_report["all_checks_passed"] is True
    assert prep_report["checks"]["truncation_zero_at_max_len"] is True
    assert prep_report["counts"] == {"train": 768, "dev": 192}
    assert prep_report["full_token_lengths"]["max"] <= prep_report["max_len"]


def test_prepared_counts(prepared_train):
    assert len(prepared_train) == 768
    dev = [json.loads(line) for line in (PREP / "dev_prepared.jsonl").read_text().splitlines() if line]
    assert len(dev) == 192


def test_mask_correctness_sample(prepared_train, tokenizer):
    sample = prepared_train[:25] + prepared_train[::97]
    for row in sample:
        ids, labels = row["input_ids"], row["labels"]
        pl, cl = row["prompt_len"], row["completion_len"]
        assert len(ids) == pl + cl
        assert labels[:pl] == [-100] * pl
        assert labels[pl:] == ids[pl:]
        assert tokenizer.decode(ids[:pl]) == row["prompt_text"]
        assert tokenizer.decode(ids[pl:]) == row["completion_text"] + tokenizer.eos_token


def test_prompt_only_input(prepared_train):
    source = {r.id: r for r in load_jsonl(STUDY / "data" / "train.jsonl")}
    for row in prepared_train[::64]:
        rec = source[row["id"]]
        # input is exactly the chat template over the raw prompt, nothing else
        from transformers import AutoTokenizer

        tok = AutoTokenizer.from_pretrained(MODEL_ID)
        expected = tok.apply_chat_template(
            [{"role": "user", "content": rec.prompt}], tokenize=False, add_generation_prompt=True
        )
        assert row["prompt_text"] == expected
        assert row["id"] not in row["prompt_text"]
        assert row["completion_text"] not in row["prompt_text"]


def test_supervised_tokens_uniform(prepared_train):
    # '{"plan": n}' is 5 tokens for every n in 0..8, +1 EOS = 6 supervised
    assert {row["completion_len"] for row in prepared_train} == {6}


# ------------------------------------------------------------- training

def _run_train(*extra):
    return subprocess.run(
        [sys.executable, str(PKG / "train_unsloth.py"), *extra],
        capture_output=True, text=True, timeout=600,
    )


def test_train_dry_run():
    proc = _run_train("--dry-run")
    assert proc.returncode == 0, proc.stderr
    payload, _ = json.JSONDecoder().raw_decode(proc.stdout[proc.stdout.index("{"):])
    assert payload["mode"] == "dry-run"
    assert payload["dataset"]["records"] == 768
    assert payload["dataset"]["max_tokens_seen"] == 313
    assert payload["config"]["lora_r"] == 16
    assert payload["config"]["lora_alpha"] == 32
    assert payload["config"]["max_len"] == 320
    assert payload["config"]["effective_batch"] == 16
    assert payload["config"]["epochs"] == 1.0
    assert payload["config"]["seed"] == 1234


def test_train_refuses_without_cuda():
    import torch

    if torch.cuda.is_available():
        pytest.skip("CUDA is available here; the refusal path does not apply")
    proc = _run_train()
    assert proc.returncode == 2
    assert "BLOCKED:" in proc.stderr
    assert "Traceback" not in proc.stderr


@pytest.mark.parametrize("capability,bf16_supported,expected", [
    ((8, 0), False, {"precision": "bf16", "load_dtype": "bfloat16", "sft_bf16": True, "sft_fp16": False}),
    ((8, 6), False, {"precision": "bf16", "load_dtype": "bfloat16", "sft_bf16": True, "sft_fp16": False}),
    ((7, 5), False, {"precision": "fp16", "load_dtype": "float16", "sft_bf16": False, "sft_fp16": True}),
    ((7, 5), True, {"precision": "bf16", "load_dtype": "bfloat16", "sft_bf16": True, "sft_fp16": False}),
])
def test_select_precision(capability, bf16_supported, expected):
    import train_unsloth

    assert train_unsloth.select_precision(capability, bf16_supported) == expected


def test_select_precision_no_device():
    import train_unsloth

    assert train_unsloth.select_precision(None, True) is None
    assert train_unsloth.select_precision(None, False) is None


# ----------------------------------------------------------------- eval

@pytest.mark.parametrize("text,reason", [
    ('{"plan": 9}', "out_of_range"),
    ('{"plan": -1}', "out_of_range"),
    ('{"plan": 1.5}', "wrong_shape"),
    ('{"plan": "3"}', "wrong_shape"),
    ('{}', "wrong_shape"),
    ('{"plan": 3, "extra": 1}', "extra_keys"),
    ("the plan is 3", "unparseable"),
    ("", "unparseable"),
])
def test_output_classification(text, reason):
    parsed, got = classify_output(text)
    assert parsed is None and got == reason


def test_output_classification_valid():
    parsed, reason = classify_output('{"plan": 7}')
    assert parsed == {"plan": 7} and reason is None


# ------------------------------------------------- checkpoint resolution

def test_resolve_checkpoint_existing_local_dir(tmp_path):
    import eval_unsloth

    ckpt = tmp_path / "ckpt"
    ckpt.mkdir()
    kind, resolved = eval_unsloth.resolve_checkpoint(str(ckpt))
    assert kind == "local"
    assert resolved == str(ckpt)


def test_resolve_checkpoint_missing_local_path_is_blocked(tmp_path, monkeypatch):
    import eval_unsloth

    monkeypatch.chdir(tmp_path)
    (tmp_path / "runs").mkdir()
    with pytest.raises(SystemExit) as excinfo:
        eval_unsloth.resolve_checkpoint("runs/does-not-exist")
    # precise error naming the path; resolve_checkpoint performs no HF
    # lookup itself, so reaching SystemExit proves no silent repo call
    assert "BLOCKED" in str(excinfo.value)
    assert "runs/does-not-exist" in str(excinfo.value)


def test_resolve_checkpoint_repo_id():
    import eval_unsloth

    kind, resolved = eval_unsloth.resolve_checkpoint("HuggingFaceTB/SmolLM2-135M-Instruct")
    assert kind == "repo"
    assert resolved == "HuggingFaceTB/SmolLM2-135M-Instruct"


def test_eval_smoke_base_model(tmp_path):
    out = tmp_path / "eval-smoke.json"
    proc = subprocess.run(
        [sys.executable, str(PKG / "eval_unsloth.py"),
         "--checkpoint", MODEL_ID, "--limit", "4", "--out", str(out), "--tag", "smoke"],
        capture_output=True, text=True, timeout=900,
    )
    assert proc.returncode == 0, proc.stderr[-2000:]
    results = json.loads(out.read_text())
    assert results["n"] == 4
    assert results["exact_match"] <= 4
    assert sum(results["rejections"].values()) + results["contract_valid"] == 4
    assert len(results["predictions_digest"]) == 64
    for case in results["cases"]:
        assert len(case["generated_sha256"]) == 64
        assert set(case) >= {"id", "gold", "generated_text", "parsed",
                             "rejection_reason", "exact_match", "latency_s"}
