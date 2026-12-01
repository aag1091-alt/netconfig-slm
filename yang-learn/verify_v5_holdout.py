#!/usr/bin/env python3
"""Independent verifier for holdout-v5 (corpus/holdout_v5.jsonl).

Fresh checks (no gen_corpus_v5 logic):
- ZERO prompt overlap with every v1-v4 corpus file/part/holdout and
  benchmark; internal uniqueness; split == held_out_v5.
- PM facts re-derived from pyang (wide load) and compared field by
  field; interface PM paths must sit at the reserved
  FiveGigabitEthernet / TwoGigabitEthernet lists; non-interface PM
  paths must satisfy the plan §3 reservation hash.
- IV instances re-validated with yangson (verdict, rejection class,
  expected node) and must use only the reserved OSPFv3 pid 65000.
- SR/TE edits re-applied with the independent applier from
  verify_v4_srte; SR completions compared to after-states; yangson
  re-validates before/after states.
- RS P29/P30 verdicts re-evaluated by parsing the rule text out of
  each prompt and the tested value(s) out of each question.
"""
import hashlib
import json
import re
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import generate_coverage as GC
import gen_corpus as G
from schema_tools import leaf_facts, schema_path, DATA_KWS
from verify_v4_srte import apply_edits

CORPUS = HERE / "corpus"
BUNDLE = HERE.parent.parent / "bundles" / "xe-2621"
LIBRARY = HERE / "scoped-library.json"
REJECTION = {"RawTypeError", "YangTypeError", "SchemaError",
             "SemanticError"}
HO_LISTS = {"FiveGigabitEthernet", "TwoGigabitEthernet"}


def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines()
            if l.strip()] if Path(p).exists() else []


def reserved_fact(path: str) -> bool:
    return int(hashlib.sha256(path.encode()).hexdigest(), 16) % 17 == 0


def fresh_facts(wanted: set) -> dict:
    ctx, _info, errs = GC.load_schema(BUNDLE)
    assert not errs, errs
    mod = ctx.get_module("Cisco-IOS-XE-native")
    out = {}

    def visit(stmt):
        p = schema_path(stmt)
        if p in wanted:
            out[p] = leaf_facts(stmt)

    def walk(stmt):
        for child in getattr(stmt, "i_children", []) or []:
            if child.keyword not in DATA_KWS:
                continue
            if child.keyword in ("leaf", "leaf-list"):
                visit(child)
            walk(child)

    for top in getattr(mod, "i_children", []) or []:
        if top.keyword in DATA_KWS:
            if top.keyword in ("leaf", "leaf-list"):
                visit(top)
            walk(top)
    return out


