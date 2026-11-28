#!/usr/bin/env python3
"""Independent verifier for holdout-v4 (corpus/holdout_v4.jsonl).

Fresh checks:
- ZERO prompt overlap with every v1/v2/v3 corpus file, every v4
  train/dev part, holdout-v3 and the v1 benchmark; internal
  uniqueness.
- PM facts re-derived from pyang (wide load) and compared; PM
  paths must sit at the reserved FiveGigabitEthernet /
  TwoGigabitEthernet lists.
- IV instances re-validated with raw yangson (verdict, rejection
  class, expected node).
- SR/TE edits re-applied with the independent applier from
  verify_v4_srte; SR completions compared to after-states.
- RS P21/P22 verdicts re-evaluated with predicates written here.
- PV CLI re-parsed with the independent parser from verify_v4_pv
  and compared to the stored instances (instances yangson-checked).
- Train-side separation: no holdout-reserved marker may appear in
  any v4 train/dev part (checked here from the holdout side).
"""
import ipaddress
import json
import re
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import generate_coverage as GC
from schema_tools import leaf_facts, schema_path, DATA_KWS
from verify_v4_srte import apply_edits
from verify_v4_pv import parse_cli

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
REJECTION4 = {"RawTypeError", "YangTypeError", "SchemaError",
              "SemanticError"}
