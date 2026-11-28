#!/usr/bin/env python3
"""Independent verifier for v4 IV batches (parts_v4/iv_ip.jsonl,
iv_route.jsonl).

Fresh checker code: re-validates every stored instance with yangson
directly (not via gen_corpus.run_validator), and re-checks verdict vs
intended label, rejection class, expected-node citation, completion
wording, prompt uniqueness against all earlier corpus files, and the
plan's reservations. Usage: verify_v4_iv.py [part ...]
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
REJECTION4 = {"RawTypeError", "YangTypeError", "SchemaError",
              "SemanticError"}
MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
           "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE")
NO_TRAIN_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet",
                  "TwentyFiveGigE", "HundredGigE"}


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def yangson_verdicts(files):
    from yangson import DataModel
    dm = DataModel.from_file(str(LIBRARY), [str(BUNDLE)])
    out = {}
    for fn in files:
        raw = Path(fn).read_text()
        try:
            inst = dm.from_raw(json.loads(raw))
            inst.validate()
            out[fn] = ("valid", "")
        except Exception as e:  # yangson rejection classes vary
            out[fn] = ("invalid", f"{type(e).__name__}: {e}")
    return out


def main() -> int:
    parts = sys.argv[1:] or ["iv_ip", "iv_route"]
    records = []
    for name in parts:
        records += load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl")
    errors = []
    files = [CORPUS / r["fact"]["instance_file"] for r in records]
    verdicts = yangson_verdicts([str(f) for f in files])

    prior_prompts = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "held_out_v3", "holdout_v4"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            prior_prompts.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            prior_prompts.add(r["prompt"])
    for name in ("pm",):
        for r in load_jsonl(CORPUS / "parts_v4" / f"{name}.jsonl"):
            prior_prompts.add(r["prompt"])

    seen = set()
    for r in records:
        rid = r["id"]
        if r["prompt"] in seen:
            errors.append(f"{rid}: duplicate prompt within v4 IV")
        if r["prompt"] in prior_prompts:
            errors.append(f"{rid}: prompt collides with prior corpus")
        seen.add(r["prompt"])
        fn = str(CORPUS / r["fact"]["instance_file"])
        verdict, detail = verdicts[fn]
        intended = r["fact"]["intended_verdict"]
        if verdict != intended:
            errors.append(f"{rid}: yangson {verdict} != intended "
                          f"{intended} ({detail[:120]})")
            continue
        if intended == "invalid":
            cls = detail.split(":")[0]
            if cls not in REJECTION4:
                errors.append(f"{rid}: rejection class {cls}")
            if r["fact"]["expected_node"] not in detail:
                errors.append(f"{rid}: expected node "
                              f"{r['fact']['expected_node']} not in "
                              f"detail {detail[:160]}")
            want = f"Invalid — {r['fact']['violated_rule']}."
            if r["completion"] != want:
                errors.append(f"{rid}: completion mismatch")
        else:
            if r["completion"] != "Valid.":
                errors.append(f"{rid}: valid completion mismatch")
        blob = r["prompt"] + r["completion"]
        for marker in MARKERS:
            if marker in blob:
                errors.append(f"{rid}: reserved marker {marker}")
        for lst in NO_TRAIN_LISTS:
            if f'"interface": {{"{lst}"' in r["prompt"] or \
                    f"/{lst}/" in r["fact"]["path"]:
                errors.append(f"{rid}: reserved list {lst}")
        # prompt embeds exactly the stored instance, pretty-printed
        inst = json.loads(Path(fn).read_text())
        if json.dumps(inst, indent=1) not in r["prompt"]:
            errors.append(f"{rid}: prompt does not embed the stored "
                          f"instance verbatim")
    print(f"checked {len(records)} IV records; {len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
