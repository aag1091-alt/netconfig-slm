#!/usr/bin/env python3
"""Build the format-control arm input for the conflict dev set
(board #264 follow-up, Workstream 3).

The intervention is PROMPT-LEVEL ONLY, and is labeled as such
everywhere: the Tinker sampling API (SDK 0.42.0) exposes no
constrained-decoding / response-format parameter — SamplingParams
carries only max_tokens, seed, stop, temperature, top_k, top_p
(verified against the installed SDK) — so no grammar-constrained
arm is available through this API.

What changes vs devconf_input.jsonl: the system message gains the
FORMAT CONTROL block below (an explicit restatement of the
required envelope, a skeleton with empty spec, and an explicit
ban on bare verdict sentences). The user message — the
requirements under test — is byte-identical, ids are unchanged,
and the checkpoint, decoding (greedy, seed 1234, max_tokens
2560) and renderer are the same. Only the instruction wrapper
differs.

Output: devconf_input_control.jsonl
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONTROL_SUFFIX = """

FORMAT CONTROL - read carefully:
Your reply must be exactly one JSON object and nothing else: no
prose before or after it, no markdown fences, no explanation, and
never a bare verdict sentence such as "Conflict." or "No
conflict.". The object must have exactly two keys: "conflict"
(true or false) and "spec". "spec" must have exactly the keys
"reachability", "waypoint", and "loadbalancing". Skeleton:
{"conflict": false, "spec": {"reachability": {}, "waypoint": {},
"loadbalancing": {}}}. First decide whether the requirements
conflict, then fill "spec" with the translated requirements, and
output only that object."""


def main() -> int:
    rows = []
    for line in (HERE / "devconf_input.jsonl").read_text() \
            .splitlines():
        if line.strip():
            rows.append(json.loads(line))
    with (HERE / "devconf_input_control.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps({
                "id": r["id"], "family": r["family"],
                "system": r["system"] + CONTROL_SUFFIX,
                "prompt": r["prompt"]}) + "\n")
    print(f"wrote {len(rows)} controlled inputs -> "
          f"devconf_input_control.jsonl")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
