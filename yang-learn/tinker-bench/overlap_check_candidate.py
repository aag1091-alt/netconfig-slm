#!/usr/bin/env python3
"""Zero-overlap check: NetConfEval step-1 items vs the v98 CANDIDATE
training snapshot only (tinker-candidate-v98/train_candidate_chat.jsonl,
118,325 records; prompt = messages[0], completion = messages[1]).
Scoped variant of overlap_check.py: identical normalization and
methods; only the corpus side and the report filename differ.
Original docstring follows.

Zero-overlap check: NetConfEval step-1 items vs every yang-learn
corpus split.

Corpus side (all files under yang-learn/corpus/ plus the
hand-authored yang-learn/held_out.jsonl):
  train.jsonl + train_v*_additions.jsonl, dev.jsonl +
  dev_v*_additions.jsonl, test.jsonl, holdout_v*.jsonl,
  benchmark.jsonl, held_out.jsonl.
Both the "prompt" and "completion" text of every record are indexed.

NetConfEval side: step_1_spec_translation.jsonl and
step_1_spec_conflict.jsonl in benchmarks/netconfeval/. The item
content is the "human_language" field (the NL requirements). The
"description" field is identical boilerplate task text on every
row and is excluded.

Normalization: lowercase, replace every run of non-alphanumeric
characters with a single space, strip. Methods:
  1. exact: normalized item text equals a normalized corpus text.
  2. shingle8: any shared word 8-gram with any corpus text
     (near-duplicate catcher).
  3. substring: for items sharing a shingle with a corpus text
     (candidates via the inverted index), the normalized item text
     is a substring of that corpus text or vice versa.
An item is flagged if any method hits.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

YL = Path(__file__).resolve().parent.parent
CORPUS = YL / "corpus"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def shingles(text: str, n: int = 8):
    words = text.split()
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def main() -> int:
    files = [str(YL / "tinker-candidate-v98" /
                  "train_candidate_chat.jsonl")]
    exact = set()
    texts = []
    shingle_to_texts = defaultdict(list)
    n_records = 0
    for fname in files:
        for line in Path(fname).read_text().splitlines():
            if not line.strip():
                continue
            raw = json.loads(line)
            rec = {"prompt": raw["messages"][0]["content"],
                   "completion": raw["messages"][1]["content"]}
            n_records += 1
            for field in ("prompt", "completion"):
                t = rec.get(field)
                if isinstance(t, str) and t.strip():
                    nt = norm(t)
                    exact.add(nt)
                    tid = len(texts)
                    texts.append(nt)
                    for sh in shingles(nt):
                        if len(shingle_to_texts[sh]) < 200:
                            shingle_to_texts[sh].append(tid)
    print(f"corpus files: {len(files)}, records: {n_records}, "
          f"texts: {len(texts)}, unique: {len(exact)}, "
          f"shingles: {len(shingle_to_texts)}", flush=True)

    report = {}
    for name in ("step_1_spec_translation", "step_1_spec_conflict"):
        rows = [json.loads(l) for l in
                (NCE / f"{name}.jsonl").read_text().splitlines()
                if l.strip()]
        flagged = []
        for idx, row in enumerate(rows):
            nt = norm(row["human_language"])
            methods = []
            if nt in exact:
                methods.append("exact")
            cand = set()
            for sh in shingles(nt):
                if sh in shingle_to_texts:
                    methods.append("shingle8")
                    cand.update(shingle_to_texts[sh])
            if len(nt) >= 40:
                for tid in cand:
                    t = texts[tid]
                    if nt in t or (len(t) >= 40 and t in nt):
                        methods.append("substring")
                        break
            if methods:
                flagged.append({"row": idx,
                                "methods": sorted(set(methods)),
                                "human_language":
                                    row["human_language"][:120]})
        report[name] = {"n": len(rows), "flagged": len(flagged),
                        "items": flagged}
        print(f"{name}: {len(rows)} items, {len(flagged)} flagged",
              flush=True)
    out = Path(__file__).parent / "overlap_report_candidate.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
