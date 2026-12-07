#!/usr/bin/env python3
"""Builder for the composition DEV set (board #280).

Fresh multi-edit typed-edit cases in the v98 composition family
(same 8 shapes, scaffold, applier and arbitration as
gen_corpus_v98) on the reservation recorded in RESERVATION.md:
target interfaces 1/0/13-1/0/20, bystanders 1/0/29 / 1/0/30,
VLAN band 1000-1099 excl. 1002-1005 — disjoint from the v98
train split (targets 1/0/1-12/25/26, VLANs 10-899) and, by
construction, from the sealed holdout (targets 1/0/23/24,
bystanders 1/0/27/28, VLANs 901-999).

The sealed holdout file (corpus/holdout_v98.jsonl) is NEVER
opened by this script. Prompt dedupe runs against every other
corpus split, including train_v98_additions.jsonl and
dev_v98_additions.jsonl.

Gold after-states come from the deterministic applier; a record
ships only if its leaf diff equals the intended diff exactly
(preservation) and yangson (scoped library, unmodified)
validates both S and S' via V4.validate4 with the apply-check.

Run with the repo venv:
  netconfig-slm/.venv/bin/python build_composition_dev.py
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent          # composition_dev
YANG = HERE.parent.parent                       # yang-learn
sys.path.insert(0, str(YANG))

import gen_corpus_v4 as V4          # noqa: E402
import gen_corpus_v98 as G98        # noqa: E402

CORPUS = YANG / "corpus"
INST_ROOT = HERE / "instances"
INST_SUBDIR = "compdev"
V4.INST = INST_ROOT                 # validate4 writes under here

# ------------------------------------------------------- reservation
DEV_TARGETS = [f"1/0/{i}" for i in range(13, 21)]
DEV_IFACES = DEV_TARGETS + ["1/0/29", "1/0/30"]
DEV_VLANS = [v for v in range(1000, 1100)
             if v not in (1002, 1003, 1004, 1005)]
SEED = 9817
PER_SHAPE = 7
ID_PREFIX = "CDEV"
ORIGIN = "template_composition_dev"
SPLIT = "dev"

DEV_FILE = HERE / "dev.jsonl"
STATS_FILE = HERE / "build_stats.json"


def prior_prompts() -> set[str]:
    """Every corpus prompt EXCEPT the sealed holdout (never read)."""
    prompts: set[str] = set()
    for p in sorted(CORPUS.glob("*.jsonl")):
        if p.name == "holdout_v98.jsonl":
            continue                    # sealed — do not open
        for r in V4.load_jsonl(p):
            if "prompt" in r:
                prompts.add(r["prompt"])
    return prompts


def main() -> int:
    facts = G98.composition_facts()
    print("schema facts OK:", {p: f["module"] for p, f in facts.items()})
    prior = prior_prompts()
    print(f"prior prompts loaded (holdout excluded): {len(prior)}")

    rng = random.Random(SEED)
    records, drops = [], Counter()
    seen = set(prior)
    seq = 0
    for shape in G98.SHAPES:
        made, tries = 0, 0
        while made < PER_SHAPE and tries < PER_SHAPE * 60:
            tries += 1
            scen = G98.draw_scenario(rng, shape, DEV_TARGETS,
                                     DEV_IFACES, DEV_VLANS)
            if scen is None:
                drops["scenario-constraints"] += 1
                continue
            seq += 1
            rid = f"{ID_PREFIX}-{seq:03d}"
            rec = G98.make_record(rid, scen, (seq - 1) % 3, facts,
                                  SPLIT, ORIGIN, INST_SUBDIR)
            # repoint instance paths at this package (make_record
            # hardcodes the instances_v98/ prefix)
            rec["fact"]["before_file"] = (
                f"composition_dev/instances/{INST_SUBDIR}/"
                f"{rid}-before.json")
            rec["fact"]["after_file"] = (
                f"composition_dev/instances/{INST_SUBDIR}/"
                f"{rid}-after.json")
            rec["scenario_group"] = rec["scenario_group"].replace(
                "comp98:", "compdev:", 1)
            actual = G98.compute_diff(rec["_before"], rec["_after"])
            want = G98.intended_diff(scen["edits"], scen["name"])
            if not G98.diffs_equal(actual, want):
                drops["preservation-mismatch"] += 1
                print(f"  DROP {rid}: preservation mismatch")
                continue
            if rec["prompt"] in seen:
                drops["prompt-dupe"] += 1
                continue
            seen.add(rec["prompt"])
            records.append(rec)
            made += 1
        print(f"  {shape}: {made} candidates ({tries} tries)")

    kept, vstats = V4.validate4(records, INST_SUBDIR,
                                applier=G98.apply_edits)
    for k, v in vstats["drop_reasons"].items():
        drops[f"yangson-{k}"] += v

    kept.sort(key=lambda r: r["id"])
    with DEV_FILE.open("w") as fh:
        for r in kept:
            fh.write(json.dumps(r) + "\n")
    sha = hashlib.sha256(DEV_FILE.read_bytes()).hexdigest()
    stats = {
        "set": "composition_dev",
        "file": "dev.jsonl",
        "records": len(kept),
        "sha256": sha,
        "seed": SEED,
        "per_shape_target": PER_SHAPE,
        "by_shape": dict(Counter(
            r["fact"]["composition"]["shape"] for r in kept)),
        "by_edit_count": dict(Counter(
            str(r["fact"]["composition"]["edit_count"])
            for r in kept)),
        "reservation": {
            "target_interfaces": DEV_TARGETS,
            "bystander_interfaces_extra": ["1/0/29", "1/0/30"],
            "vlan_band": "1000-1099 excl. 1002-1005",
        },
        "drops": dict(drops),
        "yangson_dropped": vstats["dropped"],
    }
    STATS_FILE.write_text(json.dumps(stats, indent=1) + "\n")
    print(f"wrote {DEV_FILE.name}: {len(kept)} records, "
          f"sha256 {sha}")
    print("stats:", json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
