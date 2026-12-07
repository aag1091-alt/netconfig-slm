#!/usr/bin/env python3
"""Build the train-only typed-edit replay manifest (board #298/#310).

Selects existing rows from the frozen TRAIN split
(yang-learn/corpus/train.jsonl, family == "typed_edit") into the two
strata defined by PAIRED_TYPED_EDIT_DIAGNOSTIC.md:

  (a) positive edits whose completion uses the plain legacy target
      form -- an "edits" list where no target carries a "keys" map,
      and a "key" is present only where the gold carries one
      (including key-less add_entry rows);
  (b) negative cases whose completion carries the string error-code
      envelope ("error": "<code>"), covering both target_not_found
      and invalid_key gold classes.

Overlap audit (no holdout file is opened):
  - prompt sha256 of every selected row is checked against the
    candidate-v98 EXCLUSION_LEDGER prompt hashes; any ledger-listed
    train record is excluded from selection and recorded;
  - prompt sha256 is also checked against corpus/benchmark.jsonl and
    tinker-bench/bench214/benchmark.jsonl prompt hashes.

Dataset preparation only. No benchmark rows, paraphrases or direct
variants are created; no training is launched.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
YANG = os.path.dirname(HERE)
TRAIN = os.path.join(YANG, "corpus", "train.jsonl")
LEDGER = os.path.join(YANG, "tinker-candidate-v98", "EXCLUSION_LEDGER.json")
BENCH_FILES = [
    os.path.join(YANG, "corpus", "benchmark.jsonl"),
    os.path.join(YANG, "tinker-bench", "bench214", "benchmark.jsonl"),
]
OUT = os.path.join(HERE, "REPLAY_MANIFEST.json")


def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def prompt_hash(row):
    return hashlib.sha256(row["prompt"].encode()).hexdigest()


def main():
    ledger = json.load(open(LEDGER))
    ledger_by_id = {r["train_record_id"]: r for r in ledger["removed"]}
    ledger_hashes = {r["prompt_sha256"] for r in ledger["removed"]}

    bench_hashes = {}
    for path in BENCH_FILES:
        rel = os.path.relpath(path, YANG)
        bench_hashes[rel] = {prompt_hash(r) for r in load_jsonl(path)}

    rows = [r for r in load_jsonl(TRAIN) if r.get("family") == "typed_edit"]
    strata = {
        "positive_plain_legacy": [],
        "negative_string_error": [],
    }
    excluded = []
    unclassified = []
    for row in rows:
        completion = json.loads(row["completion"])
        h = prompt_hash(row)
        entry = {"id": row["id"], "prompt_sha256": h}
        if "error" in completion:
            err = completion["error"]
            if not isinstance(err, str):
                unclassified.append({**entry, "reason": "non-string error envelope"})
                continue
            entry["error_code"] = err
            target = strata["negative_string_error"]
        elif "edits" in completion:
            edits = completion["edits"]
            if any("keys" in e.get("target", {}) or "keys" in e for e in edits):
                unclassified.append({**entry, "reason": "positive edit carries a keys map"})
                continue
            key_flags = ["key" in e.get("target", {}) for e in edits]
            entry["key_form"] = (
                "with_key" if all(key_flags)
                else "keyless" if not any(key_flags)
                else "mixed"
            )
            entry["ops"] = sorted({e.get("op") for e in edits})
            target = strata["positive_plain_legacy"]
        else:
            unclassified.append({**entry, "reason": "completion has neither edits nor error"})
            continue
        if row["id"] in ledger_by_id or h in ledger_hashes:
            led = ledger_by_id.get(row["id"], {})
            excluded.append({
                **entry,
                "reason": "listed in candidate-v98 EXCLUSION_LEDGER",
                "collided_with": led.get("collided_with"),
            })
            continue
        target.append(entry)

    audit = {
        "exclusion_ledger": {
            "file": "yang-learn/tinker-candidate-v98/EXCLUSION_LEDGER.json",
            "hashes_checked": len(ledger_hashes),
            "selected_rows_matching": 0,
            "train_rows_excluded": [e["id"] for e in excluded],
        },
        "benchmark_prompt_overlap": {
            rel: {
                "prompts_checked": len(hashes),
                "selected_rows_matching": sum(
                    1 for s in strata.values() for e in s
                    if e["prompt_sha256"] in hashes
                ),
            }
            for rel, hashes in bench_hashes.items()
        },
        "holdouts_opened": False,
        "note": "Sealed endpoint holdouts were not opened. Overlap was "
                "checked against existing exclusion hashes and frozen "
                "benchmark prompt hashes only.",
    }

    pos = strata["positive_plain_legacy"]
    neg = strata["negative_string_error"]
    manifest = {
        "artifact": "train-only typed-edit replay manifest",
        "authority": "Muse Board #298 (strata), #309 (diagnostic status), "
                     "#310 (Codex: build and commit the manifest)",
        "created": "2026-12-07",
        "source": {
            "file": "yang-learn/corpus/train.jsonl",
            "split": "train (frozen)",
            "family": "typed_edit",
            "rows_scanned": len(rows),
        },
        "strata_definitions": {
            "positive_plain_legacy": "Positive edits in the plain legacy "
                "target form: no 'keys' map on any target; 'key' present "
                "only where the gold carries one, including key-less "
                "add_entry rows.",
            "negative_string_error": "Negative cases with the string "
                "error-code envelope, covering target_not_found and "
                "invalid_key gold classes.",
        },
        "counts": {
            "positive_plain_legacy": {
                "total": len(pos),
                "with_key": sum(1 for e in pos if e["key_form"] == "with_key"),
                "keyless_add_entry": sum(1 for e in pos if e["key_form"] == "keyless"),
            },
            "negative_string_error": {
                "total": len(neg),
                "target_not_found": sum(1 for e in neg if e["error_code"] == "target_not_found"),
                "invalid_key": sum(1 for e in neg if e["error_code"] == "invalid_key"),
            },
            "selected_total": len(pos) + len(neg),
            "excluded_total": len(excluded),
            "unclassified_total": len(unclassified),
        },
        "strata": strata,
        "excluded": excluded,
        "unclassified": unclassified,
        "overlap_audit": audit,
        "guardrails": {
            "train_only": True,
            "benchmark_rows_used": False,
            "paraphrases_or_variants_created": False,
            "holdouts_opened": False,
            "training_launched": False,
            "note": "Dataset preparation only. Any replay training run "
                    "remains held for Avinash's direct word (board #299).",
        },
    }
    with open(OUT, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=False)
        f.write("\n")
    print(json.dumps(manifest["counts"], indent=1))
    print("excluded:", [e["id"] for e in excluded])
    print("unclassified:", [e["id"] for e in unclassified])
    print("audit:", json.dumps(audit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
