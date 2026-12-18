"""Independent spot-audit of the reference packet (Muse's own code).

Checks, without importing or reusing the packet's verify.py:
- examples.jsonl structure: row count, unique starting trees, outcome split
  vs results.json claims.
- yangson validity (scoped library, unmodified) of a sample of expected
  states and of every deliberately-wrong negative control.

Run with the repo .venv python (has yangson):
  <repo>/.venv/bin/python audit_spot_check.py
"""
import json
from collections import Counter
from pathlib import Path

from yangson.datamodel import DataModel

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]  # netconfig-slm/
LIB = REPO / "yang-learn/scoped-library.json"
BUNDLE = REPO.parent / "bundles/xe-2621"
REF = HERE / "reference"


def ser(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"))


def main():
    rows = [json.loads(l) for l in open(REF / "examples.jsonl")]
    results = json.load(open(REF / "results.json"))
    nc = json.load(open(REF / "negative-controls.json"))

    out = {}
    out["rows"] = len(rows)
    out["unique_starting_trees"] = len({ser(r["input"]["current_interfaces"]) for r in rows})
    out["unique_full_inputs"] = len({ser(r["input"]) for r in rows})
    out["decisions"] = dict(Counter(r["target"]["decision"] for r in rows))
    out["results_json_decisions"] = results["decisions"]
    out["split_matches_results_json"] = out["decisions"] == results["decisions"]
    goals = Counter()
    perms = Counter()
    for r in rows:
        si = r["input"]["site_instructions"]
        goals["237" if "voice VLAN 237" in si else "137" if "voice VLAN 137" in si else "?"] += 1
        perms["may-replace" if si.startswith("Use data") and "You may replace" in si else "ask-first" if "Ask before replacing" in si else "?"] += 1
    out["goal_counts_from_recipe_text"] = dict(goals)
    out["permission_counts_from_recipe_text"] = dict(perms)
    out["negative_controls"] = {k: True for k in nc["wrong"]}
    out["negative_control_count"] = len(nc["wrong"])

    model = DataModel.from_file(str(LIB), mod_path=[str(BUNDLE)])

    def valid(raw):
        try:
            model.from_raw(raw).validate()
            return True
        except Exception:
            return False

    # Sample: first 8 expected states + the base example's expected state.
    sample = rows[::12][:8]
    ok = sum(valid(r["expected_interfaces"]) for r in sample)
    out["yangson_expected_sample"] = f"{ok}/{len(sample)} valid"
    # Negative controls: the claim is all 3 PASS yangson despite being wrong.
    nc_valid = {k: valid(v) for k, v in nc["wrong"].items()}
    out["yangson_negative_controls_valid"] = nc_valid
    good = nc["example"]["expected_interfaces"]
    out["yangson_control_example_expected_valid"] = valid(good)
    out["negative_controls_differ_from_expected"] = all(ser(v) != ser(good) for v in nc["wrong"].values())
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
