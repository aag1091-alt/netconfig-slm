#!/usr/bin/env python3
"""Build sampler input files for NetConfEval step 1.

The shipped HF dataset contains no scoring code, and the authors'
harness (RedHatResearch/NetConfEval) is a multi-turn LangChain
function-calling flow. This is the documented single-turn JSON
adaptation used for the Tinker runs:

  system = the row's own "description" text (the three policy
           categories, verbatim from the dataset) + an output
           instruction (below);
  user   = the row's "human_language" requirements, verbatim.

Translation instruction: reply with a single JSON object with keys
"reachability" (location -> [prefixes]), "waypoint"
("(location,prefix)" -> [locations]), "loadbalancing"
("(location,prefix)" -> integer path count), {} when empty.

Conflict instruction: the same, wrapped as
{"conflict": true|false, "spec": { ... }} -- the model first
decides whether the requirements conflict, then still translates
the requirements into the spec (the dataset's "expected" spec
retains the positive statement of a contradicted pair).

Output: nce_translation_input.jsonl / nce_conflict_input.jsonl with
{"id", "family", "system", "prompt"} records. Ids are
"trans-<row>" / "conf-<row>" (row = line number in the source
file). With --subset N --seed S, a seeded random subset of N rows
is written instead (ids keep their original row numbers).
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
NCE = HERE.parent.parent.parent / "benchmarks" / "netconfeval"

SPEC_SHAPE = (
    'The object must have exactly the keys "reachability", '
    '"waypoint", and "loadbalancing". "reachability" maps a '
    'location name to the list of prefixes it can reach. '
    '"waypoint" maps "(location,prefix)" to the list of locations '
    'the traffic must pass through. "loadbalancing" maps '
    '"(location,prefix)" to the number of paths, an integer. '
    'Use {} for a category with no requirements.')

TRANS_INSTRUCTION = (
    "\n\nTranslate the operator requirements into a formal "
    "specification. Reply with a single JSON object and nothing "
    "else. " + SPEC_SHAPE)

CONF_INSTRUCTION = (
    "\n\nThe requirements may contain conflicting statements. "
    "Decide whether a conflict exists, and also translate the "
    "requirements into a formal specification. Reply with a "
    'single JSON object and nothing else, of the form '
    '{"conflict": true or false, "spec": {...}} where "spec" is '
    "the formal specification. " + SPEC_SHAPE)


def build(name, prefix, instruction, subset, seed):
    rows = [json.loads(l) for l in
            (NCE / name).read_text().splitlines() if l.strip()]
    idxs = list(range(len(rows)))
    if subset and subset < len(rows):
        random.Random(seed).shuffle(idxs)
        idxs = sorted(idxs[:subset])
    out = []
    for i in idxs:
        row = rows[i]
        out.append({
            "id": f"{prefix}-{i}",
            "family": prefix,
            "system": row["description"] + instruction,
            "prompt": row["human_language"],
        })
    dest = HERE / f"nce_{prefix}_input.jsonl"
    dest.write_text("\n".join(json.dumps(r) for r in out) + "\n")
    print(f"{name}: {len(out)} records -> {dest}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset", type=int, default=0,
                    help="0 = full set")
    ap.add_argument("--seed", type=int, default=20261205)
    args = ap.parse_args()
    build("step_1_spec_translation.jsonl", "trans",
          TRANS_INSTRUCTION, args.subset, args.seed)
    build("step_1_spec_conflict.jsonl", "conf",
          CONF_INSTRUCTION, args.subset, args.seed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
