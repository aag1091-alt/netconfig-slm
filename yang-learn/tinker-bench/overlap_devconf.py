#!/usr/bin/env python3
"""Overlap check for the synthetic conflict dev set
(overlap_devconf.py — Workstream 2 companion).

The dev cases must owe nothing to the benchmark or to training:
this script verifies, for every devconf prompt, against
(a) the NetConfEval step-1 sets (translation + conflict inputs,
    3,345 prompts) and (b) both training artifacts
    (tinker-full/train_full_chat.jsonl,
    tinker-candidate-v98/train_candidate_chat.jsonl — user +
    assistant texts):

  * entity disjointness: dev location names and prefixes vs the
    names/prefixes appearing in NetConfEval's human_language
    texts (must be empty intersections);
  * exact sha256 of the dev prompt vs every compared text;
  * normalized-exact match (lowercase, whitespace-collapsed);
  * shared word-8-grams: how many compared texts share at least
    one 8-gram with any dev prompt (the dev system text is NOT
    part of the prompt field, so instructions shared by design
    do not pollute this — prompts are requirement statements
    only);
  * content-word Jaccard (stopwords and numbers removed): max
    over compared texts, and count at the >= 0.50 paraphrase
    flag threshold used by overlap_check_extended.py.

Writes overlap_report_devconf.json and prints the summary.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
YL = HERE.parent
NCE_DIR = YL.parent.parent / "benchmarks" / "netconfeval"

STOP = set("""a an the to from of for on in at by with and or is are
must be can cannot not no it its this that as into over under""".split())
WORD = re.compile(r"[a-z]+")
PREFIX = re.compile(r"\b\d+\.\d+\.\d+\.\d+/\d+\b")


def norm(text: str) -> str:
    return " ".join(text.lower().split())


def ngrams(text: str, n: int = 8):
    toks = WORD.findall(text.lower())
    return {" ".join(toks[i:i + n]) for i in range(len(toks) - n + 1)}


def content_words(text: str):
    return {w for w in WORD.findall(text.lower())
            if w not in STOP and len(w) > 2}


def texts_of(path: Path):
    for line in path.read_text().splitlines():
        if line.strip():
            yield json.loads(line)


def main() -> int:
    dev = [json.loads(l) for l in
           (HERE / "devconf_input.jsonl").read_text().splitlines()
           if l.strip()]
    dev_prompts = [d["prompt"] for d in dev]
    dev_sha = {hashlib.sha256(p.encode()).hexdigest()
               for p in dev_prompts}
    dev_norm = {norm(p) for p in dev_prompts}
    dev_grams: set[str] = set()
    for p in dev_prompts:
        dev_grams |= ngrams(p)
    dev_cw = [content_words(p) for p in dev_prompts]
    dev_locs = set()
    dev_prefs = set()
    for line in (HERE / "devconf_truth.jsonl").read_text() \
            .splitlines():
        if line.strip():
            t = json.loads(line)
            for l in t["expected"]["reachability"]:
                dev_locs.add(l)
            for ps in t["expected"]["reachability"].values():
                dev_prefs |= set(ps)
            dev_prefs |= set(PREFIX.findall(t["prompt"]))

    report = {"n_dev": len(dev)}

    # ---- (a) NetConfEval
    nce_prompts = []
    nce_locs = set()
    nce_prefs = set()
    for fname in ("step_1_spec_translation.jsonl",
                  "step_1_spec_conflict.jsonl"):
        for row in texts_of(NCE_DIR / fname):
            nce_prompts.append(row["human_language"])
            nce_prefs |= set(PREFIX.findall(row["human_language"]))
            exp = json.loads(row["expected"])
            nce_locs |= set(exp.get("reachability", {}).keys())
    report["nce"] = check(dev_prompts, dev_sha, dev_norm, dev_grams,
                          dev_cw, nce_prompts)
    report["nce"]["location_intersection"] = sorted(
        dev_locs & nce_locs)
    report["nce"]["prefix_intersection"] = sorted(
        dev_prefs & nce_prefs)

    # ---- (b) training artifacts
    for label, path in (
            ("train_full",
             YL / "tinker-full" / "train_full_chat.jsonl"),
            ("train_candidate",
             YL / "tinker-candidate-v98" / "train_candidate_chat.jsonl")):
        texts = []
        for row in texts_of(path):
            for msg in row["messages"]:
                texts.append(msg["content"])
        report[label] = check(dev_prompts, dev_sha, dev_norm,
                              dev_grams, dev_cw, texts)
        report[label]["n_texts"] = len(texts)

    out = HERE / "overlap_report_devconf.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report, indent=1))
    print(f"wrote {out}")
    return 0


def check(dev_prompts, dev_sha, dev_norm, dev_grams, dev_cw, texts):
    sha_hits = 0
    norm_hits = 0
    gram_texts = 0
    max_jac = 0.0
    jac_flag = 0
    # inverted index on content words for Jaccard candidates
    index: dict[str, set[int]] = {}
    for j, cw in enumerate(dev_cw):
        for w in cw:
            index.setdefault(w, set()).add(j)
    text_cw_cache: dict[int, set[str]] = {}
    for t in texts:
        if hashlib.sha256(t.encode()).hexdigest() in dev_sha:
            sha_hits += 1
        if norm(t) in dev_norm:
            norm_hits += 1
        if ngrams(t) & dev_grams:
            gram_texts += 1
        cw = content_words(t)
        cand = set()
        for w in cw:
            cand |= index.get(w, set())
        for j in cand:
            dj = dev_cw[j]
            union = cw | dj
            if not union:
                continue
            jac = len(cw & dj) / len(union)
            if jac > max_jac:
                max_jac = jac
            if jac >= 0.50:
                jac_flag += 1
    return {"sha256_hits": sha_hits, "normalized_exact_hits": norm_hits,
            "texts_sharing_an_8gram": gram_texts,
            "max_content_jaccard": round(max_jac, 3),
            "jaccard_flag_ge_0.50": jac_flag}


if __name__ == "__main__":
    sys.exit(main())
