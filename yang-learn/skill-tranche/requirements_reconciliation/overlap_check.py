#!/usr/bin/env python3
"""Overlap check: skill-tranche requirements-reconciliation batch1 texts vs NetConfEval
step-1 items and both frozen training snapshots.

Follows the project's standard methods (tinker-bench
overlap_check.py + the extended Jaccard pass):

  1. exact sha256 of the raw text;
  2. normalized exact (lowercase, non-alphanumeric runs -> one
     space, strip);
  3. shared word 8-gram (near-duplicate catcher);
  4. substring, evaluated on shingle-sharing candidate pairs;
  5. content-word Jaccard (tokens of length >= 3 minus a
     function-word stoplist): maximum over candidate pairs
     sharing a content word, and the count at the >= 0.50
     paraphrase flag threshold.

Tranche side: user + assistant contents of every batch1
record. Reference sides: NetConfEval step-1 human_language
fields and bench input prompts; every message content of
train_full_chat.jsonl (v71) and train_candidate_chat.jsonl
(candidate v98). Writes batch1/OVERLAP_REPORT.json.
"""
from __future__ import annotations

import glob
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
YL = HERE.parent.parent
BENCH = YL / "tinker-bench"
NCE = YL.parent.parent / "benchmarks" / "netconfeval"
BATCH = HERE / "batch1"

STOP = set("""the and for are with that this from into than then
when what which while whose there their them they will would
can could should shall may might must not but all any each
other only also more most less least very just""".split())


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def shingles(ntext: str, n: int = 8):
    w = ntext.split()
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def content_words(ntext: str):
    return {w for w in ntext.split() if len(w) >= 3 and w not in STOP}


def load_ref(name, texts):
    sha, exact = set(), set()
    shingle_index: dict[str, list[int]] = defaultdict(list)
    word_index: dict[str, list[int]] = defaultdict(list)
    norms, cwords = [], []
    for t in texts:
        sha.add(hashlib.sha256(t.encode()).hexdigest())
        nt = norm(t)
        norms.append(nt)
        exact.add(nt)
        tid = len(norms) - 1
        for sh in shingles(nt):
            if len(shingle_index[sh]) < 200:
                shingle_index[sh].append(tid)
        cw = content_words(nt)
        cwords.append(cw)
        for w in cw:
            word_index[w].append(tid)
    print(f"{name}: {len(texts)} texts indexed", flush=True)
    return {"sha": sha, "exact": exact, "norms": norms,
            "cwords": cwords, "shingle_index": shingle_index,
            "word_index": word_index}


def check(tranche_texts, ref):
    res = {"sha256_exact": 0, "normalized_exact": 0,
           "shingle8_texts": 0, "substring": 0,
           "jaccard_max": 0.0, "jaccard_ge_050_pairs": 0,
           "examples": []}
    for t in tranche_texts:
        if hashlib.sha256(t.encode()).hexdigest() in ref["sha"]:
            res["sha256_exact"] += 1
        nt = norm(t)
        if nt in ref["exact"]:
            res["normalized_exact"] += 1
        cand = set()
        for sh in shingles(nt):
            if sh in ref["shingle_index"]:
                cand.update(ref["shingle_index"][sh])
        if cand:
            res["shingle8_texts"] += 1
            if len(nt) >= 40:
                for tid in cand:
                    rt = ref["norms"][tid]
                    if nt in rt or (len(rt) >= 40 and rt in nt):
                        res["substring"] += 1
                        break
        cw = content_words(nt)
        jcand = set()
        for w in cw:
            docs = ref["word_index"].get(w, [])
            if 0 < len(docs) <= 5000:
                jcand.update(docs)
        best = 0.0
        for tid in jcand:
            rw = ref["cwords"][tid]
            if not rw:
                continue
            j = len(cw & rw) / len(cw | rw)
            if j > best:
                best = j
            if j >= 0.50:
                res["jaccard_ge_050_pairs"] += 1
                if len(res["examples"]) < 5:
                    res["examples"].append(
                        {"jaccard": round(j, 3), "tranche": t[:100],
                         "ref": ref["norms"][tid][:100]})
        res["jaccard_max"] = max(res["jaccard_max"], best)
    res["jaccard_max"] = round(res["jaccard_max"], 3)
    return res


def main() -> int:
    tranche = []
    for split in ("train", "dev", "holdout"):
        for line in (BATCH / f"{split}.jsonl").read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                tranche.extend(m["content"] for m in rec["messages"])
    print(f"tranche texts: {len(tranche)}", flush=True)

    nce_texts = []
    for name in ("step_1_spec_translation", "step_1_spec_conflict"):
        for line in (NCE / f"{name}.jsonl").read_text().splitlines():
            if line.strip():
                nce_texts.append(json.loads(line)["human_language"])
    for name in ("nce_trans_input", "nce_conf_input"):
        for line in (BENCH / f"{name}.jsonl").read_text().splitlines():
            if line.strip():
                nce_texts.append(json.loads(line)["prompt"])

    def snapshot_texts(path):
        out = []
        for line in Path(path).read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                out.extend(m["content"] for m in rec["messages"])
        return out

    report = {"tranche_texts": len(tranche)}
    for name, texts in (
            ("netconfeval_step1", nce_texts),
            ("snapshot_v71", snapshot_texts(
                YL / "tinker-full" / "train_full_chat.jsonl")),
            ("snapshot_candidate_v98", snapshot_texts(
                YL / "tinker-candidate-v98" /
                "train_candidate_chat.jsonl"))):
        ref = load_ref(name, texts)
        report[name] = check(tranche, ref)
        print(name, json.dumps(report[name]), flush=True)
    out = BATCH / "OVERLAP_REPORT.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