def eval_rs(rec) -> bool:
    """Re-evaluate an RS holdout record from its own prompt text."""
    m = re.search(r"Deployment profile (P\d+) \(.*\): (.*?)\.\n\n",
                  rec["prompt"], re.S)
    if not m:
        return False
    rules = re.findall(r"\((\d+)\) ([^;]+)", m.group(2))
    rule_text = dict((int(n), t) for n, t in rules)
    ri = int(rec["fact"]["profile_rule"].split("(")[1].rstrip(")"))
    text = rule_text[ri]
    q = rec["prompt"].split("\n\n")[-1]
    q = re.sub(r"\(scenario \d+\)", "", q)
    verdict = rec["fact"]["answer"]["verdict"] == "allowed"
    nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", q)]
    if "multiple of 100" in text:
        return (nums[-1] % 100 == 0) == verdict
    if "exactly 1500" in text:
        return (nums[-1] == 1500) == verdict
    if "at least 1000" in text:
        return (nums[-1] >= 1000) == verdict
    if "falling threshold" in text:
        r_, f_ = nums[-2], nums[-1]
        return (f_ < r_) == verdict
    cap = re.search(r"must not exceed (\d+)", text)
    if cap:
        return (nums[-1] <= float(cap.group(1))) == verdict
    return False


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v5.jsonl")
    errors = []

    others = set()
    names = ("train", "dev", "test", "benchmark",
             "train_v2_additions", "dev_v2_additions",
             "train_v3_additions", "dev_v3_additions",
             "train_v3_combined", "held_out_v3",
             "train_v4_additions", "dev_v4_additions",
             "holdout_v4", "train_v5_additions",
             "dev_v5_additions")
    for fn in names:
        for r in load_jsonl(CORPUS / f"{fn}.jsonl"):
            others.add(r["prompt"])
    for fn in ("held_out.jsonl", "records.jsonl"):
        for r in load_jsonl(HERE / fn):
            others.add(r["prompt"])
    for p in sorted((CORPUS / "parts_v4").glob("*.jsonl")) + \
            sorted((CORPUS / "parts_v5").glob("*.jsonl")):
        for r in load_jsonl(p):
            others.add(r["prompt"])
    seen = set()
    for r in records:
        if r["prompt"] in others:
            errors.append(f"{r['id']}: prompt overlaps another file")
        if r["prompt"] in seen:
            errors.append(f"{r['id']}: internal duplicate prompt")
        seen.add(r["prompt"])
        if r.get("split") != "held_out_v5":
            errors.append(f"{r['id']}: split != held_out_v5")

    # PM: fresh pyang facts + reservations
    pm = [r for r in records if r["family"] == "path_meaning"]
    facts = fresh_facts({r["fact"]["path"] for r in pm})
    for r in pm:
        p = r["fact"]["path"]
        f = facts.get(p)
        if f is None:
            errors.append(f"{r['id']}: no fresh fact for {p}")
            continue
        expect = f["type"]
        if f["default"] is not None:
            expect += f" Default: {f['default']}."
        if f["description"]:
            expect += f" Meaning: {f['description']}"
        if r["completion"] != expect:
            errors.append(f"{r['id']}: completion mismatch")
        parts = p.split("/")
        if len(parts) > 3 and parts[2] == "interface":
            if parts[3] not in HO_LISTS:
                errors.append(f"{r['id']}: interface PM at "
                              f"non-reserved list {parts[3]}")
        elif not reserved_fact(p):
            errors.append(f"{r['id']}: non-interface PM path not "
                          f"in the reserved hash slice")

    # IV / SR / TE: raw yangson on the stored instance files
    inst_files = []
    by_file = {}
    for r in records:
        if r["family"] == "instance_validity":
            fn = Path(r["fact"]["instance_file"]).name
            inst_files.append(fn)
            by_file[fn] = r
        elif r["family"] in ("state_reconstruction", "typed_edit"):
            for k in ("before_file", "after_file"):
                fn = Path(r["fact"][k]).name
                inst_files.append(fn)
                by_file[fn] = r
    verdicts = {}
    idir = CORPUS / "instances_v5"
    # instance files live in iv5_holdout / srte5_holdout subdirs;
    # run the validator per subdir
    for sub in ("iv5_holdout", "srte5_holdout"):
        files = sorted(p.name for p in (idir / sub).glob("*.json")) \
            if (idir / sub).exists() else []
        if files:
            verdicts.update(G.run_validator(BUNDLE, LIBRARY,
                                            idir / sub, files))
    for r in records:
        if r["family"] == "instance_validity":
            fn = Path(r["fact"]["instance_file"]).name
            v = verdicts.get(fn, {})
            intended = r["fact"]["intended_verdict"]
            if v.get("verdict") != intended:
                errors.append(f"{r['id']}: yangson {v.get('verdict')}"
                              f" != intended {intended}")
            elif intended == "invalid":
                detail = v.get("detail") or ""
                m = re.match(r"(\w+Error)", detail)
                if not m or m.group(1) not in REJECTION:
                    errors.append(f"{r['id']}: rejection class "
                                  f"{detail[:40]}")
                elif r["fact"]["expected_node"] not in detail:
                    errors.append(f"{r['id']}: expected node not in "
                                  f"detail")
            inst = json.loads((idir / "iv5_holdout" / fn)
                              .read_text())
            proc = inst["Cisco-IOS-XE-native:native"]["router"][
                "Cisco-IOS-XE-ospfv3:ospfv3"][0]
            # the id_range class deliberately tests out-of-range
            # pids; every other class must use the reserved pid
            if r["fact"]["constraint_class"] == "ospfv3_id_range":
                if proc["id"] not in (0, 65536, 65000):
                    errors.append(f"{r['id']}: IV pid {proc['id']} "
                                  f"outside the tested set")
            elif proc["id"] != 65000:
                errors.append(f"{r['id']}: IV pid {proc['id']} != "
                              f"reserved 65000")
        elif r["family"] in ("state_reconstruction", "typed_edit"):
            bf = Path(r["fact"]["before_file"]).name
            af = Path(r["fact"]["after_file"]).name
            for fn in (bf, af):
                if verdicts.get(fn, {}).get("verdict") != "valid":
                    errors.append(f"{r['id']}: {fn} not yangson-valid")
            before = json.loads((idir / "srte5_holdout" / bf)
                                .read_text())
            after = json.loads((idir / "srte5_holdout" / af)
                               .read_text())
            try:
                applied = apply_edits(deepcopy(before),
                                      r["fact"]["edits"])
                if applied != after:
                    errors.append(f"{r['id']}: independent apply "
                                  f"!= after-state")
            except Exception as e:
                errors.append(f"{r['id']}: independent apply "
                              f"error {e}")
            if r["family"] == "state_reconstruction":
                if json.loads(r["completion"]) != after:
                    errors.append(f"{r['id']}: SR completion != "
                                  f"after-state")

    # RS re-evaluation
    for r in records:
        if r["family"] == "revised_schema":
            if not eval_rs(r):
                errors.append(f"{r['id']}: RS verdict re-evaluation "
                              f"failed")

    print(f"holdout_v5: {len(records)} checked, "
          f"{len(errors)} errors")
    for e in errors[:30]:
        print("  ERR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
