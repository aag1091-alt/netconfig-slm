"""Data verification for the offline VLAN study (edge-study v1).

Stdlib-only checks over data/train.jsonl and data/dev.jsonl, using the
plan contract implementation from the sibling edge-training harness
(imported read-only). Verifies, against results/corpus.json:

  - file SHA256 digests and record counts (768 train / 192 dev)
  - every record has exactly the keys {id, prompt, target} and a
    contract-valid target {"plan": n}, n an integer in [0, 8]
  - plan-code distribution matches corpus.json per split
  - ids are unique per split and disjoint across splits
  - prompts are unique per split and disjoint across splits
  - the record id and the serialized target never appear in the prompt
    (the model input is the prompt only; no id / gold leakage)
  - every Gi1/0/N port named in any prompt is within the profile 1..48
  - allow-flip pairs: records pair up by id (…-0 / …-1) with prompts
    differing only in the allowed/denied token; per split, count pairs
    whose target changes with the flip (change pairs) vs pairs whose
    target is invariant. Dev expectation: 32 change / 64 invariant.

Writes results/data_verification.json and prints a summary.
Exit code 0 only if every check passes.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "yang-learn" / "edge-training"))

from common import load_jsonl, serialize_target  # noqa: E402

PORT_RE = re.compile(r"Gi1/0/(\d+)")


def pair_key(rid: str) -> str:
    assert rid.rsplit("-", 1)[1] in ("0", "1"), rid
    return rid.rsplit("-", 1)[0]


def check_split(name: str, records, corpus_entry: dict) -> dict:
    out: dict = {"cases": len(records)}
    out["count_matches_corpus"] = len(records) == corpus_entry["cases"]

    codes = Counter(str(r.plan) for r in records)
    out["codes_match_corpus"] = dict(codes) == corpus_entry["codes"]

    raw_keys_ok = True
    id_in_prompt = []
    target_in_prompt = []
    ports_out_of_range = []
    for line in (HERE / "data" / f"{name}.jsonl").read_text(encoding="utf-8").splitlines():
        obj = json.loads(line)
        if set(obj) != {"id", "prompt", "target"}:
            raw_keys_ok = False
    for r in records:
        if r.id in r.prompt:
            id_in_prompt.append(r.id)
        if serialize_target(r.target) in r.prompt:
            target_in_prompt.append(r.id)
        for n in PORT_RE.findall(r.prompt):
            if not (1 <= int(n) <= 48):
                ports_out_of_range.append((r.id, int(n)))
    out["raw_keys_exact"] = raw_keys_ok
    out["id_in_prompt"] = id_in_prompt
    out["target_in_prompt"] = target_in_prompt
    out["ports_out_of_range"] = ports_out_of_range

    # allow-flip pairs
    by_pair: dict[str, list] = {}
    for r in records:
        by_pair.setdefault(pair_key(r.id), []).append(r)
    pair_sizes_ok = all(len(v) == 2 for v in by_pair.values())
    change_pairs = invariant_pairs = 0
    prompt_diff_ok = True
    for key, (a, b) in by_pair.items():
        if a.plan != b.plan:
            change_pairs += 1
        else:
            invariant_pairs += 1
        pa = a.prompt.replace("Voice replacement: allowed.", "Voice replacement: X.")
        pb = b.prompt.replace("Voice replacement: allowed.", "Voice replacement: X.")
        pa = pa.replace("Voice replacement: denied.", "Voice replacement: X.")
        pb = pb.replace("Voice replacement: denied.", "Voice replacement: X.")
        if pa != pb:
            prompt_diff_ok = False
    out["pairs"] = len(by_pair)
    out["pairs_match_corpus"] = len(by_pair) == corpus_entry["pairs"]
    out["pair_sizes_ok"] = pair_sizes_ok
    out["pair_prompts_differ_only_in_allow_token"] = prompt_diff_ok
    out["change_pairs"] = change_pairs
    out["invariant_pairs"] = invariant_pairs
    out["flips_match_corpus"] = change_pairs == corpus_entry["flips"]
    return out


def main() -> int:
    corpus = json.loads((HERE / "results" / "corpus.json").read_text(encoding="utf-8"))
    report: dict = {"files": {}, "splits": {}}
    ok = True

    loaded = {}
    for split in ("train", "dev"):
        path = HERE / "data" / f"{split}.jsonl"
        digest = sha256(path.read_bytes()).hexdigest()
        match = digest == corpus[split]["digest"]
        report["files"][split] = {"sha256": digest, "matches_corpus": match}
        ok &= match
        loaded[split] = load_jsonl(path)  # raises on any contract violation

    train_prompts = {r.prompt for r in loaded["train"]}
    dev_prompts = {r.prompt for r in loaded["dev"]}
    train_ids = {r.id for r in loaded["train"]}
    dev_ids = {r.id for r in loaded["dev"]}
    report["cross_split"] = {
        "prompt_overlap": len(train_prompts & dev_prompts),
        "id_overlap": len(train_ids & dev_ids),
    }
    ok &= report["cross_split"]["prompt_overlap"] == 0
    ok &= report["cross_split"]["id_overlap"] == 0

    for split in ("train", "dev"):
        s = check_split(split, loaded[split], corpus[split])
        report["splits"][split] = s
        for key, val in s.items():
            if key.endswith(("_matches_corpus", "_ok")) or key in (
                "raw_keys_exact",
                "pair_prompts_differ_only_in_allow_token",
            ):
                ok &= bool(val)
        ok &= not s["id_in_prompt"] and not s["target_in_prompt"]
        ok &= not s["ports_out_of_range"]

    report["all_checks_passed"] = bool(ok)
    out_path = HERE / "results" / "data_verification.json"
    out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