HO_MARKERS = ("198.51.100.", "203.0.113.", "2001:db8", "HO-VRF",
              "holdout-topo", "HOLDOUT-ACL", "EVAL-EDGE", "65100")


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v4.jsonl")
    errors = []

    others = set()
    for fn in ("train", "dev", "test", "benchmark",
               "train_v2_additions", "dev_v2_additions",
               "train_v3_additions", "dev_v3_additions",
               "train_v3_combined", "held_out_v3"):
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            others.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            others.add(r["prompt"])
    parts = {}
    for p in sorted((CORPUS / "parts_v4").glob("*.jsonl")):
        parts[p.stem] = load_jsonl(p)
        for r in parts[p.stem]:
            others.add(r["prompt"])
    seen = set()
    for r in records:
        if r["prompt"] in others:
            errors.append(f"{r['id']}: prompt overlaps train/dev/"
                          f"holdout-v3/bench")
        if r["prompt"] in seen:
            errors.append(f"{r['id']}: internal duplicate prompt")
        seen.add(r["prompt"])
        if r.get("split") != "held_out_v4":
            errors.append(f"{r['id']}: split != held_out_v4")

    # train parts must not contain holdout-reserved markers
    for name, recs in parts.items():
        for r in recs:
            blob = r["prompt"] + r["completion"]
            for marker in HO_MARKERS:
                if marker in blob:
                    errors.append(f"train part {name} {r['id']}: "
                                  f"reserved marker {marker}")

    # PM: fresh pyang facts
    pm = [r for r in records if r["family"] == "path_meaning"]
    if pm:
        ctx, _i, errs = GC.load_schema(BUNDLE)
        assert not errs
        mod = ctx.get_module("Cisco-IOS-XE-native")
        fresh = {}

        def walk(stmt):
            for ch in getattr(stmt, "i_children", []) or []:
                if ch.keyword not in DATA_KWS:
                    continue
                if ch.keyword in ("leaf", "leaf-list"):
                    fresh[schema_path(ch)] = leaf_facts(ch)
                walk(ch)

        for top in getattr(mod, "i_children", []) or []:
            if top.keyword in DATA_KWS:
                walk(top)
        for r in pm:
            p = r["fact"]["path"]
            if not re.search(r"/interface/(FiveGigabitEthernet|"
                             r"TwoGigabitEthernet)/", p):
                errors.append(f"{r['id']}: PM path not at a "
                              f"reserved list: {p}")
            src = fresh.get(p)
            if src is None or src["type"] != r["fact"]["type"] \
                    or src["default"] != r["fact"]["default"]:
                errors.append(f"{r['id']}: PM fact mismatch at "
                              f"{p}")

    # IV + PV instances via raw yangson
    from yangson import DataModel
    dm = DataModel.from_file(str(LIBRARY), [str(BUNDLE)])

    def verdict_of(state):
        try:
            dm.from_raw(json.loads(json.dumps(state))).validate()
            return "valid", ""
        except Exception as e:
            return "invalid", f"{type(e).__name__}: {e}"

    for r in records:
        if r["family"] != "instance_validity":
            continue
        inst = json.loads(Path(
            CORPUS / r["fact"]["instance_file"]).read_text())
        if json.dumps(inst, indent=1) not in r["prompt"]:
            errors.append(f"{r['id']}: prompt does not embed "
                          f"instance")
        verdict, detail = verdict_of(inst)
        intended = r["fact"]["intended_verdict"]
        if verdict != intended:
            errors.append(f"{r['id']}: yangson {verdict} != "
                          f"{intended}")
        elif intended == "invalid":
            if detail.split(":")[0] not in REJECTION4:
                errors.append(f"{r['id']}: class "
                              f"{detail.split(':')[0]}")
            if r["fact"]["expected_node"] not in detail:
                errors.append(f"{r['id']}: node mismatch")

    for r in records:
        if r["family"] not in ("state_reconstruction", "typed_edit"):
            continue
        before = json.loads(Path(
            CORPUS / r["fact"]["before_file"]).read_text())
        after = json.loads(Path(
            CORPUS / r["fact"]["after_file"]).read_text())
        for tag, st in (("before", before), ("after", after)):
            v, _d = verdict_of(st)
            if v != "valid":
                errors.append(f"{r['id']}: {tag} not valid")
        try:
            applied = apply_edits(deepcopy(before),
                                  r["fact"]["edits"])
            if applied != after:
                errors.append(f"{r['id']}: independent apply != "
                              f"after")
        except Exception as exc:
            errors.append(f"{r['id']}: apply failed {exc}")
        if r["family"] == "state_reconstruction" and \
                r["completion"] != json.dumps(after, indent=1):
            errors.append(f"{r['id']}: SR completion != after")

    def in_net(ip, cidr):
        return ipaddress.ip_address(ip) in ipaddress.ip_network(
            cidr)

    rs_checks = {
        ("P21", 1): lambda q: in_net(
            re.search(r"primary address (\S+)\.", q).group(1),
            "198.51.100.0/24"),
        ("P21", 2): lambda q: int(
            re.search(r"ip mtu (\d+)\.", q).group(1)) <= 1400,
        ("P21", 3): lambda q: int(
            re.search(r"process-id (\d+)\.", q).group(1)) == 65100,
        ("P21", 4): lambda q: re.search(
            r"uses area (\S+)\.", q).group(1) in ("51", "0.0.0.51"),
        ("P22", 1): lambda q: re.search(
            r"ACL named (\S+) is", q).group(1) in
            ("HOLDOUT-ACL", "EVAL-EDGE"),
        ("P22", 2): lambda q: "permits protocol ip from any "
            "source to any destination" not in q,
        ("P22", 3): lambda q: int(
            re.search(r"destination port (\d+)\.", q).group(1))
            in (80, 443),
        ("P22", 4): lambda q: in_net(
            re.search(r"next hop (\S+)\.", q).group(1),
            "203.0.113.0/24"),
    }
    for r in records:
        if r["family"] != "revised_schema":
            continue
        pid = r["fact"]["profile_rule"].split()[0]
        rn = int(re.search(r"rule \((\d)\)",
                           r["fact"]["profile_rule"]).group(1))
        question = r["prompt"].rpartition("\n\n")[2]
        try:
            expected = rs_checks[(pid, rn)](question)
        except Exception as exc:
            errors.append(f"{r['id']}: RS parse failed {exc}")
            continue
        want = "allowed" if expected else "not_allowed"
        if r["fact"]["answer"]["verdict"] != want:
            errors.append(f"{r['id']}: RS verdict "
                          f"{r['fact']['answer']['verdict']} != "
                          f"{want}")

    for r in records:
        if r["family"] != "paired_view":
            continue
        inst = json.loads(Path(
            CORPUS / r["fact"]["instance_file"]).read_text())
        v, _d = verdict_of(inst)
        if v != "valid":
            errors.append(f"{r['id']}: PV instance not valid")
        cli = r["prompt"].split("\n\n", 1)[1] \
            if r["fact"]["direction"] == "cli_to_yang" \
            else r["completion"]
        try:
            if parse_cli(cli) != inst:
                errors.append(f"{r['id']}: PV parse != instance")
        except Exception as exc:
            errors.append(f"{r['id']}: PV parse failed {exc}")

    from collections import Counter
    print(f"checked {len(records)} holdout records "
          f"{dict(Counter(r['family'] for r in records))}; "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
